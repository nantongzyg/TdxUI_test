#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
统计 TC50 通信日志中某个资金号（custid）各功能号（funcid）的调用次数。

功能：
  1. 从 \\10.240.3.195\d\tdx\tc50new\\ 目录下取出最新的 N 个 .dat 文件（默认 6 个）；
     只认「8 位十六进制 + .dat」这种按连接/节点命名的文件（如 2ED6228C.dat），
     kcxpapi_cluster.dat 这类集中式/汇总日志会被排除；可用 --pattern 自定义规则。
  2. 在这些文件中筛选出“发出（send）”且包含指定资金号的行；
  3. 按功能号（funcid，如 410301）统计调用次数（即行数），并按次数降序输出。

时间窗口：
  每行开头是 14 位时间戳 YYYYMMDDHHMMSS。以查询时间（--time）为基准，
  只统计「前 1 分钟 ~ 后 1 分钟」内的行（闭区间，可用 --before/--after 调整）。
  未指定 --time 时默认取当前系统时间；可用 --time-range 直接指定起止时间。

用法示例：
  # 使用默认目录、默认资金号 1653021888、最新 6 个文件，窗口=当前时间 -1min ~ +2min
  python count_funcid.py

  # 指定查询时间（推荐；也可只写到分钟或小时，缺省部分按 0 补齐）
  python count_funcid.py -c 1653021888 -t "2026-11-05 14:11:00"

  # 指定资金号、目录、文件个数、前后分钟数
  python count_funcid.py -c 1653021888 -d "D:/tdx/tc50new" -n 6 -t 14:11 --before 1 --after 2

  # 直接给定时间区间（忽略 -t/-before/-after）
  python count_funcid.py -c 1653021888 --time-range "2026-11-05 14:10:00" "2026-11-05 14:13:00"

  # 本地样本目录（脚本所在目录下的 ./samples），并额外导出 CSV 和明细
  python count_funcid.py -c 1653021888 -d ./samples -t "2026-11-05 14:11:00" --csv result.csv --detail

  # 指定具体文件（跳过“取最新 N 个”这一步）
  python count_funcid.py -c 1653021888 -f a.dat b.dat c.dat -t "2026-11-05 14:11:00"

  # 不做时间过滤，统计全文件（了解整体情况时用）
  python count_funcid.py -c 1653021888 --no-time-filter

  # 自定义文件名规则（例如把 kcxpapi_cluster.dat 也纳入）
  python count_funcid.py --pattern '^[0-9A-Fa-f]{8}\.dat$|^kcxpapi_cluster\.dat$'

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

被别的 .py 调用（最简只需一个资金号），详见 quick_call.py：
    from count_funcid import count_funcid, compare_custids

    data = count_funcid("1653021888")                   # {'410501': 6, ...}
    data = count_funcid("1653021888", "./samples", "20261105141100")

    cmp = compare_custids("1653021888", "1653025613")   # 两个资金号对比
    cmp["only_in_1"], cmp["only_in_2"], cmp["diff"]
"""

from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import unicodedata
from collections import Counter
from dataclasses import dataclass
from datetime import datetime, timedelta
from pathlib import Path

DEFAULT_DIR = r"\\10.240.3.195\d\tdx\tc50new"
DEFAULT_CUSTID = "1653021888"
DEFAULT_TOP_N = 6
DEFAULT_BEFORE_MIN = 1      # 查询时间往前 1 分钟
DEFAULT_AFTER_MIN = 1       # 查询时间往后 2 分钟

TS_FORMAT = "%Y%m%d%H%M%S"  # 行首 14 位时间戳

# 只认这种文件名：8 位十六进制（大小写均可）+ .dat，例如 2ED6228C.dat
# 像 kcxpapi_cluster.dat、2E7FC7B4.dat.bak、2E7FC7B4_bak.dat 一律不取
DAT_NAME_PATTERN = r"^[0-9A-Fa-f]{8}\.dat$"
DAT_NAME_RE = re.compile(DAT_NAME_PATTERN, re.IGNORECASE)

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


def make_time_window(base: datetime | None = None, before_min: float = DEFAULT_BEFORE_MIN,
                     after_min: float = DEFAULT_AFTER_MIN,
                     time_range: tuple[str, str] | None = None) -> TimeWindow | None:
    """按「基准时间 ± 前后分钟数」或「起止区间」构造时间窗口。

    与命令行解耦，方便在别的 .py / 类里直接调用；返回 None 表示不过滤时间。
    """
    if time_range:
        start = parse_query_time(time_range[0])
        end = parse_query_time(time_range[1])
        if end < start:
            start, end = end, start
        return TimeWindow(start, end, label="自定义区间")
    base = base if isinstance(base, datetime) else (
        parse_query_time(base) if base else (base or datetime.now()))
    start = base - timedelta(minutes=max(before_min, 0))
    end = base + timedelta(minutes=max(after_min, 0))
    return TimeWindow(start, end, label=f"基准 {base.strftime('%Y-%m-%d %H:%M:%S')}")


def build_time_window(args, now: datetime | None = None) -> TimeWindow | None:
    """按命令行参数构造时间窗口；返回 None 表示不过滤。"""
    if args.no_time_filter:
        return None
    if args.time_range:
        return make_time_window(time_range=(args.time_range[0], args.time_range[1]))
    if args.time:
        return make_time_window(parse_query_time(args.time, now),
                               args.before, args.after)
    return make_time_window(now or datetime.now(), args.before, args.after)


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
    """兼容多种目录写法，并把「相对路径」解析成绝对路径。

    解析顺序（相对路径时）：
      1) 当前工作目录下存在 -> 用它（保持传统相对路径语义）
      2) 否则尝试「本脚本所在目录」下   <- 解决在别处运行时 samples 找不到
      3) 仍不存在 -> 原样返回，由调用方给出清晰报错
    绝对路径 / UNC（\\\\host\\share）/ file:// 一律原样处理。
    """
    p = path.strip().strip('"').strip("'")
    if p.lower().startswith("file://"):
        p = p[7:]
    if p.startswith("\\\\?\\"):
        p = p[4:]
    # Windows 单反斜杠 UNC -> 双反斜杠
    if os.name == "nt" and p.startswith("\\") and not p.startswith("\\\\"):
        p = "\\" + p

    candidate = Path(p).expanduser()

    # 绝对路径（含 UNC、盘符）直接返回
    if candidate.is_absolute() or str(candidate).startswith("\\\\"):
        return candidate

    # 相对路径：先看当前工作目录，再看脚本目录
    if candidate.is_dir():
        return candidate.resolve()

    script_dir = Path(__file__).resolve().parent
    alt = script_dir / candidate
    if alt.is_dir():
        return alt

    return candidate


def pick_latest_dat_files(directory: Path, top_n: int,
                          pattern: re.Pattern | None = None,
                          stats: dict | None = None) -> list[Path]:
    """按修改时间倒序取最新的 top_n 个符合命名规则的 .dat 文件（同时间按文件名兜底）。

    默认只认「8 位十六进制 + .dat」，如 2ED6228C.dat；
    kcxpapi_cluster.dat 这类集中式/汇总日志会被排除（可用 --pattern 自定义）。
    stats 非 None 时回填 skipped 明细，便于在报告里说明“为什么只用了这几个文件”。
    """
    if not directory.is_dir():
        raise NotADirectoryError(
            f"目录不存在或不是目录：{directory}（当前工作目录：{Path.cwd()}）"
        )

    stats = stats if stats is not None else {}
    skipped: list[str] = stats.setdefault("skipped", [])
    matched = 0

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
            if not pattern.match(entry.name):
                skipped.append(entry.name)
                continue
            matched += 1
            try:
                mtime = entry.stat(follow_symlinks=True).st_mtime
            except OSError as exc:      # 文件被占用/权限不足
                print(f"[warn] 无法读取文件信息，跳过：{entry.name}（{exc}）", file=sys.stderr)
                continue
            candidates.append((mtime, entry.name, Path(entry.path)))

    stats["matched"] = matched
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
                 files: list[Path], custid: str, window: TimeWindow | None = None,
                 pick_stats: dict | None = None) -> None:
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
    if pick_stats:
        skipped = pick_stats.get("skipped") or []
        matched = pick_stats.get("matched", 0)
        rule = pick_stats.get("rule") or "8位十六进制.dat"
        tail = ""
        if skipped:
            head = ", ".join(sorted(skipped)[:5])
            tail = f"（{head}{' 等' if len(skipped) > 5 else ''}）"
        print(f"  文件名规则：{rule}    符合 {matched} 个，已排除其他 .dat {len(skipped)} 个{tail}")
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
               "  python count_funcid.py\n"
               "  python count_funcid.py -c 1653021888 -d \"\\\\\\\\10.240.3.195\\\\d\\\\tdx\\\\tc50new\" -n 6\n"
               "  python count_funcid.py -c 1653021888 -d ./samples --csv out.csv --detail\n"
               "  python count_funcid.py --compare 1653021888 1653025613 -t 20261105141100\n",
    )
    p.add_argument("-c", "--custid", default=DEFAULT_CUSTID,
                   help=f"资金号（默认 {DEFAULT_CUSTID}）")
    p.add_argument("--compare", nargs=2, metavar=("ID1", "ID2"),
                   help="对比两个资金号：功能号差异 + 次数差异")
    p.add_argument("--baseline", metavar="JSON",
                   help="把 -c 指定的资金号查询结果与基准文件对比（如 funcid_baseline.json）")
    p.add_argument("--save-baseline", action="store_true",
                   help="配合 --baseline：把本次查询结果写成基准文件（而不是对比）")
    p.add_argument("-d", "--dir", default=DEFAULT_DIR,
                   help=f"日志目录（默认 {DEFAULT_DIR}）")
    p.add_argument("-n", "--top", type=int, default=DEFAULT_TOP_N,
                   help=f"取最新的 N 个 .dat 文件（默认 {DEFAULT_TOP_N}）")
    p.add_argument("-f", "--files", nargs="+", metavar="FILE",
                   help="直接指定文件列表，跳过“取最新 N 个”")
    p.add_argument("--pattern", default=DAT_NAME_PATTERN, metavar="REGEX",
                   help="只取文件名匹配此正则的 .dat（默认 %s，"
                        "即 2ED6228C.dat 这种；kcxpapi_cluster.dat 会被排除）" % DAT_NAME_PATTERN)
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
    pick_stats: dict | None = None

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
            # -f 也要遵守命名规则，但只提示不剔除（用户显式指定了就尊重）
            off_rule = [f.name for f in files if not DAT_NAME_RE.match(f.name)]
            if off_rule:
                print(f"[warn] 以下文件不符合默认命名规则（8 位十六进制.dat），仍按指定统计："
                      f"{', '.join(off_rule)}", file=sys.stderr)
        else:
            directory = normalize_dir(args.dir)
            try:
                name_re = re.compile(args.pattern, re.IGNORECASE)
            except re.error as exc:
                print(f"[error] --pattern 不是合法正则：{exc}", file=sys.stderr)
                return 2
            pick_stats: dict = {"rule": args.pattern}
            files = pick_latest_dat_files(directory, args.top, name_re, pick_stats)
            if not files:
                print(f"[error] 目录中没有符合命名规则的 .dat 文件：{directory}", file=sys.stderr)
                print(f"        当前规则：{args.pattern}", file=sys.stderr)
                skipped = pick_stats.get("skipped") or []
                if skipped:
                    print(f"        已排除的 .dat：{', '.join(sorted(skipped)[:10])}"
                          f"{' 等' if len(skipped) > 10 else ''}", file=sys.stderr)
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

    # 基准模式：把本次查询结果与基准文件比较（或写成基准）
    if args.baseline:
        counter, _, _ = scan_files(files, args.custid.strip(), args.field, window)
        snap = {"custid": args.custid.strip(), "counter": counter,
                "files": files, "window": window, "stats": {}}
        if args.save_baseline:
            p = make_baseline_from_snapshot(args.baseline, snap,
                                            comment=f"由 {args.custid} 的查询结果生成")
            print(f"已写入基准文件：{p.resolve()}")
            return 0
        try:
            cmp = compare_with_baseline(snap, args.baseline)
        except (FileNotFoundError, ValueError) as exc:
            print(f"[error] {exc}", file=sys.stderr)
            print(f"        可先执行：python {Path(sys.argv[0]).name} -c {args.custid} "
                  f"--baseline {args.baseline} --save-baseline", file=sys.stderr)
            return 2
        if args.csv:
            export_baseline_csv(Path(args.csv), cmp)
            print(f"\n已导出 CSV：{Path(args.csv).resolve()}")
        return 0 if cmp["ok"] else 1

    # 对比模式：复用已选好的文件与窗口，保证两个资金号口径一致
    if args.compare:
        id1, id2 = args.compare
        c1, _, _ = scan_files(files, id1.strip(), args.field, window)
        c2, _, _ = scan_files(files, id2.strip(), args.field, window)
        cmp = _build_compare(id1.strip(), id2.strip(), files, window, c1, c2)
        print_compare(cmp)
        if args.csv:
            export_compare_csv(Path(args.csv), cmp)
            print(f"\n已导出 CSV：{Path(args.csv).resolve()}")
        return 0 if cmp["rows"] else 1

    counter, details, stats = scan_files(files, args.custid.strip(), args.field, window)
    print_report(counter, details, stats, files, args.custid.strip(), window, pick_stats)

    if args.csv and counter:
        export_csv(Path(args.csv), counter)
        print(f"\n已导出 CSV：{Path(args.csv).resolve()}")

    if args.detail:
        limit = 0 if args.detail == "all" else int(args.detail)
        print_details(details, limit)

    return 0 if counter else 1


# ---------------------------------------------------------------------------
# 最简单的调用入口：只传一个资金号
# ---------------------------------------------------------------------------


def count_funcid(custid: str,
                 directory: str | os.PathLike = DEFAULT_DIR,
                 time: str | datetime | None = None,
                 top_n: int = DEFAULT_TOP_N,
                 before_min: float = DEFAULT_BEFORE_MIN,
                 after_min: float = DEFAULT_AFTER_MIN,
                 as_dict: bool = True,
                 quiet: bool = True,
                 no_time_filter: bool = False,
                 field: str = "line"):
    """最简入口：只传资金号即可，其余全部用默认值。

    >>> from count_funcid import count_funcid
    >>> count_funcid("1653021888")            # {'410501': 6, '410557': 4, ...}
    >>> count_funcid("1653021888", "./samples", time="20261105141100")

    参数：
      custid      资金号（唯一必填）
      directory   日志目录，默认 \\\\10.240.3.195\\d\\tdx\\tc50new
      time        查询时间，默认当前时间；只统计其前 before_min ~ 后 after_min 分钟
      top_n       取最新几个文件，默认 6
      before_min / after_min   默认 1 / 2 分钟
      as_dict     True 返回 {功能号: 次数}；False 返回完整结果 dict
      quiet       True 不打印任何东西（纯结果）；False 打印完整报告
      no_time_filter  True 则忽略时间窗口，统计全部时间
      field       资金号匹配方式："line"（默认）或 "custid"
    """
    snap = query_custid(custid, directory, time, top_n, before_min, after_min,
                        no_time_filter, field)
    counter, details, stats = snap["counter"], snap["details"], snap["stats"]
    files, window = snap["files"], snap["window"]

    if not counter and quiet:
        win = f"{window}" if window else "未过滤"
        span = ""
        if stats.get("min_ts"):
            span = (f"；文件实际时间跨度 {fmt_ts(stats['min_ts'])} ~ "
                    f"{fmt_ts(stats['max_ts'])}")
        print(f"[提示] 资金号 {custid} 无记录：时间窗口 {win}{span}。"
              f"如需全量统计请传 no_time_filter=True 或指定 time=。", file=sys.stderr)

    if not quiet:
        print_report(counter, details, stats, files, custid.strip(), window)

    if as_dict:
        return dict(counter.most_common())
    return snap


def count_funcid_simple(custid: str, **kwargs) -> dict[str, int]:
    """count_funcid 的别名：只传资金号，返回 {功能号: 次数}。"""
    return count_funcid(custid, **kwargs)


# ---------------------------------------------------------------------------
# 两个资金号对比
# ---------------------------------------------------------------------------

def query_custid(custid: str,
                 directory: str | os.PathLike = DEFAULT_DIR,
                 time: str | datetime | None = None,
                 top_n: int = DEFAULT_TOP_N,
                 before_min: float = DEFAULT_BEFORE_MIN,
                 after_min: float = DEFAULT_AFTER_MIN,
                 no_time_filter: bool = False,
                 field: str = "line") -> dict:
    """执行单次查询，返回「可保存、可后面对比」的快照。

    你的流程：先让 A 做操作 -> 查询存档；再让 B 操作 -> 查询存档；最后对比两份存档。
    因此这里返回的 dict 是自包含的，两个快照可以用完全不同的时间去查。

    返回：
      {"custid": "A", "counter": Counter, "window": TimeWindow|None,
       "files": [...], "time": 原始时间参数, "stats": {...}}
    """
    files = pick_latest_dat_files(normalize_dir(str(directory)), top_n,
                                  re.compile(DAT_NAME_PATTERN, re.IGNORECASE))
    window = None if no_time_filter else make_time_window(time, before_min, after_min)
    counter, details, stats = scan_files(files, custid.strip(), field, window)
    return {"custid": custid.strip(), "counter": counter, "window": window,
            "files": files, "time": time, "before_min": before_min,
            "after_min": after_min, "stats": stats, "details": details}


def compare_snapshots(snap1: dict, snap2: dict,
                      label1: str | None = None, label2: str | None = None,
                      quiet: bool = False) -> dict:
    """对比两份 query_custid() 快照（各自可以是不同的时间）。

    >>> s1 = query_custid("1653021888", "./samples", time="20261105141100")
    >>> s2 = query_custid("1653025613", "./samples", time="20261105101400")
    >>> cmp = compare_snapshots(s1, s2)
    """
    c1, c2 = snap1.get("counter", Counter()), snap2.get("counter", Counter())
    n1 = label1 or f"{snap1.get('custid', 'A')}"
    n2 = label2 or f"{snap2.get('custid', 'B')}"
    result = _build_compare(n1, n2, snap1.get("files", []), snap1.get("window"), c1, c2)
    result["window"] = snap1.get("window")
    result["window1"] = snap1.get("window")
    result["window2"] = snap2.get("window")
    result["custid1"] = snap1.get("custid", n1)
    result["custid2"] = snap2.get("custid", n2)
    result["label1"] = n1
    result["label2"] = n2
    result["stats"] = {"custid1": snap1.get("stats", {}), "custid2": snap2.get("stats", {})}
    if not quiet:
        print_compare(result)
    return result


def compare_custids(custid1: str, custid2: str,
                    directory: str | os.PathLike = DEFAULT_DIR,
                    time: str | datetime | None = None,
                    top_n: int = DEFAULT_TOP_N,
                    before_min: float = DEFAULT_BEFORE_MIN,
                    after_min: float = DEFAULT_AFTER_MIN,
                    no_time_filter: bool = False,
                    field: str = "line",
                    quiet: bool = False,
                    time1: str | datetime | None = None,
                    time2: str | datetime | None = None) -> dict:
    """对比两个资金号的功能号调用情况，返回结构化差异。

    时间参数（按优先级）：
      time1 / time2   分别为两个资金号指定时间（各自独立）
      time            两者都用同一时间（默认）
      都不给          都用当前时间

    返回：
      {
        "custid1": "A", "custid2": "B",
        "only_in_1": [("410301", 2), ...],      仅在 A 出现（B 没有）
        "only_in_2": [("410557", 1), ...],      仅在 B 出现
        "both":      [("410501", 6, 4, -2), ...] 两者都有：(功能号, A次数, B次数, 差值A-B)
        "diff":      [(功能号, 差值), ...],      次数不同的，按绝对差值降序
        "total":     {"custid1": 32, "custid2": 30, "diff": -2},
        "rows":      完整对比表，含 funcid/count1/count2/diff/flag
        "window1"/"window2": 两侧各自的时间窗口
      }
    """
    base_files = pick_latest_dat_files(normalize_dir(str(directory)), top_n,
                                      re.compile(DAT_NAME_PATTERN, re.IGNORECASE))

    def one(custid: str, t):
        w = None if no_time_filter else make_time_window(t, before_min, after_min)
        c, _, s = scan_files(base_files, custid.strip(), field, w)
        return {"custid": custid.strip(), "counter": c, "window": w,
                "files": base_files, "stats": s}

    snap1 = one(custid1, time1 if time1 is not None else time)
    snap2 = one(custid2, time2 if time2 is not None else time)
    return compare_snapshots(snap1, snap2, quiet=quiet)


def _build_compare(custid1: str, custid2: str, files: list[Path],
                   window: TimeWindow | None, c1: Counter, c2: Counter) -> dict:
    """由两份统计结果组装对比结构（供函数与 CLI 共用）。"""
    # 按功能号并集逐项对比
    funcids = sorted(set(c1) | set(c2), key=lambda f: (-(c1.get(f, 0) + c2.get(f, 0)), f))
    rows = []
    for f in funcids:
        n1, n2 = c1.get(f, 0), c2.get(f, 0)
        if n1 and n2:
            flag = "相同" if n1 == n2 else ("A多" if n1 > n2 else "B多")
        elif n1:
            flag = "仅A"
        else:
            flag = "仅B"
        rows.append({"funcid": f, "count1": n1, "count2": n2,
                     "diff": n1 - n2, "flag": flag})

    only_in_1 = [(r["funcid"], r["count1"]) for r in rows if r["flag"] == "仅A"]
    only_in_2 = [(r["funcid"], r["count2"]) for r in rows if r["flag"] == "仅B"]
    both = [(r["funcid"], r["count1"], r["count2"], r["diff"])
            for r in rows if r["flag"] not in ("仅A", "仅B")]
    diff_only = sorted([(r["funcid"], r["diff"]) for r in rows if r["diff"] != 0],
                       key=lambda x: -abs(x[1]))

    return {
        "custid1": custid1, "custid2": custid2,
        "files": files, "window": window,
        "only_in_1": only_in_1, "only_in_2": only_in_2,
        "both": both, "diff": diff_only, "rows": rows,
        "total": {"custid1": sum(c1.values()), "custid2": sum(c2.values()),
                  "diff": sum(c1.values()) - sum(c2.values())},
    }


def _disp_width(text: str) -> int:
    """估算显示宽度：中日韩全角字符算 2，其余算 1（用于终端对齐）。"""
    return sum(2 if unicodedata.east_asian_width(ch) in ("W", "F") else 1 for ch in str(text))


def print_compare(cmp: dict) -> None:
    """把对比结果打印成表（中文按 2 字符宽对齐）。"""
    a, b = cmp["custid1"], cmp["custid2"]
    t = cmp["total"]
    wa = max(_disp_width(a), 8)
    wb = max(_disp_width(b), 8)

    def pad(text: str, width: int) -> str:
        return " " * max(0, width - _disp_width(text)) + text

    def pad_right(text: str, width: int) -> str:
        return text + " " * max(0, width - _disp_width(text))

    print("=" * 74)
    print(f"资金号对比：{a}  vs  {b}")
    print("=" * 74)
    w1, w2 = cmp.get("window1"), cmp.get("window2")
    if w1 is not None or w2 is not None:
        # 两侧时间可能不同，分别显示
        print(f"{a} 窗口：{w1}" if w1 else f"{a} 窗口：未启用")
        print(f"{b} 窗口：{w2}" if w2 else f"{b} 窗口：未启用")
        if w1 and w2 and str(w1) == str(w2):
            print("（两侧时间窗口相同）")
        elif w1 and w2:
            print("（注意：两侧时间窗口不同，差异可能来自时间区间）")
    else:
        print("时间窗口：未启用")
    print(f"共用文件：{len(cmp['files'])} 个")
    print(f"总调用次数：{a} = {t['custid1']}    {b} = {t['custid2']}    差 {t['diff']:+d}")
    print()

    print(f"{pad_right('功能号', 12)}{pad(a, wa)}{pad(b, wb + 4)}    差   说明")
    print("-" * 74)
    for r in cmp["rows"]:
        diff_text = f"{r['diff']:+d}" if r["diff"] else "0"
        print(f"{pad_right(r['funcid'], 12)}"
              f"{pad(str(r['count1']), wa)}"
              f"{pad(str(r['count2']), wb + 4)}"
              f"{pad(diff_text, 6)}"
              f"   {r['flag']}")
    print("-" * 74)

    # 差异汇总
    print(f"\n功能号数量：{a} 有 {sum(1 for r in cmp['rows'] if r['count1'])} 个，"
          f"{b} 有 {sum(1 for r in cmp['rows'] if r['count2'])} 个，"
          f"合计涉及 {len(cmp['rows'])} 个")

    o1, o2 = cmp["only_in_1"], cmp["only_in_2"]
    if o1:
        print(f"仅 {a} 有（{len(o1)} 个）："
              + ", ".join(f"{f}×{n}" for f, n in o1))
    if o2:
        print(f"仅 {b} 有（{len(o2)} 个）："
              + ", ".join(f"{f}×{n}" for f, n in o2))
    if not o1 and not o2:
        print("两个资金号调用的功能号集合完全相同。")

    d = cmp["diff"]
    if d:
        print(f"次数不同（{len(d)} 个）：" + ", ".join(f"{f}({v:+d})" for f, v in d))
    else:
        print("所有共同功能号的调用次数都相同。")


# ---------------------------------------------------------------------------
# 基准（期望值）：预先把「应该调哪些功能号、各几次」写死在 JSON 里，
# 每次操作完查询，拿实际结果跟基准比。
# ---------------------------------------------------------------------------

DEFAULT_BASELINE_FILE = "funcid_baseline.json"

# 基准文件长这样（功能号 -> 期望次数，次数写 0 表示"应该没有"）：
# {
#   "_comment": "登录后标准调用序列",
#   "custid": "1653047947",
#   "expect": {"410301": 1, "410557": 1, "410501": 1, "411513": 0}
# }


def save_baseline(path: str | os.PathLike, expect: dict[str, int] | Counter,
                  custid: str | None = None, comment: str = "") -> Path:
    """把期望值写成 JSON 基准文件（一般只做一次）。"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    data = {
        "_comment": comment or "功能号期望调用次数，用于对比实际查询结果",
        "custid": custid or "",
        "expect": {str(k): int(v) for k, v in dict(expect).items()},
    }
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2, sort_keys=True)
    return path


def load_baseline(path: str | os.PathLike) -> tuple[Counter, dict]:
    """读取基准文件，返回 (期望 Counter, 原始 dict)。文件不存在时给出清晰提示。"""
    path = Path(path)
    if not path.is_file():
        raise FileNotFoundError(f"基准文件不存在：{path}")
    with open(path, "r", encoding="utf-8") as fh:
        data = json.load(fh)
    expect = data.get("expect") or data.get("counter") or {}
    if not isinstance(expect, dict):
        raise ValueError(f"基准文件格式不对，expect 应为 {{功能号: 次数}}：{path}")
    return Counter({str(k): int(v) for k, v in expect.items()}), data


def make_baseline_from_snapshot(path: str | os.PathLike, snap: dict,
                                comment: str = "") -> Path:
    """用某次查询结果直接生成基准文件（先跑一遍标准流程当基准时用）。"""
    return save_baseline(path, snap.get("counter", {}),
                         custid=snap.get("custid"), comment=comment)


def compare_with_baseline(snap: dict,
                          baseline: str | os.PathLike | dict | Counter = DEFAULT_BASELINE_FILE,
                          quiet: bool = False) -> dict:
    """把一次查询结果跟基准期望值对比。

    baseline 可以是：
      - JSON 文件路径（推荐）
      - {"410301": 1, ...} 这样的 dict
      - Counter

    返回结构与 compare_snapshots 一致，但语义换成「期望 vs 实际」：
      only_in_1 = 期望有但实际没调用的功能号（漏调）
      only_in_2 = 期望没写但实际调用了的功能号（多调）
      diff      = 次数不符的（差值 = 期望 - 实际，负数表示实际调多了）
      ok        = 是否完全符合预期（True/False）
    """
    if isinstance(baseline, (str, os.PathLike)):
        expect, meta = load_baseline(baseline)
        label = meta.get("custid") or "基准"
    else:
        expect = Counter({str(k): int(v) for k, v in dict(baseline).items()})
        label = "基准"

    actual = snap.get("counter", Counter())
    custid = snap.get("custid", "实际")

    result = _build_compare(f"基准({label})", f"实际({custid})",
                            snap.get("files", []), snap.get("window"),
                            expect, actual)
    result["window1"] = None          # 基准没有时间窗口概念
    result["window2"] = snap.get("window")
    result["custid1"] = label
    result["custid2"] = custid
    result["snap"] = snap
    # 期望写 0 的项（"应该没有"）如果不计入，会被误判成"仅B"，
    # 这里拆出两类，便于区分「漏调」和「不该调却调了」
    result["missing"] = [(r["funcid"], r["count1"])
                         for r in result["rows"] if r["count1"] > 0 and r["count2"] == 0]
    result["unexpected"] = [(r["funcid"], r["count2"])
                            for r in result["rows"] if r["count1"] == 0 and r["count2"] > 0]
    result["mismatch"] = [(r["funcid"], r["count1"], r["count2"], r["diff"])
                          for r in result["rows"] if r["count1"] and r["count2"]
                          and r["diff"] != 0]
    result["ok"] = not (result["missing"] or result["unexpected"] or result["mismatch"])

    if not quiet:
        print_compare_with_baseline(result)
    return result


def _baseline_flag(r: dict) -> str:
    """基准对比行的说明文字（表格与 CSV 共用）。"""
    n1, n2, d = r["count1"], r["count2"], r["diff"]
    if n1 == 0 and n2 == 0:
        return "一致"
    if n1 == 0:
        return "不该调"
    if n2 == 0:
        return "漏调"
    if d == 0:
        return "符合"
    return "实际少调" if d > 0 else "实际多调"


def print_compare_with_baseline(cmp: dict) -> None:
    """基准对比结果的友好输出。"""
    a, b = cmp["custid1"], cmp["custid2"]
    print("=" * 66)
    print(f"基准对比：{a}  vs  {b}")
    print("=" * 66)
    if cmp.get("window2"):
        print(f"实际时间窗口：{cmp['window2']}")
    print(f"总次数：期望 {cmp['total']['custid1']}    实际 {cmp['total']['custid2']}    "
          f"差 {cmp['total']['diff']:+d}")
    print()

    print(f"{'功能号':<12}{'期望':>6}{'实际':>6}{'差':>6}   说明")
    print("-" * 66)
    for r in cmp["rows"]:
        d = f"{r['diff']:+d}" if r["diff"] else "0"
        print(f"{r['funcid']:<12}{r['count1']:>6}{r['count2']:>6}{d:>6}   {_baseline_flag(r)}")
    print("-" * 66)

    print()
    if cmp["ok"]:
        print("✅ 实际调用与基准完全一致")
        return
    print("❌ 与基准存在差异：")
    if cmp["missing"]:
        print("  漏调（基准有、实际没有）："
              + ", ".join(f"{f}×{n}" for f, n in cmp["missing"]))
    if cmp["unexpected"]:
        print("  不该调（基准没有、实际调了）："
              + ", ".join(f"{f}×{n}" for f, n in cmp["unexpected"]))
    if cmp["mismatch"]:
        print("  次数不符：" + ", ".join(f"{f}(期望{n1}/实际{n2})"
                                       for f, n1, n2, _ in cmp["mismatch"]))


def export_baseline_csv(path: str | os.PathLike, cmp: dict) -> Path:
    """把基准对比结果导出 CSV。"""
    path = Path(path)
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["功能号", "期望次数", "实际次数", "差值(期望-实际)", "说明"])
        for r in cmp["rows"]:
            w.writerow([r["funcid"], r["count1"], r["count2"], r["diff"],
                        _baseline_flag(r)])
        t = cmp["total"]
        w.writerow(["合计", t["custid1"], t["custid2"], t["diff"],
                    "符合基准" if cmp["ok"] else "存在差异"])
    return path


def export_compare_csv(path: str | os.PathLike, cmp: dict) -> Path:
    """把对比结果导出 CSV。"""
    path = Path(path)
    a, b = cmp["custid1"], cmp["custid2"]
    with open(path, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        w.writerow(["功能号", f"{a}次数", f"{b}次数", "差值(前-后)", "说明"])
        for r in cmp["rows"]:
            w.writerow([r["funcid"], r["count1"], r["count2"], r["diff"], r["flag"]])
        t = cmp["total"]
        w.writerow(["合计", t["custid1"], t["custid2"], t["diff"], ""])
    return path


# ---------------------------------------------------------------------------
# 面向对象封装：给 pytest / 其他模块用 self.xxx() 调用
# ---------------------------------------------------------------------------

class FuncIdComparator:
    """功能号调用统计与对比器。

    pytest 里典型用法：

        import pytest
        from business.tdx_count_funcid import FuncIdComparator

        @pytest.fixture(scope="module")
        def cmp():
            return FuncIdComparator(baseline="funcid_baseline.json")

        def test_login_sequence(cmp):
            cmp.operate("1653047947")               # 操作（登录等）
            result = cmp.check("1653047947")        # 查询 + 与基准对比
            assert result.ok, result.message()

        def test_a_vs_b(cmp):
            cmp.operate("1653047947"); a = cmp.snapshot("1653047947")
            cmp.operate("1653000886"); b = cmp.snapshot("1653000886")
            diff = cmp.diff(a, b)
            assert not diff["only_in_2"], diff.message()

    说明：
      - 每个方法都返回对象，失败信息用 .message() 拿字符串，方便 assert 时打印
      - 不带 assert，断言交给 pytest（避免库内抛异常掩盖真实原因）
      - operate() 只是把"操作回调"包一层，你也可以自己操作完再调 snapshot()
    """

    def __init__(self,
                 directory: str | os.PathLike = DEFAULT_DIR,
                 baseline: str | os.PathLike | dict | Counter | None = None,
                 top_n: int = DEFAULT_TOP_N,
                 before_min: float = DEFAULT_BEFORE_MIN,
                 after_min: float = DEFAULT_AFTER_MIN,
                 field: str = "line",
                 verbose: bool = False):
        self.directory = directory
        self.baseline_path = baseline
        self.top_n = top_n
        self.before_min = before_min
        self.after_min = after_min
        self.field = field
        self.verbose = verbose
        self.snapshots: dict[str, dict] = {}   # 资金号 -> 最近一次快照
        self.results: list = []                # 历次对比结果，便于事后汇总

    # -- 配置 ------------------------------------------------------------
    def set_baseline(self, baseline: str | os.PathLike | dict | Counter) -> "FuncIdComparator":
        self.baseline_path = baseline
        return self

    def set_window(self, before_min: float, after_min: float) -> "FuncIdComparator":
        self.before_min, self.after_min = before_min, after_min
        return self

    # -- 操作与查询 ------------------------------------------------------
    def operate(self, custid: str, action=None, *args, **kwargs):
        """执行一次业务操作（如登录），再原样返回 action 的结果。

        >>> cmp.operate("1653047947", ui.tdx_login)
        """
        if action is not None:
            return action(custid, *args, **kwargs)
        return None

    def snapshot(self, custid: str, time: str | datetime | None = None,
                 no_time_filter: bool = False) -> dict:
        """查询一次并存到 self.snapshots[custid]，返回快照 dict。"""
        snap = query_custid(custid, self.directory, time=time,
                            top_n=self.top_n, before_min=self.before_min,
                            after_min=self.after_min,
                            no_time_filter=no_time_filter, field=self.field)
        self.snapshots[custid] = snap
        if self.verbose:
            print(f"[snapshot] {custid}: "
                  f"{sum(snap['counter'].values())} 次 / {len(snap['counter'])} 个功能号 "
                  f"窗口 {snap['window']}")
        return snap

    # -- 与基准对比 ------------------------------------------------------
    def check(self, custid: str,
              baseline: str | os.PathLike | dict | Counter | None = None,
              time: str | datetime | None = None,
              no_time_filter: bool = False) -> "CompareResult":
        """查询一次并与基准对比，返回 CompareResult（可用 .ok 断言）。"""
        base = baseline if baseline is not None else self.baseline_path
        if base is None:
            raise ValueError("没有指定基准：构造时传 baseline= 或调用 set_baseline()")
        snap = self.snapshot(custid, time=time, no_time_filter=no_time_filter)
        raw = compare_with_baseline(snap, base, quiet=not self.verbose)
        return self._wrap(raw, kind="baseline")

    # -- 两个资金号对比 --------------------------------------------------
    def diff(self, snap_or_custid1, snap_or_custid2=None,
             time1: str | datetime | None = None,
             time2: str | datetime | None = None) -> "CompareResult":
        """对比两份快照（或两个资金号）。

        >>> cmp.diff("1653047947", "1653000886")   # 内部各查一次
        >>> cmp.diff(a_snap, b_snap)               # 用已有快照
        """
        s1 = self._as_snapshot(snap_or_custid1, time1)
        s2 = self._as_snapshot(snap_or_custid2, time2)
        raw = compare_snapshots(s1, s2, quiet=not self.verbose)
        return self._wrap(raw, kind="diff")

    def _as_snapshot(self, obj, time):
        if isinstance(obj, dict):
            return obj
        return self.snapshots.get(obj) or self.snapshot(obj, time=time)

    def _wrap(self, raw: dict, kind: str) -> "CompareResult":
        res = CompareResult(raw, kind)
        self.results.append(res)
        return res

    # -- 汇总 ------------------------------------------------------------
    def summary(self) -> str:
        """历次对比的汇总文本，适合放在 pytest 的 assert 消息或日志里。"""
        if not self.results:
            return "尚无对比结果"
        lines = []
        for i, r in enumerate(self.results, 1):
            lines.append(f"{i}. {r.title()}：{'通过' if r.ok else '不通过'}")
        return "\n".join(lines)

    @property
    def all_ok(self) -> bool:
        return all(r.ok for r in self.results)


class CompareResult:
    """对比结果的薄包装，提供 pytest 友好的判断与描述。"""

    def __init__(self, raw: dict, kind: str = "diff"):
        self.raw = raw
        self.kind = kind                      # "baseline" 或 "diff"

    def __getitem__(self, key):
        return self.raw[key]

    def get(self, key, default=None):
        return self.raw.get(key, default)

    @property
    def ok(self) -> bool:
        """是否符合预期（基准模式）或完全一致（对比模式）。"""
        if self.kind == "baseline":
            return bool(self.raw.get("ok"))
        return not self.raw["rows"] or (
            not self.raw["only_in_1"] and not self.raw["only_in_2"]
            and not self.raw["diff"])

    @property
    def rows(self) -> list[dict]:
        return self.raw["rows"]

    @property
    def total(self) -> dict:
        return self.raw["total"]

    def title(self) -> str:
        return f"{self.raw['custid1']} vs {self.raw['custid2']}"

    def differences(self) -> str:
        """只列出差异点，作为 assert 的失败信息。"""
        if self.kind == "baseline":
            parts = []
            if self.raw.get("missing"):
                parts.append("漏调：" + ", ".join(
                    f"{f}(期望{n})" for f, n in self.raw["missing"]))
            if self.raw.get("unexpected"):
                parts.append("不该调：" + ", ".join(
                    f"{f}(实际{n})" for f, n in self.raw["unexpected"]))
            if self.raw.get("mismatch"):
                parts.append("次数不符：" + ", ".join(
                    f"{f}(期望{n1}/实际{n2})" for f, n1, n2, _ in self.raw["mismatch"]))
            return "；".join(parts) or "无差异"

        parts = []
        if self.raw["only_in_1"]:
            parts.append(f"仅 {self.raw['custid1']} 有：" + ", ".join(
                f"{f}×{n}" for f, n in self.raw["only_in_1"]))
        if self.raw["only_in_2"]:
            parts.append(f"仅 {self.raw['custid2']} 有：" + ", ".join(
                f"{f}×{n}" for f, n in self.raw["only_in_2"]))
        if self.raw["diff"]:
            parts.append("次数不同：" + ", ".join(
                f"{f}({d:+d})" for f, d in self.raw["diff"]))
        return "；".join(parts) or "无差异"

    def message(self) -> str:
        return f"{self.title()} —— {'一致' if self.ok else '存在差异'}：{self.differences()}"

    def __str__(self) -> str:
        return self.message()

    def __repr__(self) -> str:
        return f"<CompareResult {self.kind} ok={self.ok} {self.title()}>"


__all__ = [
    "count_funcid", "count_funcid_simple",
    "query_custid", "compare_snapshots", "compare_custids",
    "save_baseline", "load_baseline", "make_baseline_from_snapshot",
    "compare_with_baseline", "print_compare_with_baseline",
    "export_baseline_csv", "DEFAULT_BASELINE_FILE",
    "print_compare", "export_compare_csv",
    "FuncIdComparator", "CompareResult",
    "scan_files", "pick_latest_dat_files", "print_report", "export_csv",
    "main", "DEFAULT_DIR", "DEFAULT_CUSTID", "DEFAULT_TOP_N",
    "DEFAULT_BEFORE_MIN", "DEFAULT_AFTER_MIN", "DAT_NAME_PATTERN",
]


if __name__ == "__main__":
    sys.exit(main())
