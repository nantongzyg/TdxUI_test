# -*- coding: utf-8 -*-
"""
KCXP / KCBP 通用客户端

设计目标：
    1. 不绑定任何具体功能号，任意 funcid 都能调用
    2. 纯 Python 调用，不依赖 Flask
    3. 连接复用 + 自动重连，避免 service.py 里"每次新建、从不释放"的问题
    4. 入参用有序字典（dict 本身有序），框架负责拼报文

依赖：
    DLL/kcxp.pyd      —— C++ 编译的 Python 扩展，封装 CKCBPWrapper
    DLL/KCBPCli.dll   —— KCBP 客户端 SDK
    DLL/kcxpapi.dll   —— KCXP 消息中间件
    DLL/*.ini / *.dat —— 中间件配置

运行环境限制（硬约束）：
    - Windows x64
    - Python 3.8 x64（kcxp.pyd 依赖 python38.dll）
    - VC++ 2010 运行库 + VC++ 2015-2022 x64 运行库
"""

from __future__ import annotations

import os
import re
import sys
import threading
import logging
from contextlib import contextmanager
from dataclasses import dataclass, field
from typing import Any, Dict, Iterator, List, Optional, Tuple

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# DLL 目录默认值
# ---------------------------------------------------------------------------

# 工程部署时的 DLL 绝对路径。放在这里方便直接改，不用设环境变量。
# 也可以留空字符串，届时只按自动探测规则查找。
DEFAULT_DLL_DIR = r"D:\TdxUI\DLL"


def _normalize(path: str) -> str:
    """把路径转成绝对路径。

    绝对路径原样返回（Windows 下 D:\\x 不受当前平台影响），
    相对路径基于当前工作目录展开。
    """
    if not path:
        return path
    # Windows 盘符路径、UNC 路径直接返回
    if len(path) > 1 and path[1] == ":":
        return path
    if path.startswith("\\\\"):
        return path
    return os.path.abspath(path)

# ---------------------------------------------------------------------------
# 异常
# ---------------------------------------------------------------------------


class KcxpError(Exception):
    """KCXP 调用基类异常。"""


class KcxpConnectError(KcxpError):
    """连接/登录失败。"""


class KcxpExecuteError(KcxpError):
    """功能号执行失败（柜台返回非 0 错误码）。"""

    def __init__(self, funcid: str, code: Any, msg: str = ""):
        self.funcid = funcid
        self.code = code
        self.msg = msg
        super().__init__(f"funcid={funcid} 执行失败 code={code} msg={msg}")


class KcxpParamError(KcxpError):
    """入参不合法（缺少必填字段、字段未知等）。"""


# ---------------------------------------------------------------------------
# 连接配置
# ---------------------------------------------------------------------------


@dataclass
class ConnectionConfig:
    """一个 KCXP 环境的连接参数。

    对应 service.py 里的：
        KCXP.LoginFunc(b"10.240.6.22", 21000, b"req_app_jzjy15", ...)
    """

    ip: str
    port: int = 21000
    req_queue: str = ""
    ans_queue: str = ""
    kcxp_user: str = "KCXP00"
    kcxp_pwd: str = "888888"
    kcbp_name: str = "testkcxp"
    timeout: int = 60

    # 报文里的固定公共字段，可在调用时被覆盖
    common_params: Dict[str, str] = field(default_factory=dict)

    # 是否强制要求 common_params 里有 custid（柜台 90001 错误就是缺这个）
    require_custid: bool = True

    def login_args(self) -> Tuple[bytes, int, bytes, bytes, bytes, bytes, bytes, int]:
        """转成 kcxp.LoginFunc 需要的参数（全部 bytes）。"""
        return (
            self.ip.encode(),
            self.port,
            self.req_queue.encode(),
            self.ans_queue.encode(),
            self.kcxp_user.encode(),
            self.kcxp_pwd.encode(),
            self.kcbp_name.encode(),
            self.timeout,
        )


# ---------------------------------------------------------------------------
# 默认公共参数模板（来自 service.py fix_par，实测跑通，勿按文档随意改动）
# ---------------------------------------------------------------------------

# service.py 第 71 行的固定报文头：
#   funcid:%s,custid:%s,custorgid:%s,trdpwd:%s,netaddr:192.168.157.168,
#   orgid:%s,operway:a,ext:0,custcert:,netaddr2:,ticket:,
# 结论：
#   1. 每个请求都必须带 custid/custorgid/trdpwd/orgid（文档标 N 也一样）
#   2. netaddr/operway/ext/custcert/netaddr2/ticket 是死值，operway 固定 'a'
#   3. 字段值允许空串，但键必须在报文里出现
DEFAULT_COMMON_PARAMS: Dict[str, str] = {
    "custid": "",           # 客户号（必填，调用时传或在这里配）
    "custorgid": "",        # 开户营业部（如 1653）
    "trdpwd": "",           # 交易密码（查询可空，委托必填）
    "netaddr": "192.168.157.168",
    "orgid": "",            # 操作营业部（如 1653）
    "operway": "a",         # service.py 写死 'a'
    "ext": "0",
    "custcert": "",
    "netaddr2": "",
    "ticket": "",
}


def make_common_params(
    custid: str, orgid: str, trdpwd: str = "", custorgid: str = ""
) -> Dict[str, str]:
    """按 service.py fix_par 的字段集合生成公共参数。

    >>> make_common_params("1653032985", "1653")
    {'custid': '1653032985', 'custorgid': '1653', 'trdpwd': '', 'netaddr': '192.168.157.168', 'orgid': '1653', 'operway': 'a', 'ext': '0', 'custcert': '', 'netaddr2': '', 'ticket': ''}
    """
    params = dict(DEFAULT_COMMON_PARAMS)
    params.update(
        {
            "custid": custid,
            "custorgid": custorgid or orgid,
            "orgid": orgid,
            "trdpwd": trdpwd,
        }
    )
    return params


# 三份材料里出现过的环境，按需增删
ENVIRONMENTS: Dict[str, ConnectionConfig] = {
    # JZ_API / service.py 里写死的那套
    "JZ": ConnectionConfig(
        ip="10.240.6.22",
        port=21000,
        req_queue="req_app_jzjy15",
        ans_queue="ans_app_jzjy15",
        kcbp_name="testkcxp",
        timeout=60,
        common_params=dict(DEFAULT_COMMON_PARAMS),
    ),
    # service.py 的 RZRQ 分支
    "RZRQ": ConnectionConfig(
        ip="10.240.6.22",
        port=21000,
        req_queue="req_app_rzrq38",
        ans_queue="ans_app_rzrq38",
        kcbp_name="testkcxp",
        timeout=60,
        common_params=dict(DEFAULT_COMMON_PARAMS),
    ),
    # lbm_test_jzjy/Config.ini 顶部实际生效的那套
    "LBM_SPB": ConnectionConfig(
        ip="10.240.1.167",
        port=21000,
        req_queue="req_spb_jzjy12_s",
        ans_queue="ans_spb_jzjy12_s",
        kcbp_name="kcxp1",
        timeout=60,
        common_params=dict(DEFAULT_COMMON_PARAMS),
    ),
}


# ---------------------------------------------------------------------------
# 报文拼装
# ---------------------------------------------------------------------------


def build_message(params: Dict[str, Any]) -> str:
    """把有序字典拼成 KCBP 报文。

    规则（与 kcxp.cpp 的 SplitPara 对齐）：
        - 形如 "k1:v1,k2:v2"
        - 值为 None 时输出空串（不要输出字符串 "None"，这是原代码的 bug）
        - 顺序严格按 dict 插入顺序

    >>> build_message({"funcid": "410411", "market": "1", "qty": None})
    'funcid:410411,market:1,qty:'
    """
    parts: List[str] = []
    for key, value in params.items():
        if value is None:
            text = ""
        else:
            text = str(value)
        # 报文以逗号分隔、冒号赋值，值里出现这两个字符会破坏结构
        if "," in text or ":" in text:
            raise KcxpParamError(f"字段 {key} 的值含有逗号或冒号，无法拼入报文：{text!r}")
        parts.append(f"{key}:{text}")
    return ",".join(parts)


def parse_response(raw: str) -> List[Dict[str, str]]:
    """把柜台返回的报文解析成记录列表。

    实测（10.240.6.22 环境，410503）响应格式是：
        k = v|k = v|k = v
    即行内字段用 '|' 分隔、键值用 '=' 连接（等号两边带空格）；
    而文档和 lbm_test 里的格式是：
        k=v,k=v;k=v,k=v
    即 ';' 分记录、',' 分字段。两种都兼容。

    多条记录时同一批 key 会重复出现，遇到重复 key 就认为开始了下一条记录。
    """
    records: List[Dict[str, str]] = []
    if not raw:
        return records
    for row in raw.split(";"):
        row = row.strip()
        if not row:
            continue
        record: Dict[str, str] = {}
        for pair in re.split(r"[,|]", row):
            if "=" not in pair:
                continue
            key, _, value = pair.partition("=")
            key = key.strip()
            if key in record:
                # 同一个 key 第二次出现 → 新记录开始
                if record:
                    records.append(record)
                record = {key: value.strip()}
            else:
                record[key] = value.strip()
        if record:
            records.append(record)
    return records


# ---------------------------------------------------------------------------
# 客户端
# ---------------------------------------------------------------------------


class KcxpClient:
    """KCXP 通用客户端，线程安全。

    用法：
        client = KcxpClient(ENVIRONMENTS["JZ"])
        with client.session() as s:
            rows = s.call("410411", {"market": "1", "stkcode": "600000", ...})

    或直接用上下文管理器：
        with KcxpClient(ENVIRONMENTS["JZ"]) as client:
            rows = client.call("410411", {...})
    """

    def __init__(
        self,
        config: ConnectionConfig,
        auto_reconnect: bool = True,
        dll_dir: Optional[str] = None,
    ):
        self._config = config
        self._auto_reconnect = auto_reconnect
        self._wrapper: Optional[Any] = None
        self._lock = threading.RLock()
        self._closed = False
        # DLL 目录：显式传入优先，其次是自动探测
        self._dll_dir_hint = dll_dir
        self._dll_dir: Optional[str] = None
        # os.add_dll_directory 返回的句柄必须持有，否则目录会被移除
        self._dll_handles: List[Any] = []

    # -- 生命周期 ---------------------------------------------------------

    def connect(self) -> "KcxpClient":
        """建立连接。已连接则直接返回。"""
        with self._lock:
            if self._wrapper is not None:
                return self
            wrapper = self._load_module().CKCBPWrapper()
            ret = wrapper.LoginFunc(*self._config.login_args())
            if ret != 0:
                raise KcxpConnectError(
                    f"登录失败 code={ret} ip={self._config.ip}:{self._config.port} "
                    f"req={self._config.req_queue}"
                )
            self._wrapper = wrapper
            logger.debug(
                "KCXP 已连接 %s:%s req=%s",
                self._config.ip,
                self._config.port,
                self._config.req_queue,
            )
            return self

    def close(self) -> None:
        """释放连接。

        注意：kcxp.pyd 未导出断开接口，这里只能丢弃 wrapper 引用，
        真正的 TCP 释放依赖 GC / 进程退出。如需彻底释放请参考
        fallback_disconnect()。
        """
        with self._lock:
            self._wrapper = None
            self._closed = True

    def __enter__(self) -> "KcxpClient":
        return self.connect()

    def __exit__(self, *exc_info) -> None:
        self.close()

    @contextmanager
    def session(self) -> Iterator["KcxpClient"]:
        """长连接会话，退出时统一释放。"""
        self.connect()
        try:
            yield self
        finally:
            self.close()

    # -- 核心调用 ---------------------------------------------------------

    def call(
        self,
        funcid: str,
        params: Dict[str, Any],
        *,
        with_common: bool = True,
        fill_fields: bool = True,
        retries: int = 1,
    ) -> List[Dict[str, str]]:
        """调用任意功能号。

        Args:
            funcid: 功能号，如 "410411"
            params: 业务字段有序字典
            with_common: 是否自动补公共字段（custid/custorgid/trdpwd/...，
                默认模板来自 service.py 的 fix_par）
            fill_fields: 是否按接口规范把该功能号的全部字段补进报文
                （缺的送空串）。接口文档的必填标记不可靠，实测柜台要求
                键齐全，所以默认开启。
            retries: 网络类错误的重试次数

        Returns:
            解析后的记录列表，每条记录是 {列名: 值}
        """
        message = self.build_params(
            funcid, params, with_common=with_common, fill_fields=fill_fields
        )

        last_error: Optional[Exception] = None
        for attempt in range(max(1, retries + 1)):
            try:
                return self._execute(funcid, message)
            except KcxpExecuteError:
                # 业务错误不重试
                raise
            except Exception as exc:  # noqa: BLE001 - 需要区分网络异常
                last_error = exc
                logger.warning("第 %d 次调用 %s 失败：%s", attempt + 1, funcid, exc)
                if attempt < retries:
                    self._force_reconnect()
        raise KcxpError(f"funcid={funcid} 调用失败，已重试 {retries} 次：{last_error}")

    def build_params(
        self,
        funcid: str,
        params: Dict[str, Any],
        *,
        with_common: bool = True,
        fill_fields: bool = True,
    ) -> str:
        """构造最终报文（公共字段在前，业务字段在后，缺失字段补空）。

        与 service.py 的 fix_par 对齐：
            funcid:xxx,custid:xxx,custorgid:xxx,trdpwd:xxx,netaddr:xxx,
            orgid:xxx,operway:a,ext:0,custcert:,netaddr2:,ticket:,

        fill_fields=True 时，再按 func_registry 里该功能号的字段表把
        没传的字段补成空串——柜台实测要求键齐全，文档的必填标记不可靠。
        """
        merged: Dict[str, Any] = {}
        if with_common:
            # fix_par 里 funcid 是第一个字段，保持一致
            merged["funcid"] = funcid
            merged.update(self._config.common_params)
        else:
            merged["funcid"] = funcid
        merged.update(params)
        if "funcid" not in merged:
            merged["funcid"] = funcid

        # custid 缺失会导致柜台返回 "90001没有custid项的数据"，
        # 这里提前拦下来，避免把明显残缺的报文发出去。
        # 放在合并 params 之后检查：custid 既可以在 common_params 里配，
        # 也可以直接作为业务参数传入。
        if with_common and self._config.require_custid and not merged.get("custid"):
            raise KcxpParamError(
                "缺少 custid。柜台会返回「90001 没有 custid 项的数据」。\n"
                "两种配法任选其一：\n"
                "    1. ConnectionConfig(common_params=make_common_params(custid, orgid))\n"
                "    2. client.call(\"410503\", {\"custid\": \"1653032985\", ...}) 直接传"
            )

        # 字段补齐：按规范顺序补全缺失字段（送空串）
        if fill_fields:
            for name in self._all_fields(funcid):
                merged.setdefault(name, "")

        return build_message(merged)

    @staticmethod
    def _all_fields(funcid: str) -> List[str]:
        """取该功能号在接口文档里的完整字段表（失败时返回空表，不阻塞调用）。"""
        try:
            import func_specs  # noqa: F401 - 导入即完成全部功能号注册

            from func_registry import registry as _registry

            spec = _registry.get(funcid)
            return spec.all_fields
        except Exception:  # noqa: BLE001 - 未注册/加载失败都不影响报文发送
            return []

    # -- 内部 -------------------------------------------------------------

    def _execute(self, funcid: str, message: str) -> List[Dict[str, str]]:
        if self._wrapper is None:
            self.connect()
        assert self._wrapper is not None

        with self._lock:
            try:
                ret = self._wrapper.CommonCmdFunc(funcid, message)
            except Exception as exc:  # noqa: BLE001 - pyd 内部异常
                raise KcxpError(f"funcid={funcid} 底层调用异常：{exc}") from exc

            # ------------------------------------------------------------------
            # kcxp.pyd 的 CommonCmdFunc 有两种返回形态（实测 10.240.6.22 环境）：
            #
            # 形态 A（本环境的 pyd 实际行为）：返回 token 列表，
            #     失败: ['90001', '90001没有custid项的数据']
            #     成功: ['0', '股份查询成功', 'poststr', ' = ', 'xxx', '|', ...]
            #     即 token[0]=错误码, token[1]=提示, 之后是按 '=' / '|' 切开的报文
            #
            # 形态 B（部分版本）：返回 int 0 表示成功，报文在 wrapper.retMsg，
            #     错误码在 wrapper.errMsg
            # ------------------------------------------------------------------
            if isinstance(ret, int):
                if ret != 0:
                    raise KcxpExecuteError(funcid, ret)
                raw = getattr(self._wrapper, "retMsg", "") or ""
                err_code = getattr(self._wrapper, "errMsg", "") or ""
            else:
                # list / tuple / str 都按 token 序列处理
                tokens = [ret] if isinstance(ret, str) else [str(t) for t in ret]
                if not tokens:
                    raise KcxpError(f"funcid={funcid} 柜台返回空结果")
                err_code = tokens[0].strip()
                # token[1] 是提示（如「股份查询成功」），token[2:] 重新拼回报文
                raw = "".join(tokens[2:]) if len(tokens) > 2 else ""

            # 错误码非 0：柜台业务校验失败
            if err_code and err_code not in ("0",):
                logger.warning("funcid=%s 柜台错误码=%s 提示=%s", funcid, err_code, raw)
                raise KcxpExecuteError(funcid, err_code, raw)

            # 报文里没有任何 k=v 对，说明是一句纯提示（可能是空结果说明）
            rows = parse_response(raw)
            if not rows and raw:
                raise KcxpExecuteError(funcid, err_code or "0", raw)

            return rows

    def _force_reconnect(self) -> None:
        with self._lock:
            self._wrapper = None
        try:
            self.connect()
        except Exception as exc:  # noqa: BLE001
            logger.error("重连失败：%s", exc)

    def _load_module(self):
        """加载 kcxp.pyd。

        查找顺序依次尝试，第一个命中的生效：
            1. 显式传入的 dll_dir 参数
            2. 环境变量 KCXP_DLL_DIR
            3. kcxp 已在 sys.path 中（别处 import 过）
            4. 包同级 DLL/ 目录
            5. 当前工作目录下的 DLL/
            6. 工程常见的平铺布局（DLL 内容直接放在模块同级）

        原 service.py 用 os.chdir(DLL_PATH) 切工作目录，这里不改工作目录。
        """
        # 3. 已经 import 过就直接用
        if "kcxp" in sys.modules:
            return sys.modules["kcxp"]

        candidates = self._candidate_dirs()
        tried = []
        last_error: Optional[Exception] = None

        for dll_dir in candidates:
            if not dll_dir or not os.path.isdir(dll_dir):
                tried.append(f"{dll_dir} (不存在)")
                continue
            pyd = os.path.join(dll_dir, "kcxp.pyd")
            if not os.path.isfile(pyd):
                tried.append(f"{dll_dir} (无 kcxp.pyd)")
                continue

            tried.append(dll_dir)
            try:
                if hasattr(os, "add_dll_directory"):
                    self._dll_handles.append(os.add_dll_directory(dll_dir))
                # 兼容旧式 DLL 搜索：把目录塞进 PATH
                os.environ["PATH"] = dll_dir + os.pathsep + os.environ.get("PATH", "")
                if dll_dir not in sys.path:
                    sys.path.insert(0, dll_dir)

                import kcxp  # type: ignore

                logger.debug("kcxp.pyd 已从 %s 加载", dll_dir)
                self._dll_dir = dll_dir
                return kcxp
            except (ImportError, OSError) as exc:
                last_error = exc
                tried[-1] = f"{dll_dir} (加载失败: {exc})"
                continue

        raise KcxpConnectError(
            "找不到可用的 kcxp.pyd 或加载失败。\n"
            "已尝试以下位置：\n  - "
            + "\n  - ".join(tried)
            + f"\n最后错误：{last_error}"
            + "\n\n解决办法（任选其一）：\n"
            "  1. 设置环境变量：set KCXP_DLL_DIR=D:\\你的路径\\DLL\n"
            "  2. 构造客户端时传入：KcxpClient(cfg, dll_dir=r'D:\\你的路径\\DLL')\n"
            "  3. 把 DLL 目录放到 kcxp_client.py 同级，命名为 DLL\n"
            "  注意 DLL 目录里必须同时有 kcxp.pyd / KCBPCli.dll / kcxpapi.dll"
        )

    def _candidate_dirs(self) -> List[str]:
        """按优先级列出候选 DLL 目录。"""
        here = os.path.dirname(os.path.abspath(__file__))
        cwd = os.getcwd()
        dirs: List[str] = []

        if self._dll_dir_hint:
            dirs.append(_normalize(self._dll_dir_hint))

        env_dir = os.environ.get("KCXP_DLL_DIR")
        if env_dir:
            dirs.append(_normalize(env_dir))

        # 硬编码兜底路径：工程实际部署位置，可按需修改
        if DEFAULT_DLL_DIR:
            dirs.append(_normalize(DEFAULT_DLL_DIR))

        dirs.extend(
            [
                os.path.join(here, "DLL"),
                os.path.join(cwd, "DLL"),
                here,               # DLL 内容与模块平铺
                cwd,                # DLL 内容与工作目录平铺
            ]
        )

        # 去重保序
        seen = set()
        unique: List[str] = []
        for d in dirs:
            key = os.path.normcase(d)
            if key not in seen:
                seen.add(key)
                unique.append(d)
        return unique
