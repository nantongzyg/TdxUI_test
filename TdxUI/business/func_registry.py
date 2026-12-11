# -*- coding: utf-8 -*-
"""
功能号注册表（Schema Registry）

作用：
    1. 记录每个功能号的必填字段、字段顺序、默认值
    2. 调用前做校验，缺字段直接报错，而不是把空串丢给柜台
    3. 字段顺序按柜台要求排列（KCBP 对字段顺序敏感）

用法：
    from func_registry import registry

    registry.register(
        "410411",
        env="JZ",
        required=["market", "secuid", "fundid", "stkcode", "bsflag", "price", "qty", "remark"],
        optional=["fortuneid", "ordergroup", "bankcode", "targetseat", ...],
        defaults={"ordergroup": "", "bankcode": ""},
        desc="买卖委托",
    )

    # 校验 + 补默认值
    strict = registry.prepare("410411", {"market": "1", "stkcode": "600000"})
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, List, Optional


class FuncNotRegisteredError(Exception):
    pass


@dataclass
class FuncSpec:
    """单个功能号的字段规范。"""

    funcid: str
    env: str
    desc: str = ""

    # 必填字段，按柜台要求的顺序排列
    required: List[str] = field(default_factory=list)
    # 可选字段，同样按顺序排列
    optional: List[str] = field(default_factory=list)
    # 固定默认值（调用方没传时自动补）
    defaults: Dict[str, Any] = field(default_factory=dict)
    # 字段别名：调用方用 A，实际发 B（如 custid -> fundid）
    aliases: Dict[str, str] = field(default_factory=dict)
    # 文档标 Y 但业务上允许空串的字段（如 410411 的 ordergroup/bankcode/remark）
    nullable_required: List[str] = field(default_factory=list)

    @property
    def all_fields(self) -> List[str]:
        seen = set()
        ordered: List[str] = []
        for name in (*self.required, *self.optional):
            if name not in seen:
                seen.add(name)
                ordered.append(name)
        return ordered

    def prepare(self, params: Dict[str, Any], *, strict: bool = True) -> Dict[str, Any]:
        """校验并规范化入参，返回按顺序排好的新 dict。

        nullable_required 里的字段：键必须存在，但值可以是空串。
        """
        # 1) 应用别名
        normalized: Dict[str, Any] = {}
        for key, value in params.items():
            normalized[self.aliases.get(key, key)] = value

        # 2) 检查必填
        nullable = set(self.nullable_required)
        missing: List[str] = []
        for name in self.required:
            if name not in normalized:
                missing.append(name)
            elif normalized[name] is None:
                missing.append(name)
            elif normalized[name] == "" and name not in nullable:
                missing.append(name)
        if missing:
            raise ValueError(f"funcid={self.funcid} 缺少必填字段：{', '.join(missing)}")

        # 3) 未知字段
        if strict:
            known = set(self.all_fields)
            unknown = [key for key in normalized if key not in known]
            if unknown:
                raise ValueError(
                    f"funcid={self.funcid} 出现未登记字段：{', '.join(unknown)}"
                )

        # 4) 按顺序输出，缺失的可选字段补默认值
        ordered: Dict[str, Any] = {}
        for name in self.all_fields:
            if name in normalized:
                ordered[name] = normalized[name]
            elif name in self.defaults:
                ordered[name] = self.defaults[name]
        return ordered


class FuncRegistry:
    """功能号注册表。"""

    def __init__(self) -> None:
        self._items: Dict[str, FuncSpec] = {}

    def register(
        self,
        funcid: str,
        *,
        env: str = "JZ",
        required: Optional[List[str]] = None,
        optional: Optional[List[str]] = None,
        defaults: Optional[Dict[str, Any]] = None,
        aliases: Optional[Dict[str, str]] = None,
        nullable_required: Optional[List[str]] = None,
        desc: str = "",
    ) -> FuncSpec:
        spec = FuncSpec(
            funcid=funcid,
            env=env,
            desc=desc,
            required=list(required or []),
            optional=list(optional or []),
            defaults=dict(defaults or {}),
            aliases=dict(aliases or {}),
            nullable_required=list(nullable_required or []),
        )
        self._items[funcid] = spec
        return spec

    def get(self, funcid: str) -> FuncSpec:
        try:
            return self._items[funcid]
        except KeyError:
            raise FuncNotRegisteredError(
                f"功能号 {funcid} 未注册，请先 registry.register()"
            ) from None

    def prepare(
        self, funcid: str, params: Dict[str, Any], *, strict: bool = True
    ) -> Dict[str, Any]:
        return self.get(funcid).prepare(params, strict=strict)

    def known(self) -> List[str]:
        return sorted(self._items)

    def __contains__(self, funcid: str) -> bool:
        return funcid in self._items


# 全局注册表
registry = FuncRegistry()
