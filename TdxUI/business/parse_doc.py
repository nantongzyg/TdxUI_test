# -*- coding: utf-8 -*-
"""从金证 W 版集中交易外围接口文档中抽取功能号字段规范。

文档结构（每个功能号一张表）：
    行0: 功能代码 | 410411 ...
    行1: 功能描述 | 买卖委托业务,支持三方交易 ...
    行2: 请求数据 | 域名称 | 标识 | 类型及长度 | 必要 | 描述   ← 表头
    行3+: 请求数据 | 交易市场 | market | char(1) | Y | ...
    ...
    行N: 返回数据 | 域名称 | 标识 | 类型及长度 | 类型及长度 | 描述
    行M: 错误描述 | ...
    行K: 备注信息 | ...

三种行形态需要兼容：
    A. ['请求数据', '交易市场', 'market', 'char(1)', 'Y', '']        正常行
    B. ['', '订单所有者类型', 'ownertype', 'int', 'N', '...']        域名称空、整体左移
    C. ['请求数据', '', '', '', '', 'WB国债预发行买...']             纯描述续行
"""

from __future__ import annotations

import json
import re
from typing import Any, Dict, List, Optional

from docx import Document
from docx.table import Table
from docx.text.paragraph import Paragraph

IDENT_RE = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")
REQUIRED_RE = re.compile(r"^[YN]$", re.I)
TYPE_RE = re.compile(r"^(char|varchar|int|int64|numeric|number|decimal|long|short|float|double)", re.I)


def iter_blocks(doc: Document):
    for child in doc.element.body.iterchildren():
        if child.tag.endswith("}p"):
            yield "p", Paragraph(child, doc)
        elif child.tag.endswith("}tbl"):
            yield "t", Table(child, doc)


def uniq_cells(row) -> List[str]:
    """合并单元格会重复返回同一内容，压缩连续重复。"""
    out: List[str] = []
    for cell in row.cells:
        text = cell.text.strip()
        if not out or out[-1] != text:
            out.append(text)
    return out


def classify(cells: List[str]) -> Optional[Dict[str, str]]:
    """判断一行是不是字段定义行，返回标准化字段。"""
    if not cells:
        return None

    # 形态 A：name, ident, type, required, desc
    if len(cells) >= 2 and IDENT_RE.match(cells[1]) and not REQUIRED_RE.match(cells[1]):
        rest = cells[2:]
        if rest and TYPE_RE.match(rest[0]):
            type_len = rest[0]
            required = rest[1] if len(rest) > 1 and REQUIRED_RE.match(rest[1]) else ""
            note_start = 2 if required else 1
            note = " ".join(rest[note_start:])
            return {
                "name": cells[0],
                "ident": cells[1],
                "type": type_len,
                "required": required.upper(),
                "desc": note,
            }

    # 形态 B：域名称空白，整体左移
    if cells[0] == "" and len(cells) >= 4:
        if IDENT_RE.match(cells[2]) and TYPE_RE.match(cells[3]):
            type_len = cells[3]
            required = cells[4] if len(cells) > 4 and REQUIRED_RE.match(cells[4]) else ""
            note_start = 5 if required else 4
            note = " ".join(c for c in cells[note_start:] if c)
            return {
                "name": cells[1],
                "ident": cells[2],
                "type": type_len,
                "required": required.upper(),
                "desc": note,
            }

    return None


def parse_func_table(table: Table) -> Optional[Dict[str, Any]]:
    rows = table.rows
    if len(rows) < 4:
        return None

    first = uniq_cells(rows[0])
    if not first or first[0] != "功能代码":
        return None

    funcid_raw = first[1] if len(first) > 1 else ""
    funcid = re.sub(r"[（(].*?[)）]", "", funcid_raw).strip()
    if not funcid:
        return None

    desc = ""
    desc_row = uniq_cells(rows[1])
    if len(desc_row) > 1 and desc_row[0] == "功能描述":
        desc = desc_row[1]

    request_fields: List[Dict[str, str]] = []
    response_fields: List[Dict[str, str]] = []
    error_desc = ""
    remarks: List[str] = []
    section: Optional[str] = None

    for row in rows[2:]:
        cells = uniq_cells(row)
        if not cells:
            continue
        head = cells[0]

        if head == "请求数据":
            section = "request"
            cells = cells[1:]
        elif head == "返回数据":
            section = "response"
            cells = cells[1:]
        elif head == "错误描述":
            section = "error"
            cells = cells[1:]
        elif head == "备注信息":
            section = "remark"
            cells = cells[1:]

        if section == "remark":
            body = " ".join(c for c in cells if c)
            if body:
                remarks.append(body)
            continue

        if section == "error":
            body = " ".join(c for c in cells if c)
            if body:
                error_desc = (error_desc + "\n" + body).strip()
            continue

        if section not in ("request", "response"):
            continue

        # 表头
        if cells and cells[0] == "域名称":
            continue

        # 空行
        if not any(cells):
            continue

        field = classify(cells)
        target = request_fields if section == "request" else response_fields
        if field:
            target.append(field)
        else:
            # 纯描述续行
            tail = " ".join(c for c in cells if c)
            if tail and target:
                target[-1]["desc"] = (target[-1]["desc"] + "\n" + tail).strip()
            elif tail and not target:
                remarks.append(tail)

    # 字段标识统一小写（文档里 Bsflag / bsflag 混用，柜台只认小写）
    for field in request_fields + response_fields:
        field["ident_raw"] = field["ident"]
        field["ident"] = field["ident"].lower()

    return {
        "funcid": funcid,
        "funcid_raw": funcid_raw,
        "desc": desc,
        "request": request_fields,
        "response": response_fields,
        "error": error_desc,
        "remark": "\n".join(remarks),
    }


def main(docx_path: str, out_path: str) -> Dict[str, Any]:
    doc = Document(docx_path)
    result: Dict[str, Any] = {}
    current_h1 = ""
    current_h2 = ""

    for kind, obj in iter_blocks(doc):
        if kind == "p":
            style = obj.style.name
            text = obj.text.strip()
            if not text:
                continue
            if style == "Heading 1":
                current_h1 = text
            elif style == "Heading 2":
                current_h2 = text
            continue

        parsed = parse_func_table(obj)
        if not parsed:
            continue
        parsed["category"] = current_h1
        parsed["section"] = current_h2
        key = parsed["funcid"]
        if key in result and len(result[key]["request"]) >= len(parsed["request"]):
            continue
        result[key] = parsed

    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(result, fh, ensure_ascii=False, indent=1)

    total_req = sum(len(v["request"]) for v in result.values())
    print(f"抽出功能号 {len(result)} 个，请求字段合计 {total_req} 条 -> {out_path}")
    return result


if __name__ == "__main__":
    import sys

    main(sys.argv[1], sys.argv[2])
