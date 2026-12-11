#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统计 TC50 通信日志中某个资金号（custid）各功能号（funcid）的调用次数。

功能：
  1. 从 \\10.240.3.195\d\tdx\tc50new\\ 目录下取出最新的 N 个 .dat 文件（默认 6 个）；
  2. 在这些文件中筛选出“发出（send）”且包含指定资金号的行；
  3. 按功能号（funcid，如 410301）统计调用次数（即行数），并按次数降序输出。

时间窗口：
  每行开头是 14 位时间戳 YYYYMMDDHHMMSS。以查询时间（--time）为基准，
  只统计「前 1 分钟 ~ 后 2 分钟」内的行（闭区间，可用 --before/--after 调整）。
  未指定 --time 时默认取当前系统时间；可用 --time-range 直接指定起止时间。

用法示例：
  # 使用默认目录、默认资金号 1653021888、最新 6 个文件，窗口=当前时间 -1min ~ +2min
  python count_funcidtest.py

  # 指定查询时间（推荐；也可只写到分钟或小时，缺省部分按 0 补齐）
  python count_funcidtest.py -c 1653021888 -t "2026-11-05 14:11:00"

  # 指定资金号、目录、文件个数、前后分钟数
  python count_funcidtest.py -c 1653021888 -d "D:/tdx/tc50new" -n 6 -t 14:11 --before 1 --after 2

  # 直接给定时间区间（忽略 -t/-before/-after）
  python count_funcidtest.py -c 1653021888 --time-range "2026-11-05 14:10:00" "2026-11-05 14:13:00"

  # 本地样本目录（脚本所在目录下的 ./samples），并额外导出 CSV 和明细
  python count_funcidtest.py -c 1653021888 -d ./samples -t "2026-11-05 14:11:00" --csv result.csv --detail

  # 指定具体文件（跳过“取最新 N 个”这一步）
  python count_funcidtest.py -c 1653021888 -f a.dat b.dat c.dat -t "2026-11-05 14:11:00"

  # 不做时间过滤，统计全文件（了解整体情况时用）
  python count_funcidtest.py -c 1653021888 --no-time-filter

说明（日志格式要点）：
  行样例：
    20261105095300 [  7320] [  1304] send:012000002001310000...  GV2gODkBbGg=
       功能号列(10字符)  报文长度列(10字符)  ...  _CA=2.3&_ENDIAN=0&funcid=410301&custid=1653...

  * 功能号有两种取法：
      优先取关键字 funcid=xxx（实测 99% 以上报文带此字段）；
      若无 funcid=，退回按固定列取「时间之后第 38~47 列」的功能号列（左对齐、右侧空格填充）。
  * 资金号匹配：不同功能号携带资金号的字段不一样，例如
      普通业务报文  -> custid=1653021888
      登录报文 410301 -> custid 为空，资金号在 inputid=1653021888
      部分报文（410564/410918 等）-> custid 出现在报文尾部
    因此默认采用「整行包含资金号」的方式匹配，保证不漏；可用 --field 改为只匹配 custid。
  * 时间过滤：行首 14 位时间戳，按闭区间比较（含窗口两端的那一秒）。

兼容：Linux 下挂载 SMB（cifs）后同样是普通目录；Windows 下直接用 UNC 路径即可。
     也支持 file: 前缀或 2 个以上连续反斜杠的 UNC 写法（如 \\\\10.240.3.195\\d\\tdx\\tc50new）。
"""

from __future__ import annotations

import argparse
import csv
import os
import re
import sys
import time
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

DEFAULT_DIR = r"\\10.240.3.195\d\tdx\tc50new"
DEFAULT_CUSTID = "1653000886"
DEFAULT_TOP_N = 8
DEFAULT_BEFORE_MIN = 1      # 查询时间往前 1 分钟
DEFAULT_AFTER_MIN = 1       # 查询时间往后 1 分钟

TS_FORMAT = "%Y%m%d%H%M%S"  # 行首 14 位时间戳

# ---------------------------------------------------------------------------
# 日志格式
# ---------------------------------------------------------------------------

# 行首：14 位时间  [线程号]  [连接号]  send:/recv:
LINE_HEAD_RE = re.compile(
    r"^(?P<time>\d{14})\s+\[\s*(?P<tid>\d+)\]\s+\[\s*(?P<conn>\d+)\]\s+(?P<dir>send|recv):",
    re.IGNORECASE,
)

# 报文里 funcid= 关键字（最可靠）
FUNCID_KV_RE = re.compile(r"funcid\s*=\s*([0-9A-Za-z]+)", re.IGNORECASE)

# 固定列：时间(14) + 空格*1..n + [tid] + 空格*1..n + [conn] + 空格*1..n + send: = 固定 36 字符
# 其后的报文体内：包号 40 字符 + 2 空格 + 16 字符标志 + 功能号 10 字符 + 报文长度 10 字符
BODY_OFFSET_AFTER_DIR = 36      # "send:" 结束后报文体的起点（相对行首）
FUNC_COL_IN_BODY = (38, 48)     # 功能号列在报文体内的相对区间
LEN_COL_IN_BODY = (48, 58)      # 报文长度列

# 兜底用的「功能号列」正则：报文体 = 40位包号 + 2空白 + 16位标志 + 10位功能号 + 10位长度
FUNC_COL_RE = re.compile(
    r"^(?P<seq>.{40})\s{2}(?P<flag>.{16})(?P<func>.{10})(?P<len>.{10})", re.S
)


@dataclass
class LogLine:
    """解析后的一条日志。"""
    file: Path
    lineno: int
    time: str      # 20261105095300
    tid: str
    conn: str
    direction: str  # send / recv
    funcid: str     # 功能号；取不到时为 ""（只有 recv 极少见）
    raw: str


@dataclass
class TimeWindow:
    """统计用的时间窗口（闭区间）。"""
    start: datetime
    end: datetime
    start_key: int = 0
    end_key: int = 0
    label: str = ""

    def __post_init__(self) -> None:
        # YYYYMMDDHHMMSS 转整数后比较，避免逐行 strptime，速度快且无时区歧义
        self.start_key = int(self.start.strftime(TS_FORMAT))
        self.end_key = int(self.end.strftime(TS_FORMAT))

    def contains_ts(self, ts_key: int) -> bool:
        return self.start_key <= ts_key <= self.end_key

    def __str__(self) -> str:
        return f"{self.start.strftime('%Y-%m-%d %H:%M:%S')} ~ {self.end.strftime('%Y-%m-%d %H:%M:%S')}"


def parse_query_time(text: str, now: datetime | None = None) -> datetime:
    """解析查询时间，支持多种写法（不写秒/分钟时按 0 补齐）。

    支持：
      20261105141100        （14 位，与日志一致）
      2026-11-05 14:11:00 / 2026/11/05 14:11 / 2026-11-05T14:11:00
      202611051411          （12 位，秒补 0）
      14:11:00 / 14:11      （只给时分秒，日期取今天；--time 也可只写 1411 这类 4 位）
    """
    s = text.strip().replace("T", " ").replace("/", "-")
    now = now or datetime.now()

    # 纯数字：14/12/8/6/4 位
    if re.fullmatch(r"\d{14}", s):
        return datetime.strptime(s, TS_FORMAT)
    if re.fullmatch(r"\d{12}", s):
        return datetime.strptime(s + "00", TS_FORMAT)
    if re.fullmatch(r"\d{10}", s):
        return datetime.strptime(s + "0000", TS_FORMAT)
    if re.fullmatch(r"\d{8}", s):
        return datetime.strptime(s + "000000", TS_FORMAT)
    if re.fullmatch(r"\d{6}", s):
        return datetime(now.year, now.month, now.day,
                        int(s[0:2]), int(s[2:4]), int(s[4:6]))
    if re.fullmatch(r"\d{4}", s):
        return datetime(now.year, now.month, now.day, int(s[0:2]), int(s[2:4]), 0)

    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y-%m-%d %H", "%Y-%m-%d"):
        try:
            dt = datetime.strptime(s, fmt)
        except ValueError:
            continue
        if fmt == "%Y-%m-%d":
            return dt
        return dt

    # 只给时分秒：14:11:00 / 14:11
    m = re.fullmatch(r"(\d{1,2}):(\d{2})(?::(\d{2}))?", s)
    if m:
        return datetime(now.year, now.month, now.day, int(m.group(1)),
                        int(m.group(2)), int(m.group(3) or 0))

    raise ValueError(f"无法识别的时间格式：{text!r}")


def build_time_window(args, now: datetime | None = None) -> TimeWindow | None:
    """按命令行参数构造时间窗口；返回 None 表示不过滤。"""
    if args.no_time_filter:
        return None
    if args.time_range:
        start = parse_query_time(args.time_range[0], now)
        end = parse_query_time(args.time_range[1], now)
        if end < start:
            start, end = end, start
        return TimeWindow(start, end, label="自定义区间")
    base = parse_query_time(args.time, now) if args.time else (now or datetime.now())
    # -t 只写时分时，日期取今天 —— parse_query_time 已保证
    start = base - timedelta(minutes=max(args.before, 0))
    end = base + timedelta(minutes=max(args.after, 0))
    return TimeWindow(start, end, label=f"基准 {base.strftime('%Y-%m-%d %H:%M:%S')}")


def _decode(raw: bytes) -> str:
    """日志为 GBK/ANSI 报文，统一按 latin-1 解码以保留单字节，便于正则处理。"""
    return raw.decode("latin-1", errors="replace")


def parse_line(raw_line: bytes, file: Path, lineno: int) -> LogLine | None:
    """解析单行，非日志行（空行、乱码）返回 None。"""
    line = _decode(raw_line).rstrip("\r\n")
    if not line.strip():
        return None
    m = LINE_HEAD_RE.match(line)
    if not m:
        return None

    funcid = ""
    # 1) 优先关键字 funcid=
    kv = FUNCID_KV_RE.search(line)
    if kv:
        funcid = kv.group(1)
    else:
        # 2) 退回固定列
        body_start = m.end()  # "send:" 之后
        body = line[body_start:]
        cm = FUNC_COL_RE.match(body)
        if cm:
            cand = cm.group("func").strip()
            if cand.isdigit():
                funcid = cand

    return LogLine(
        file=file, lineno=lineno, time=m.group("time"), tid=m.group("tid"),
        conn=m.group("conn"), direction=m.group("dir").lower(),
        funcid=funcid, raw=line,
    )


# ---------------------------------------------------------------------------
# 1. 取最新 N 个 .dat 文件
# ---------------------------------------------------------------------------

def normalize_dir(path: str) -> Path:
    """兼容 UNC 的多种写法：\\host\share、\\\\host\\share、file:///...、/mnt/share。"""
    p = path.strip()
    if p.lower().startswith("file://"):
        p = p[7:]
    if p.startswith("\\\\?\\"):
        p = p[4:]
    # Windows 单反斜杠 UNC -> 双反斜杠
    if os.name == "nt" and p.startswith("\\") and not p.startswith("\\\\"):
        p = "\\" + p
    return Path(p)


def pick_latest_dat_files(directory: Path, top_n: int) -> list[Path]:
    """按修改时间倒序取最新的 top_n 个 .dat 文件（同时间按文件名兜底）。"""
    if not directory.is_dir():
        raise NotADirectoryError(f"目录不存在或不是目录：{directory}")

    candidates: list[tuple[float, str, Path]] = []
    with os.scandir(directory) as it:
        for entry in it:
            try:
                if not entry.is_file(follow_symlinks=True):
                    continue
            except OSError:
                continue
            if not entry.name.lower().endswith(".dat"):
                continue
            try:
                mtime = entry.stat(follow_symlinks=True).st_mtime
            except OSError as exc:      # 文件被占用/权限不足
                print(f"[warn] 无法读取文件信息，跳过：{entry.name}（{exc}）", file=sys.stderr)
                continue
            candidates.append((mtime, entry.name, Path(entry.path)))

    if not candidates:
        return []

    candidates.sort(key=lambda x: (x[0], x[1]), reverse=True)
    return [p for _, _, p in candidates[:top_n]]


# ---------------------------------------------------------------------------
# 2. 扫描日志
# ---------------------------------------------------------------------------

def scan_files(files: list[Path], custid: str, field: str = "line",
               window: TimeWindow | None = None) -> tuple[Counter, list[LogLine], dict]:
    """扫描文件，返回 (功能号计数, 命中明细, 统计信息)。

    window 不为 None 时，只统计行首时间戳落在窗口内的行（前 1 分钟 ~ 后 2 分钟）。
    """
    counter: Counter[str] = Counter()
    details: list[LogLine] = []
    stats = {"files": len(files), "lines": 0, "bad_lines": 0,
             "send_lines": 0, "out_of_window": 0, "hit_lines": 0, "hit_no_funcid": 0,
             "min_ts": "", "max_ts": ""}

    if field == "custid":
        # 只匹配 custid=xxx（会用 lookahead 避免 1653021888 命中 16530218888 这种情况）
        matcher = re.compile(r"(?:^|[&;\s])custid\s*=\s*" + re.escape(custid) + r"(?=$|[&;\s])")
        def hit(text: str) -> bool:
            return matcher.search(text) is not None
    else:
        # 整行包含（默认，最稳）
        def hit(text: str) -> bool:
            return custid in text

    for path in files:
        try:
            with open(path, "rb") as fh:
                for lineno, raw in enumerate(fh, 1):
                    stats["lines"] += 1
                    log = parse_line(raw, path, lineno)
                    if log is None:
                        stats["bad_lines"] += 1
                        continue

                    ts_key = int(log.time)
                    if not stats["min_ts"] or log.time < stats["min_ts"]:
                        stats["min_ts"] = log.time
                    if not stats["max_ts"] or log.time > stats["max_ts"]:
                        stats["max_ts"] = log.time

                    if log.direction != "send":
                        continue
                    stats["send_lines"] += 1

                    # 时间窗口过滤（send 行进窗口才参与统计）
                    if window is not None and not window.contains_ts(ts_key):
                        stats["out_of_window"] += 1
                        continue

                    if not hit(log.raw):
                        continue
                    stats["hit_lines"] += 1
                    details.append(log)
                    if log.funcid:
                        counter[log.funcid] += 1
                    else:
                        stats["hit_no_funcid"] += 1
                        counter["<未知>"] += 1
        except OSError as exc:
            print(f"[warn] 读取失败，跳过：{path}（{exc}）", file=sys.stderr)

    return counter, details, stats


# ---------------------------------------------------------------------------
# 3. 输出
# ---------------------------------------------------------------------------

def fmt_time(ts: float) -> str:
    return time.strftime("%Y-%m-%d %H:%M:%S", time.localtime(ts))


def fmt_ts(ts14: str) -> str:
    """把 20261105095300 显示成 2026-11-05 09:53:00。"""
    if len(ts14) == 14 and ts14.isdigit():
        return f"{ts14[0:4]}-{ts14[4:6]}-{ts14[6:8]} {ts14[8:10]}:{ts14[10:12]}:{ts14[12:14]}"
    return ts14


def print_report(counter: Counter, details: list[LogLine], stats: dict,
                 files: list[Path], custid: str, window: TimeWindow | None = None) -> None:
    total = sum(counter.values())

    print("=" * 62)
    print(f"资金号 {custid} 的 send 报文功能号调用统计")
    print("=" * 62)
    if window is not None:
        print(f"时间窗口：{window}    （{window.label}）")
    else:
        print("时间窗口：未启用（统计全部时间）")
    print(f"参与统计的文件（最新 {len(files)} 个，按修改时间倒序）：")
    for i, p in enumerate(files, 1):
        try:
            mtime, size = p.stat().st_mtime, p.stat().st_size
            print(f"  {i}. {p.name:<24} {fmt_time(mtime)}  {size:>12,} 字节")
        except OSError:
            print(f"  {i}. {p.name}")
    print(f"\n扫描总行数：{stats['lines']}    无法解析行：{stats['bad_lines']}    "
          f"send 行：{stats['send_lines']}")
    if window is not None:
        in_win = stats["send_lines"] - stats["out_of_window"]
        print(f"窗口内 send 行：{in_win}    窗口外已排除：{stats['out_of_window']}")
    print(f"命中（资金号匹配）：{stats['hit_lines']}")
    if stats.get("min_ts"):
        print(f"文件时间跨度：{fmt_ts(stats['min_ts'])} ~ {fmt_ts(stats['max_ts'])}")
    print()

    if not counter:
        print("未找到匹配记录。请确认资金号、时间窗口、目录和文件选择是否正确。")
        if window is not None:
            print(f"当前窗口 {window} 可能没有该资金号的 send 报文，可加大前后分钟数或换 --time。")
        return

    print(f"{'功能号':<10}{'调用次数':>10}{'占比':>10}")
    print("-" * 62)
    for func, cnt in counter.most_common():
        print(f"{func:<12}{cnt:>8}{cnt / total * 100:>9.1f}%")
    print("-" * 62)
    print(f"{'合计':<12}{total:>8}{100.0:>9.1f}%")
    print(f"\n共 {len(counter)} 个不同功能号，总调用 {total} 次。")

    if stats["hit_no_funcid"]:
        print(f"[提示] 有 {stats['hit_no_funcid']} 行命中但无法识别功能号，已归入 <未知>。")


def export_csv(path: Path, counter: Counter) -> None:
    total = sum(counter.values()) or 1
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["功能号", "调用次数", "占比"])
        for func, cnt in counter.most_common():
            w.writerow([func, cnt, f"{cnt / total * 100:.2f}%"])
        w.writerow(["合计", sum(counter.values()), "100.00%"])


def print_details(details: list[LogLine], limit: int = 0) -> None:
    print("\n" + "=" * 62)
    print("命中明细")
    print("=" * 62)
    shown = details if limit <= 0 else details[:limit]
    for d in shown:
        snippet = d.raw[:190]
        print(f"{d.file.name}:{d.lineno}\t{d.time}\t{d.funcid or '<未知>'}\t{snippet}")
    if limit > 0 and len(details) > limit:
        print(f"...（共 {len(details)} 条，仅显示前 {limit} 条）")


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        description="统计 TC50 日志中某个资金号各功能号（funcid）的 send 调用次数。",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="示例：\n"
               "  python count_funcidtest.py\n"
               "  python count_funcidtest.py -c 1653021888 -d \"\\\\\\\\10.240.3.195\\\\d\\\\tdx\\\\tc50new\" -n 6\n"
               "  python count_funcidtest.py -c 1653021888 -d ./samples --csv out.csv --detail\n",
    )
    p.add_argument("-c", "--custid", default=DEFAULT_CUSTID,
                   help=f"资金号（默认 {DEFAULT_CUSTID}）")
    p.add_argument("-d", "--dir", default=DEFAULT_DIR,
                   help=f"日志目录（默认 {DEFAULT_DIR}）")
    p.add_argument("-n", "--top", type=int, default=DEFAULT_TOP_N,
                   help=f"取最新的 N 个 .dat 文件（默认 {DEFAULT_TOP_N}）")
    p.add_argument("-f", "--files", nargs="+", metavar="FILE",
                   help="直接指定文件列表，跳过“取最新 N 个”")
    p.add_argument("-t", "--time", metavar="TIME",
                   help="查询时间（基准），只统计其前 before 分钟到后 after 分钟的数据；"
                        "不写默认取当前系统时间。支持 20261105141100 / '2026-11-05 14:11:00' / 14:11")
    p.add_argument("--before", type=float, default=DEFAULT_BEFORE_MIN, metavar="MIN",
                   help=f"查询时间往前多少分钟（默认 {DEFAULT_BEFORE_MIN}）")
    p.add_argument("--after", type=float, default=DEFAULT_AFTER_MIN, metavar="MIN",
                   help=f"查询时间往后多少分钟（默认 {DEFAULT_AFTER_MIN}）")
    p.add_argument("--time-range", nargs=2, metavar=("START", "END"),
                   help="直接指定时间区间（含首尾），格式同 --time；给了此项则忽略 -t/--before/--after")
    p.add_argument("--no-time-filter", action="store_true",
                   help="关闭时间过滤，统计全文件（了解整体情况时用）")
    p.add_argument("--field", choices=["line", "custid"], default="line",
                   help="匹配方式：line=整行包含资金号（默认，推荐）；custid=仅匹配 custid= 字段")
    p.add_argument("--list-files", action="store_true", help="只列出选中的文件，不做统计")
    p.add_argument("--csv", metavar="PATH", help="把统计结果导出为 CSV")
    p.add_argument("--detail", nargs="?", const="all", metavar="N",
                   help="打印命中明细；可选 N 表示只打印前 N 条")
    return p


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    # 1) 先构造时间窗口（失败要尽早报错，避免白跑一遍大文件）
    try:
        window = build_time_window(args)
    except ValueError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        print("        例：-t 20261105141100 或 -t \"2026-11-05 14:11:00\" 或 -t 14:11", file=sys.stderr)
        return 2

    try:
        if args.files:
            files = [Path(f) for f in args.files]
            missing = [f for f in files if not f.is_file()]
            if missing:
                for f in missing:
                    print(f"[error] 文件不存在：{f}", file=sys.stderr)
                return 2
        else:
            directory = normalize_dir(args.dir)
            files = pick_latest_dat_files(directory, args.top)
            if not files:
                print(f"[error] 目录中没有 .dat 文件：{directory}", file=sys.stderr)
                return 1
    except NotADirectoryError as exc:
        print(f"[error] {exc}", file=sys.stderr)
        print("        排查建议：", file=sys.stderr)
        print("        1) Windows：确认能直接打开该共享；必要时 net use 先建立连接。", file=sys.stderr)
        print("        2) Linux：需先挂载 SMB，例如", file=sys.stderr)
        print("           sudo mount -t cifs //10.240.3.195/d /mnt/tdx -o username=xxx,vers=3.0", file=sys.stderr)
        print("           然后 -d /mnt/tdx/tdx/tc50new", file=sys.stderr)
        print("        3) 若共享已挂载，用 -d 指向实际挂载路径。", file=sys.stderr)
        return 2
    except OSError as exc:
        print(f"[error] 访问目录失败：{exc}", file=sys.stderr)
        print("        常见原因：共享未挂载、账号无权限、SMB1 未启用。", file=sys.stderr)
        return 2

    if args.list_files:
        print(f"时间窗口：{window}" if window is not None else "时间窗口：未启用")
        for i, p in enumerate(files, 1):
            st = p.stat()
            print(f"{i}. {p.name}\t{st.st_size}\t{fmt_time(st.st_mtime)}")
        return 0

    counter, details, stats = scan_files(files, args.custid.strip(), args.field, window)
    print_report(counter, details, stats, files, args.custid.strip(), window)

    if args.csv and counter:
        export_csv(Path(args.csv), counter)
        print(f"\n已导出 CSV：{Path(args.csv).resolve()}")

    if args.detail:
        limit = 0 if args.detail == "all" else int(args.detail)
        print_details(details, limit)

    return 0 if counter else 1


if __name__ == "__main__":
    sys.exit(main())
