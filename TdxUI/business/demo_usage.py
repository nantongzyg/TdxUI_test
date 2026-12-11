# -*- coding: utf-8 -*-
"""使用示例：通用功能号调用。

覆盖场景：
    1. 最简调用（查询类）
    2. 带校验的委托（410411）
    3. 批量调用
    4. 直接用原始报文字符串（兼容 lbm_test 的 Config.ini）

运行前提：
    - Windows x64 + Python 3.8 x64
    - DLL 目录齐全（kcxp.pyd / KCBPCli.dll / kcxpapi.dll 等）
    - 能连通 KCXP 队列
"""

from kcxp_client import KcxpClient, ConnectionConfig, ENVIRONMENTS, make_common_params
from func_registry import registry
import func_specs  # noqa: F401  导入即注册全部 647 个功能号
import funcs_api

def demo_query():
    """示例 1：查询类功能号。

    公共字段（custid/custorgid/orgid/trdpwd...）由 make_common_params
    按 service.py fix_par 的字段集合生成，一次配置全部功能号复用；
    业务参数缺的字段会自动补成空串，不用手写。
    """
    # 在环境模板上填入自己的客户信息
    cfg = ENVIRONMENTS["JZ"]
    cfg.common_params = make_common_params(
        custid="1653032985", orgid="1653", trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call("410503", {
            "market": "0",
            "fundid": "1653032985",
            "stkcode": "000001",
            "qryflag": "1",
            "count": "50",
        })
    for row in rows:
        print(row)


def demo_order():
    """示例 2：委托下单。

    注意 trdpwd 委托时通常必填；operway 沿用 service.py 的 'a'。
    """
    cfg = ENVIRONMENTS["JZ"]
    cfg.common_params = make_common_params(
        custid="1653032985", orgid="1653", trdpwd="135246"
    )

    # 业务字段（有序，不要用 set）
    order = {
        "market": "1",
        "secuid": "A185245149",
        "fundid": "1653032985",
        "stkcode": "600000",
        "bsflag": "B",          # 见 BSFLAG_DICT，B=买入
        "price": "6.58",
        "qty": "100",
        "ordergroup": "",
        "bankcode": "",
        "remark": "",
    }

    # 校验 + 补默认值 + 按文档顺序排列
    prepared = registry.prepare("410411", order)

    with KcxpClient(cfg) as client:
        rows = client.call("410411", prepared)
        # 委托成功会返回 ordersno / orderid / ordergroup
        print(rows[0].get("ordersno"), rows[0].get("orderid"))


def demo_batch(codes):
    """示例 3：批量下单，复用同一个连接。"""
    cfg = ENVIRONMENTS["JZ"]
    cfg.common_params = make_common_params(
        custid="1653032985", orgid="1653", trdpwd="135246"
    )
    results = {}
    with KcxpClient(cfg) as client:
        for code, qty in codes:
            params = registry.prepare("410411", {
                "market": "1",
                "secuid": "A185245149",
                "fundid": "1653032985",
                "stkcode": code,
                "bsflag": "B",
                "price": "6.58",
                "qty": str(qty),
                "ordergroup": "",
                "bankcode": "",
                "remark": "",
            })
            try:
                rows = client.call("410411", params, retries=2)
                results[code] = rows[0] if rows else {}
            except Exception as exc:  # noqa: BLE001
                results[code] = {"error": str(exc)}
    return results


def demo_raw_message():
    """示例 4：直接发原始报文，兼容 lbm_test 的 Config.ini 格式。

    适合把 lbm_test 里已经验证过的报文直接搬过来跑回归。
    """
    cfg = ENVIRONMENTS["LBM_SPB"]
    raw = (
        "funcid:410411,custid:802102304510,custorgid:8021,"
        "trdpwd:hKxqe0OlHiR+q1SEVJEgEw==,netaddr:192.168.19.1,orgid:8021,"
        "operway:6,ext:0,custcert:,netaddr2:,ticket:,market:1,secuid:A219777565,"
        "fundid:802102304510,stkcode:508001,bsflag:B,price:1.0,qty:2000"
    )
    client = KcxpClient(cfg).connect()
    try:
        # bypass 校验，直接把报文交给低层
        rows = client._execute("410411", raw)  # noqa: SLF001
        print(rows)
    finally:
        client.close()


def demo_inspect(funcid):
    """示例 5：查功能号规格，不用翻文档。"""
    spec = registry.get(funcid)
    print(f"{spec.funcid} {spec.desc}")
    print(f"必填 {len(spec.required)} 个：{spec.required}")
    print(f"可选 {len(spec.optional)} 个")
    #print(gen_func_template("410503"))


# 生成模板时的字段处理规则（来自实测 410503 的写法约定）
# 公共字段：进 make_common_params，不做业务参数
_TEMPLATE_COMMON = {"custid", "custorgid", "orgid", "trdpwd"}
# 绑定字段：body 里直接引用 custid（fundid 通常等于客户号）
_TEMPLATE_BIND = {"fundid": "custid"}
# 写死默认值：进 body 但不进函数签名
_TEMPLATE_HARDCODE = {"qryflag": "1", "count": "50"}
# 送空串：不进签名也不进 body，由 call() 的 fill_fields 自动补
_TEMPLATE_OMIT = {"poststr"}
# 有默认值的可选业务参数（进签名，带默认值）
_TEMPLATE_DEFAULTS = {"secuid": ""}


def gen_func_template(funcid: str, env: str = "JZ") -> str:
    """按功能号规格生成可直接复制的调用函数模板。

    规则（与 410503 的实际用法对齐）：
        - custid/orgid/trdpwd → make_common_params
        - fundid → 直接绑定 custid
        - 必填且无默认的字段（market/stkcode...）→ 位置参数
        - secuid / nullable_required 字段（ordergroup...）→ 带默认值的参数
        - qryflag/count → body 里写死
        - poststr 等纯查询控制字段 → 不出现，由 fill_fields 补空串
    """
    spec = registry.get(funcid)
    nullable = set(spec.nullable_required)

    positional, kwargs = [], []
    for name in spec.required:
        if name in _TEMPLATE_COMMON or name in _TEMPLATE_BIND or name in _TEMPLATE_HARDCODE \
                or name in _TEMPLATE_OMIT:
            continue
        if name in _TEMPLATE_DEFAULTS or name in nullable:
            kwargs.append(name)
        else:
            positional.append(name)

    # 函数签名：custid/orgid 在最前（与 fundid_410503 模版一致），
    # 然后是位置参数，最后是带默认值的参数
    args = ["custid", "orgid"] + positional \
           + [f"{name}={_TEMPLATE_DEFAULTS.get(name, '')!r}" for name in kwargs]
    if len(args) > 4:
        sig = ", ".join(args[:3]) + ",\n    " + ", ".join(args[3:])
    else:
        sig = ", ".join(args)

    # call() 的 body：位置参数 + 绑定字段 + 带默认值参数 + 写死值
    body_items = [f'"{n}": {n}' for n in positional]
    body_items += [f'"{n}": {src}' for n, src in _TEMPLATE_BIND.items() if n in spec.required]
    body_items += [f'"{n}": {n}' for n in kwargs]
    body_items += [f'"{n}": {v!r}' for n, v in _TEMPLATE_HARDCODE.items() if n in spec.all_fields]
    body_text = ",\n            ".join(body_items)

    fn_name = f"func_{funcid}"
    return (
        f"# {funcid} {spec.desc}\n"
        f"def {fn_name}({sig}):\n"
        f"    cfg = ENVIRONMENTS[{env!r}]\n"
        f"    cfg.common_params = make_common_params(\n"
        f"        custid=custid, orgid=orgid, trdpwd=\"\"\n"
        f"    )\n"
        f"    with KcxpClient(cfg) as client:\n"
        f"        rows = client.call({funcid!r}, {{\n"
        f"            {body_text},\n"
        f"        }})\n"
        f"    return rows"
    )



def func_410503(custid, orig, market, stkcode):
    # 在环境模板上填入自己的客户信息
    cfg = ENVIRONMENTS["JZ"]
    cfg.common_params = make_common_params(
        custid=custid, orgid=orig, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410503', {
            "market": market,
            "fundid": custid,
            "stkcode": stkcode,
            "qryflag": "1",
            "count": "50",
        })
    for row in rows:
        print(row)

if __name__ == "__main__":
    demo_inspect('410410') #查看功能号调用模板
    rows = funcs_api.call("410410", fundid="1653032985", orgid="1653",
                          market="0", stkcode="000001", bsflag="S", secuid="0034257533", price="1000", env="JZ")#按需填写，非必要的必填项会自动补上。柜台切换：JZ集中 RZRQ融资融券
    print(len(rows))  # 返回了几条记录
    for row in rows:  # 逐条打印
        print(row)
    #func_410503('1653032985', '1653', '0', '000001')
    # demo_order()
    # demo_batch([("600000", 100), ("000001", 200)])
    # demo_raw_message()
