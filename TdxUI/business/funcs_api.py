# -*- coding: utf-8 -*-
"""funcs_api.py — 全部功能号的直接调用函数（自动生成，勿手改）。

由 tools/gen_funcs_api.py 从 func_specs.py + 模版规则生成，
每个功能号一个 func_<funcid> 函数，签名规则见 demo_usage.gen_func_template：

    - custid / orgid 是最前面的两个参数（公共字段）
    - fundid 自动绑定 custid
    - 必填且无默认的字段是位置参数（market, stkcode, price, qty...）
    - secuid / 可空字段带默认值
    - qryflag / count 等控制字段已在函数体内写死
    - 其余字段由 call(fill_fields=True) 自动补空串

用法：
    from funcs_api import func_410503, FUNC_FUNCS

    # 查询（trdpwd 空即可）
    rows = func_410503(custid="1653032985", orgid="1653",
                       market="0", stkcode="000001")
    for row in rows:
        print(row["stkcode"], row["stkname"], row["stkbal"])

    # 委托前请把 trdpwd 传进去（模板里默认为空）
    rows = FUNC_FUNCS["410411"](custid="1653032985", orgid="1653",
                                market="1", stkcode="600000",
                                bsflag="B", price="6.58", qty="100")

注意：所有函数返回 List[Dict]，柜台报错会抛 KcxpExecuteError。
"""

from kcxp_client import KcxpClient, ENVIRONMENTS, make_common_params
import func_specs  # noqa: F401  导入即注册全部功能号

# 文档里「411092、411093」共用一条的情况：运行时拆分为独立功能号
from func_registry import registry as _registry
for _raw in [f for f in _registry.known() if not f.isdigit()]:
    _spec = _registry.get(_raw)
    for _part in _raw.replace("、", ",").split(","):
        _part = _part.strip()
        if _part.isdigit():
            _registry.register(
                _part, env=_spec.env, desc=_spec.desc,
                required=_spec.required, optional=_spec.optional,
                nullable_required=_spec.nullable_required,
            )



# 410101 查询主题名称
def func_410101(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410101', {})
    return rows

# 410102 客户设置主题
def func_410102(custid, orgid, topicname,
    action, remark=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410102', {
            "topicname": topicname,
            "action": action,
            "remark": remark,
        })
    return rows

# 410201 客户总资产查询(新)
def func_410201(custid, orgid, moneytype, assetcategory):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410201', {
            "moneytype": moneytype,
            "assetcategory": assetcategory,
        })
    return rows

# 410203 证券信息
def func_410203(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410203', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 410204 查询机构信息
def func_410204(custid, orgid, qryorgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410204', {
            "qryorgid": qryorgid,
        })
    return rows

# 410205 基金申购赎回交易属性查询
def func_410205(custid, orgid, market,
    stkcode, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410205', {
            "market": market,
            "stkcode": stkcode,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 410206 债券非交易信息
def func_410206(custid, orgid, market,
    stkcode, reqid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410206', {
            "market": market,
            "stkcode": stkcode,
            "reqid": reqid,
        })
    return rows

# 410210 查询7X24转账银行
def func_410210(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410210', {})
    return rows

# 410211 银行业务信息
def func_410211(custid, orgid, bankcode=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410211', {
            "bankcode": bankcode,
        })
    return rows

# 410213 银证通转账银行业务信息
def func_410213(custid, orgid, bankcode=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410213', {
            "bankcode": bankcode,
        })
    return rows

# 410214 REITs基金/可转债/主板股票、封闭式基金/主板ST、*ST/创业板、科创板股票涨跌幅状态查询
def func_410214(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410214', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 410215 柜台债券参数信息查询
def func_410215(custid, orgid, market, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410215', {
            "market": market,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 410220 取字典信息
def func_410220(custid, orgid, dictitem, subitem):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410220', {
            "dictitem": dictitem,
            "subitem": subitem,
        })
    return rows

# 410231 取权证信息
def func_410231(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410231', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 410232 查询当前系统状态
def func_410232(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410232', {})
    return rows

# 410301 用户登陆
def func_410301(custid, orgid, inputtype, inputid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410301', {
            "inputtype": inputtype,
            "inputid": inputid,
        })
    return rows

# 410302 修改密码
def func_410302(custid, orgid, newpwd):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410302', {
            "newpwd": newpwd,
        })
    return rows

# 410303 修改资金密码
def func_410303(custid, orgid, oldfundpwd,
    newfundpwd, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410303', {
            "oldfundpwd": oldfundpwd,
            "newfundpwd": newfundpwd,
            "fundid": fundid or custid,
        })
    return rows

# 410304 查询客户的预留信息
def func_410304(custid, orgid, brhid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410304', {
            "brhid": brhid,
        })
    return rows

# 410305 设置客户预留信息
def func_410305(custid, orgid, brhid,
    presetinfo, remark=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410305', {
            "brhid": brhid,
            "presetinfo": presetinfo,
            "remark": remark,
        })
    return rows

# 410306 同步客户动态令牌
def func_410306(custid, orgid, inputtype,
    inputid, dynpwd1, dynpwd2):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410306', {
            "inputtype": inputtype,
            "inputid": inputid,
            "dynpwd1": dynpwd1,
            "dynpwd2": dynpwd2,
        })
    return rows

# 410307 客户证书获取随机码
def func_410307(custid, orgid, inputtype, inputid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410307', {
            "inputtype": inputtype,
            "inputid": inputid,
        })
    return rows

# 410308 客户动态令牌状态设置
def func_410308(custid, orgid, inputtype,
    inputid, tokenstatus, dynpwd):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410308', {
            "inputtype": inputtype,
            "inputid": inputid,
            "tokenstatus": tokenstatus,
            "dynpwd": dynpwd,
        })
    return rows

# 410309 客户获取一次性动态口令
def func_410309(custid, orgid, inputtype, inputid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410309', {
            "inputtype": inputtype,
            "inputid": inputid,
        })
    return rows

# 410310 客户登陆绑定信息设置
def func_410310(custid, orgid, computername,
    bindtype, bindcontext, bindstatus, otpcode, action, remark=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410310', {
            "computername": computername,
            "bindtype": bindtype,
            "bindcontext": bindcontext,
            "bindstatus": bindstatus,
            "otpcode": otpcode,
            "action": action,
            "remark": remark,
        })
    return rows

# 410311 客户登陆绑定信息查询
def func_410311(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410311', {})
    return rows

# 410312 校验客户交易密码
def func_410312(custid, orgid, inputtype, inputid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410312', {
            "inputtype": inputtype,
            "inputid": inputid,
        })
    return rows

# 410317 客户获取手机一次性动态口令
def func_410317(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410317', {})
    return rows

# 410318 客户账号查询
def func_410318(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410318', {})
    return rows

# 410320 修改联系方式（网上交易使用）
def func_410320(custid, orgid, idtype, idno):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410320', {
            "idtype": idtype,
            "idno": idno,
        })
    return rows

# 410321 客户资料查询
def func_410321(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410321', {})
    return rows

# 410323 修改操作方式
def func_410323(custid, orgid, newoperway, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410323', {
            "newoperway": newoperway,
            "fundid": fundid or custid,
        })
    return rows

# 410324 查询客户开通的操作方式
def func_410324(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410324', {
            "fundid": fundid or custid,
        })
    return rows

# 410325 修改客户联系人信息
def func_410325(custid, orgid, sex,
    occtype, idtype, idno, telno, telno_co, mobileno, fax, email, addr, postid, linkman='', remark=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410325', {
            "sex": sex,
            "occtype": occtype,
            "idtype": idtype,
            "idno": idno,
            "telno": telno,
            "telno_co": telno_co,
            "mobileno": mobileno,
            "fax": fax,
            "email": email,
            "addr": addr,
            "postid": postid,
            "linkman": linkman,
            "remark": remark,
        })
    return rows

# 410326 获取客户资料核查状态
def func_410326(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410326', {})
    return rows

# 410327 设置客户资料核查标识
def func_410327(custid, orgid, verifiedflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410327', {
            "verifiedflag": verifiedflag,
        })
    return rows

# 410328 设置客户登录校验信息
def func_410328(custid, orgid, lockflag,
    pwderrtimes, timeout):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410328', {
            "lockflag": lockflag,
            "pwderrtimes": pwderrtimes,
            "timeout": timeout,
        })
    return rows

# 410330 资金账号开通资金权限查询
def func_410330(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410330', {
            "fundid": fundid or custid,
        })
    return rows

# 410331 外围修改资金账号权限
def func_410331(custid, orgid, rightid,
    action, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410331', {
            "rightid": rightid,
            "action": action,
            "fundid": fundid or custid,
        })
    return rows

# 410332 证券账号开通权限查询
def func_410332(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410332', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 410334 查询深圳报价回购质押折算率
def func_410334(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410334', {})
    return rows

# 410335 客户权限有效期信息查询
def func_410335(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410335', {
            "fundid": fundid or custid,
        })
    return rows

# 410336 外围激活客户权限
def func_410336(custid, orgid, rightid,
    market, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410336', {
            "rightid": rightid,
            "market": market,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410338 外围设置客户批量报价回购非互斥权限
def func_410338(custid, orgid, fhcqx, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410338', {
            "fhcqx": fhcqx,
            "market": market,
        })
    return rows

# 410339 外围查询客户批量报价回购非互斥权限
def func_410339(custid, orgid, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410339', {
            "market": market,
        })
    return rows

# 410341 VIP客户节点信息查询
def func_410341(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410341', {
            "fundid": fundid or custid,
        })
    return rows

# 410342 VIP客户节点信息查询（含在途）
def func_410342(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410342', {
            "fundid": fundid or custid,
        })
    return rows

# 410401 沪港通证券余额查询
def func_410401(custid, orgid, market,
    stkcode, qrynum, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410401', {
            "market": market,
            "stkcode": stkcode,
            "qrynum": qrynum,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410409 取证券余额及当前最新价等,支持三方交易
def func_410409(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410409', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410410 取最大交易数量,支持三方交易
def func_410410(custid, orgid, market,
    stkcode, bsflag, price, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410410', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410411 买卖委托业务,支持三方交易
def func_410411(custid, orgid, market,
    stkcode, bsflag, price, qty, secuid='', ordergroup='', bankcode='', remark='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410411', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ordergroup": ordergroup,
            "bankcode": bankcode,
            "remark": remark,
        })
    return rows

# 410413 委托撤单
def func_410413(custid, orgid, orderdate,
    ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410413', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 410415 委托撤单查询
def func_410415(custid, orgid, orderdate,
    stkcode, ordersno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410415', {
            "orderdate": orderdate,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410420 提前购回
def func_410420(custid, orgid, market,
    matchdate, matchcode, action, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410420', {
            "market": market,
            "matchdate": matchdate,
            "matchcode": matchcode,
            "action": action,
            "fundid": fundid or custid,
        })
    return rows

# 410423 报价回购预约
def func_410423(custid, orgid, market,
    matchdate, matchcode, execdate, action, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410423', {
            "market": market,
            "matchdate": matchdate,
            "matchcode": matchcode,
            "execdate": execdate,
            "action": action,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410424 约定购回购回交易
def func_410424(custid, orgid, ydghsno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410424', {
            "ydghsno": ydghsno,
            "fundid": fundid or custid,
        })
    return rows

# 410426 深圳报价回购预约
def func_410426(custid, orgid, market,
    stkcode, prebooktype, matchdate, matchcode, execdate, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410426', {
            "market": market,
            "stkcode": stkcode,
            "prebooktype": prebooktype,
            "matchdate": matchdate,
            "matchcode": matchcode,
            "execdate": execdate,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410427 深圳报价回购预约取消
def func_410427(custid, orgid, market,
    sysdate, sno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410427', {
            "market": market,
            "sysdate": sysdate,
            "sno": sno,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410428 深圳报价回购预约执行
def func_410428(custid, orgid, market,
    sysdate, sno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410428', {
            "market": market,
            "sysdate": sysdate,
            "sno": sno,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410429 深圳报价回购提前购回
def func_410429(custid, orgid, market,
    brkqty, matchdate, matchcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410429', {
            "market": market,
            "brkqty": brkqty,
            "matchdate": matchdate,
            "matchcode": matchcode,
            "fundid": fundid or custid,
        })
    return rows

# 410430 普通节点和VIP系统间资金划拨
def func_410430(custid, orgid, moneytype,
    fundavl, direct, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410430', {
            "moneytype": moneytype,
            "fundavl": fundavl,
            "direct": direct,
            "fundid": fundid or custid,
        })
    return rows

# 410431 报价回购合约数量调整
def func_410431(custid, orgid, market,
    matchcode, matchdate, adjustqty, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410431', {
            "market": market,
            "matchcode": matchcode,
            "matchdate": matchdate,
            "adjustqty": adjustqty,
            "fundid": fundid or custid,
        })
    return rows

# 410432 深圳报价回购展期取消
def func_410432(custid, orgid, market,
    matchdate, matchcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410432', {
            "market": market,
            "matchdate": matchdate,
            "matchcode": matchcode,
            "fundid": fundid or custid,
        })
    return rows

# 410433 普通节点和VIP系统间证券划拨
def func_410433(custid, orgid, market,
    stkcode, stkavl, direct, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410433', {
            "market": market,
            "stkcode": stkcode,
            "stkavl": stkavl,
            "direct": direct,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410434 委托买卖业务,支持三方交易（新增外围调用）
def func_410434(custid, orgid, market,
    stkcode, bsflag, price, qty, secuid='', ordergroup='', bankcode='', remark='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410434', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ordergroup": ordergroup,
            "bankcode": bankcode,
            "remark": remark,
        })
    return rows

# 410435 查询存管资金账号
def func_410435(custid, orgid, moneytype,
    bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410435', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410436 当日成交查询（微证券专用）
def func_410436(custid, orgid, market,
    stkcode, ordersno, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410436', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410437 交割单查询，根据柜台普通对账的摘要配置打印信息打印单据。微证券专用
def func_410437(custid, orgid, strdate,
    printflag, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410437', {
            "strdate": strdate,
            "printflag": printflag,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410438 外围可转托管数量查询
def func_410438(custid, orgid, market,
    secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410438', {
            "market": market,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410439 转托管委托
def func_410439(custid, orgid, market,
    stkcode, orderqty, feeflag, secuid='', targetseat='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410439', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "feeflag": feeflag,
            "fundid": fundid or custid,
            "secuid": secuid,
            "targetseat": targetseat,
        })
    return rows

# 410440 盘后基金分拆/合并根据昨日申购额得到的建议值
def func_410440(custid, orgid, market,
    bsflag, stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410440', {
            "market": market,
            "bsflag": bsflag,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410442 放弃配售缴款, 支持三方交易
def func_410442(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410442', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410450 重置成本
def func_410450(custid, orgid, market,
    stkcode, costprice, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410450', {
            "market": market,
            "stkcode": stkcode,
            "costprice": costprice,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410451 盈亏费用计算
def func_410451(custid, orgid, market,
    stkcode, price, qty, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410451', {
            "market": market,
            "stkcode": stkcode,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
        })
    return rows

# 410452 未交收明细查询
def func_410452(custid, orgid, market,
    stkcode, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410452', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410453 查询客户属性和资金账号属性
def func_410453(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410453', {
            "fundid": fundid or custid,
        })
    return rows

# 410457 B转H未交收明细查询
def func_410457(custid, orgid, begindate,
    market, stkcode, enddate='', secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410457', {
            "begindate": begindate,
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410458 上证LOF基金转托管委托
def func_410458(custid, orgid, market,
    stkcode, orderqty, feeflag, inofcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410458', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "feeflag": feeflag,
            "inofcode": inofcode,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410460 ETF网下认购申请（现金认购，股票认购）
def func_410460(custid, orgid, market,
    ofcode, bsflag, stkcode, orderqty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410460', {
            "market": market,
            "ofcode": ofcode,
            "bsflag": bsflag,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410462 回购资金占用天数查询
def func_410462(custid, orgid, stkcode, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410462', {
            "stkcode": stkcode,
            "market": market,
        })
    return rows

# 410465 柜台债券外围买卖委托业务接口
def func_410465(custid, orgid, market,
    stkcode, bsflag, price, qty, secuid='', ordergroup='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410465', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ordergroup": ordergroup,
        })
    return rows

# 410466 客户发起定制报价申报
def func_410466(custid, orgid, market,
    stkcode, bsflag, price, qty, secuid='', enddate='', linkman='', linkway='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410466', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "linkman": linkman,
            "linkway": linkway,
        })
    return rows

# 410467 客户发起定制报价查询
def func_410467(custid, orgid, queryflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410467', {
            "queryflag": queryflag,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410468 资金调拨
def func_410468(custid, orgid, outfortuneid,
    infortuneid, moneytype, transtype, fundeffect, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410468', {
            "outfortuneid": outfortuneid,
            "infortuneid": infortuneid,
            "moneytype": moneytype,
            "transtype": transtype,
            "fundeffect": fundeffect,
            "fundid": fundid or custid,
        })
    return rows

# 410469 财富账户证券调拨
def func_410469(custid, orgid, outfortuneid,
    infortuneid, market, stkcode, stkeffect, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410469', {
            "outfortuneid": outfortuneid,
            "infortuneid": infortuneid,
            "market": market,
            "stkcode": stkcode,
            "stkeffect": stkeffect,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410470 场外基金调拨
def func_410470(custid, orgid, outfortuneid,
    infortuneid, tacode, taacc, transacc, ofcode, ofeffect, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410470', {
            "outfortuneid": outfortuneid,
            "infortuneid": infortuneid,
            "tacode": tacode,
            "taacc": taacc,
            "transacc": transacc,
            "ofcode": ofcode,
            "ofeffect": ofeffect,
            "fundid": fundid or custid,
        })
    return rows

# 410471 当日调拨流水查询
def func_410471(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410471', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410472 历史调拨流水查询
def func_410472(custid, orgid, begindate,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410472', {
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410473 场外基金调拨查询
def func_410473(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410473', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410474 场外基金调拨历史查询
def func_410474(custid, orgid, begindate,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410474', {
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410475 财富账户信息查询
def func_410475(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410475', {
            "fundid": fundid or custid,
        })
    return rows

# 410476 股份盈亏汇总查询
def func_410476(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410476', {
            "fundid": fundid or custid,
        })
    return rows

# 410477 财富账户剩余资金拨出
def func_410477(custid, orgid, outfortuneid,
    infortuneid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410477', {
            "outfortuneid": outfortuneid,
            "infortuneid": infortuneid,
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 410490 客户发起定制报价状态设置
def func_410490(custid, orgid, ordersno,
    orderdate, status):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410490', {
            "ordersno": ordersno,
            "orderdate": orderdate,
            "status": status,
        })
    return rows

# 410491 深圳协议询价请求申报
def func_410491(custid, orgid, market,
    stkcode, bsflag, privatequote, orderqty, counterpartypbuid, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410491', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "privatequote": privatequote,
            "orderqty": orderqty,
            "counterpartypbuid": counterpartypbuid,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410492 深圳协议报价请求申报（报价方）
def func_410492(custid, orgid, market,
    stkcode, bsflag, privatequote, orderqty, quotereqid, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410492', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "privatequote": privatequote,
            "orderqty": orderqty,
            "quotereqid": quotereqid,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410493 深圳协议报价回复申报（询价方）
def func_410493(custid, orgid, market,
    stkcode, bsflag, quotereqid, quteinfo, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410493', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "quotereqid": quotereqid,
            "quteinfo": quteinfo,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410494 深圳协议询价和报价、债券现券询价和报价、债券现券点击报价请求撤单申报
def func_410494(custid, orgid, market,
    orderdate, ordersno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410494', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410495 深圳协议询价、债券现券询价、债券现券点击交易委托明细查询
def func_410495(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410495', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410496 深圳协议询价、债券现券询价、债券现券点击交易报价回复明细查询
def func_410496(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410496', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410497 深圳协议询价、债券现券询价、债券现券点击交易成交查询
def func_410497(custid, orgid, market,
    stkcode, begindate, bsflag, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410497', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "bsflag": bsflag,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410498 转发询价请求查询
def func_410498(custid, orgid, market, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410498', {
            "market": market,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 410499 转发报价查询
def func_410499(custid, orgid, market, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410499', {
            "market": market,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 410501 股东查询，查询客户对应的股东代码
def func_410501(custid, orgid, market,
    secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410501', {
            "market": market,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410502 资金查询，查询客户的资金情况
def func_410502(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410502', {
            "fundid": fundid or custid,
        })
    return rows

# 410503 股份明细查询
def func_410503(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410503', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410504 股份汇总查询
def func_410504(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410504', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410505 外围资金账户资金情况查询
def func_410505(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410505', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 410508 客户查询，根据股东内码，查询股东代码
def func_410508(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410508', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 410509 客户查询，根据股东代码，资金账户查询客户代码
def func_410509(custid, orgid, market,
    secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410509', {
            "market": market,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410510 当日委托查询
def func_410510(custid, orgid, market,
    stkcode, ordersno, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410510', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410512 当日成交明细查询
def func_410512(custid, orgid, market,
    stkcode, ordersno, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410512', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410514 当日委托汇总查询,按证券代码和买卖方向
def func_410514(custid, orgid, market,
    stkcode, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410514', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410516 当日成交汇总查询,按证券代码和买卖方向
def func_410516(custid, orgid, market,
    stkcode, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410516', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410522 当日委托汇总查询,ordergroup+stkcode+bsflag
def func_410522(custid, orgid, market,
    stkcode, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410522', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410523 当日资金流水查询
def func_410523(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410523', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410525 历史资金流水查询
def func_410525(custid, orgid, strdate,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410525', {
            "strdate": strdate,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410529 资金可取数查询
def func_410529(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410529', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 410531 客户机构查询
def func_410531(custid, orgid, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410531', {
            "secuid": secuid,
        })
    return rows

# 410533 查询营业部某一业务类别的申报席位，或该营业部特定股东某一业务类别的申报席位
def func_410533(custid, orgid, market,
    bsflag, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410533', {
            "market": market,
            "bsflag": bsflag,
            "secuid": secuid,
        })
    return rows

# 410535 查询资金账户信息
def func_410535(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410535', {
            "fundid": fundid or custid,
        })
    return rows

# 410536 固定期限服务佣金办理
def func_410536(custid, orgid, feeno,
    effectmode, continueflag, continuetime, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410536', {
            "feeno": feeno,
            "effectmode": effectmode,
            "continueflag": continueflag,
            "continuetime": continuetime,
            "fundid": fundid or custid,
        })
    return rows

# 410537 固定期限服务佣金退款
def func_410537(custid, orgid, feeno,
    returnmode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410537', {
            "feeno": feeno,
            "returnmode": returnmode,
            "fundid": fundid or custid,
        })
    return rows

# 410538 一次性服务佣金收取
def func_410538(custid, orgid, moneytype,
    feeno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410538', {
            "moneytype": moneytype,
            "feeno": feeno,
            "fundid": fundid or custid,
        })
    return rows

# 410539 投资咨询产品费用保证金支付
def func_410539(custid, orgid, fundpwd,
    moneytype, depositpayfee, orderid, remark='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410539', {
            "fundpwd": fundpwd,
            "moneytype": moneytype,
            "depositpayfee": depositpayfee,
            "orderid": orderid,
            "fundid": fundid or custid,
            "remark": remark,
        })
    return rows

# 410545 未到期回购查询
def func_410545(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410545', {
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410546 非流通股份余额查询（沪市）
def func_410546(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410546', {
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410547 深圳非流通股份余额查询
def func_410547(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410547', {
            "count": '50',
        })
    return rows

# 410548 股息红利扣税查询
def func_410548(custid, orgid, market,
    stkcode, begindate, posstr, secuid='', enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410548', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410549 一次性服务佣金设置查询
def func_410549(custid, orgid, moneytype):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410549', {
            "moneytype": moneytype,
        })
    return rows

# 410551 一次性服务佣金撤单
def func_410551(custid, orgid, moneytype,
    feeno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410551', {
            "moneytype": moneytype,
            "feeno": feeno,
            "fundid": fundid or custid,
        })
    return rows

# 410552 一次性服务佣金收取查询
def func_410552(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410552', {
            "fundid": fundid or custid,
        })
    return rows

# 410554 资金划拨流水查询
def func_410554(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410554', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410556 上海盘后固定价格交易行情查询
def func_410556(custid, orgid, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410556', {
            "stkcode": stkcode,
            "count": '50',
        })
    return rows

# 410557 客户服务事件综合查询
def func_410557(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410557', {
            "fundid": fundid or custid,
        })
    return rows

# 410558 先行赔付金额查询（沪市）
def func_410558(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410558', {})
    return rows

# 410559 深圳盘后固定价格交易行情查询
def func_410559(custid, orgid, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410559', {
            "stkcode": stkcode,
            "count": '50',
        })
    return rows

# 410561 ETF网下认购申请撤单
def func_410561(custid, orgid, sysdate,
    sno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410561', {
            "sysdate": sysdate,
            "sno": sno,
            "fundid": fundid or custid,
        })
    return rows

# 410562 ETF网下认购申请查询
def func_410562(custid, orgid, sysdate,
    sno, market, ofcode, bsflag, cancelflag, status, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410562', {
            "sysdate": sysdate,
            "sno": sno,
            "market": market,
            "ofcode": ofcode,
            "bsflag": bsflag,
            "cancelflag": cancelflag,
            "status": status,
            "fundid": fundid or custid,
        })
    return rows

# 410564 取同一客户交易台账、转账台账
def func_410564(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410564', {})
    return rows

# 410565 查询客户所属机构
def func_410565(custid, orgid, inputtype, inputid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410565', {
            "inputtype": inputtype,
            "inputid": inputid,
        })
    return rows

# 410568 查询客户消息服务
def func_410568(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410568', {})
    return rows

# 410569 设置客户消息状态
def func_410569(custid, orgid, sendflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410569', {
            "sendflag": sendflag,
        })
    return rows

# 410571 查询客户报价回购品种信息
def func_410571(custid, orgid, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410571', {
            "market": market,
        })
    return rows

# 410572 查询客户未到期的报价回购信息
def func_410572(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410572', {
            "fundid": fundid or custid,
        })
    return rows

# 410573 报价回购对应质押物明细
def func_410573(custid, orgid, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410573', {
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410574 标准券汇总查询
def func_410574(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410574', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410575 质押库标准券明细查询
def func_410575(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410575', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410576 约定购回客户额度查询
def func_410576(custid, orgid, endflag,
    posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410576', {
            "endflag": endflag,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 410578 约定购回延期购回申请
def func_410578(custid, orgid, ydghsno,
    delaydays, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410578', {
            "ydghsno": ydghsno,
            "delaydays": delaydays,
            "fundid": fundid or custid,
        })
    return rows

# 410579 报价回购预约流水查询
def func_410579(custid, orgid, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410579', {
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410583 柜台债券行情查询
def func_410583(custid, orgid, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410583', {
            "market": market,
        })
    return rows

# 410586 意向委托流水查询
def func_410586(custid, orgid, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410586', {
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410587 柜台债券参数信息查询
def func_410587(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410587', {})
    return rows

# 410588 债券基本信息查询
def func_410588(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410588', {})
    return rows

# 410589 ETF成份股清单信息查询
def func_410589(custid, orgid, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410589', {
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 410590 客户融资回购风险查询
def func_410590(custid, orgid, market,
    moneytype, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410590', {
            "market": market,
            "moneytype": moneytype,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410596 报价回购现金质押查询
def func_410596(custid, orgid, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410596', {
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410597 深圳报价回购质权信息查询
def func_410597(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410597', {})
    return rows

# 410598 客户自主行权委托预计所得税查询
def func_410598(custid, orgid, market,
    stkcode, orderqty):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410598', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
        })
    return rows

# 410601 查询转账银行账户
def func_410601(custid, orgid, moneytype,
    bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410601', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410602 查询外部银行账户
def func_410602(custid, orgid, moneytype,
    bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410602', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410603 深圳报价回购产品信息查询
def func_410603(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410603', {})
    return rows

# 410604 报价回购预约流水查询
def func_410604(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410604', {
            "fundid": fundid or custid,
        })
    return rows

# 410605 银证转账
def func_410605(custid, orgid, moneytype,
    fundpwd, bankpwd, banktrantype, tranamt, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410605', {
            "moneytype": moneytype,
            "fundpwd": fundpwd,
            "bankpwd": bankpwd,
            "banktrantype": banktrantype,
            "tranamt": tranamt,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410606 查询银行余额
def func_410606(custid, orgid, moneytype,
    fundpwd, bankpwd, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410606', {
            "moneytype": moneytype,
            "fundpwd": fundpwd,
            "bankpwd": bankpwd,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410607 修改银行密码
def func_410607(custid, orgid, moneytype,
    fundpwd, bankpwd, newbankpwd, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410607', {
            "moneytype": moneytype,
            "fundpwd": fundpwd,
            "bankpwd": bankpwd,
            "newbankpwd": newbankpwd,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 410608 银证转账查询
def func_410608(custid, orgid, moneytype,
    sno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410608', {
            "moneytype": moneytype,
            "sno": sno,
            "fundid": fundid or custid,
        })
    return rows

# 410609 查询深圳客户未到期的报价回购信息
def func_410609(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410609', {
            "fundid": fundid or custid,
        })
    return rows

# 410610 沪深新股申购客户市值额度查询
def func_410610(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410610', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 410611 股转系统证券委托申报
def func_410611(custid, orgid, market,
    bsflag, stkcode, price, qty, secuid='', ordergroup='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410611', {
            "market": market,
            "bsflag": bsflag,
            "stkcode": stkcode,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ordergroup": ordergroup,
        })
    return rows

# 410612 股转系统协议转让行情查询
def func_410612(custid, orgid, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410612', {
            "stkcode": stkcode,
        })
    return rows

# 410614 股转系统取最大交易数量,支持三方交易
def func_410614(custid, orgid, market,
    stkcode, bsflag, price, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410614', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410615 股转系统投资者受限证券查询
def func_410615(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410615', {
            "market": market,
            "secuid": secuid,
            "count": '50',
        })
    return rows

# 410616 查询深圳报价回购客户特定报价
def func_410616(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410616', {
            "fundid": fundid or custid,
        })
    return rows

# 410617 客户基金投资适当性信息维护
def func_410617(custid, orgid, investmentperiod,
    investmenttype, remark=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410617', {
            "investmentperiod": investmentperiod,
            "investmenttype": investmenttype,
            "remark": remark,
        })
    return rows

# 410618 股转市场大宗交易证券查询
def func_410618(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410618', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 410619 上海报价回购客户特定报价查询
def func_410619(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410619', {
            "fundid": fundid or custid,
        })
    return rows

# 410620 资金台账间转账
def func_410620(custid, orgid, outfundid,
    checkpwdflag, outpassword, infundid, moneytype, fundeffect, cashcheck):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410620', {
            "outfundid": outfundid,
            "checkpwdflag": checkpwdflag,
            "outpassword": outpassword,
            "infundid": infundid,
            "moneytype": moneytype,
            "fundeffect": fundeffect,
            "cashcheck": cashcheck,
        })
    return rows

# 410621 外围客户交易账户资金归集
def func_410621(custid, orgid, moneytype,
    cashcheck, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410621', {
            "moneytype": moneytype,
            "cashcheck": cashcheck,
            "fundid": fundid or custid,
        })
    return rows

# 410622 客户特殊手续费查询
def func_410622(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410622', {
            "fundid": fundid or custid,
        })
    return rows

# 410623 Vip客户资金资产同步表查询
def func_410623(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410623', {
            "fundid": fundid or custid,
        })
    return rows

# 410624
def func_410624(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410624', {})
    return rows

# 410625
def func_410625(custid, orgid, endflag, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410625', {
            "endflag": endflag,
            "posstr": posstr,
        })
    return rows

# 410627
def func_410627(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410627', {})
    return rows

# 410628
def func_410628(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410628', {})
    return rows

# 410629
def func_410629(custid, orgid, market,
    stkcode, orderqty, producttype, ghdays, fundusetype, funduse, secuid='', orderamt='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410629', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "producttype": producttype,
            "ghdays": ghdays,
            "fundusetype": fundusetype,
            "funduse": funduse,
            "fundid": fundid or custid,
            "secuid": secuid,
            "orderamt": orderamt,
        })
    return rows

# 410630
def func_410630(custid, orgid, gpzysno,
    market, stkcode, orderqty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410630', {
            "gpzysno": gpzysno,
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410636
def func_410636(custid, orgid, gpzysno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410636', {
            "gpzysno": gpzysno,
            "fundid": fundid or custid,
        })
    return rows

# 410637
def func_410637(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410637', {
            "fundid": fundid or custid,
        })
    return rows

# 410639 约定购回客户额度查询
def func_410639(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410639', {})
    return rows

# 410640 约定购回初始交易，履约交易都调用此功能号。履约交易需要传入关联的合约编号。
def func_410640(custid, orgid, market,
    stkcode, orderqty, ghdays, duerate, secuid='', orderamt='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410640', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "ghdays": ghdays,
            "duerate": duerate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "orderamt": orderamt,
        })
    return rows

# 410641
def func_410641(custid, orgid, market,
    stkcode, orderqty, producttype, ghdays, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410641', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "producttype": producttype,
            "ghdays": ghdays,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410642
def func_410642(custid, orgid, market,
    stkcode, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410642', {
            "market": market,
            "stkcode": stkcode,
            "secuid": secuid,
        })
    return rows

# 410643
def func_410643(custid, orgid, gpzysno,
    market, stkcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410643', {
            "gpzysno": gpzysno,
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
        })
    return rows

# 410644
def func_410644(custid, orgid, market,
    stkcode, producttype):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410644', {
            "market": market,
            "stkcode": stkcode,
            "producttype": producttype,
        })
    return rows

# 410645 股票质押额度修改
def func_410645(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410645', {})
    return rows

# 410646
def func_410646(custid, orgid, gpzysno,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410646', {
            "gpzysno": gpzysno,
            "fundid": fundid or custid,
            "enddate": enddate,
        })
    return rows

# 410647 部分还款申请
def func_410647(custid, orgid, gpzysno,
    itemno, orderqty, orderamt='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410647', {
            "gpzysno": gpzysno,
            "itemno": itemno,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "orderamt": orderamt,
        })
    return rows

# 410648 出借人额度查询
def func_410648(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410648', {})
    return rows

# 410650 查询合约违约状态为追保的合约
def func_410650(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410650', {
            "fundid": fundid or custid,
        })
    return rows

# 410651 查询追保合约需要追保的数量
def func_410651(custid, orgid, gpzysno,
    market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410651', {
            "gpzysno": gpzysno,
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 410652 贷款本金偿还
def func_410652(custid, orgid, gpzysno, backamt):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410652', {
            "gpzysno": gpzysno,
            "backamt": backamt,
        })
    return rows

# 410653 可用于还款资金查询
def func_410653(custid, orgid, gpzysno):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410653', {
            "gpzysno": gpzysno,
        })
    return rows

# 410654 股份部分解除质押申请
def func_410654(custid, orgid, gpzysno,
    itemno, orderqty, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410654', {
            "gpzysno": gpzysno,
            "itemno": itemno,
            "orderqty": orderqty,
            "fundid": fundid or custid,
        })
    return rows

# 410655 客户个性化设置利率查询
def func_410655(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410655', {})
    return rows

# 410656
def func_410656(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410656', {})
    return rows

# 410658 约定购回当日交易查询
def func_410658(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410658', {
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410659 约定购回标的代码查询
def func_410659(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410659', {})
    return rows

# 410660 合约利息偿还申请
def func_410660(custid, orgid, gpzysno, backamt):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410660', {
            "gpzysno": gpzysno,
            "backamt": backamt,
        })
    return rows

# 410661 股转公开发行询价结果查询
def func_410661(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410661', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 410662 查询公开发行询价阶段的证券清单
def func_410662(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410662', {})
    return rows

# 410663 查询公开发行申购阶段的证券清单
def func_410663(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410663', {})
    return rows

# 410664 股转公开发行询价统计结果查询
def func_410664(custid, orgid, market,
    stkcode, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410664', {
            "market": market,
            "stkcode": stkcode,
            "secuid": secuid,
        })
    return rows

# 410665 股转\北交所可转债回售信息查询
def func_410665(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410665', {})
    return rows

# 410668 H股全流通买卖委托
def func_410668(custid, orgid, market,
    stkcode, bsflag, price, qty, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410668', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410672 深圳现券交易点击成交报价申报
def func_410672(custid, orgid, market,
    stkcode, bsflag, trdanonymous, orderprice, orderqty, tradercode, investorid, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410672', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "trdanonymous": trdanonymous,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "tradercode": tradercode,
            "investorid": investorid,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410673 深圳现券交易点击成交报价回复
def func_410673(custid, orgid, market,
    stkcode, bsflag, quteinfo, tradercode, investorid, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410673', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "quteinfo": quteinfo,
            "tradercode": tradercode,
            "investorid": investorid,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410674 深圳现券交易询价请求申报
def func_410674(custid, orgid, market,
    stkcode, bsflag, trdanonymous, orderprice, orderqty, tradercode, investorid, cptraderinfo, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410674', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "trdanonymous": trdanonymous,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "tradercode": tradercode,
            "investorid": investorid,
            "cptraderinfo": cptraderinfo,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410675 深圳债券现券交易询价成交报价申报
def func_410675(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, quotereqid, tradercode, investorid, cpmemberid, cptradercode, cpinvestorid, cpinvestortype, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410675', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "quotereqid": quotereqid,
            "tradercode": tradercode,
            "investorid": investorid,
            "cpmemberid": cpmemberid,
            "cptradercode": cptradercode,
            "cpinvestorid": cpinvestorid,
            "cpinvestortype": cpinvestortype,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410676 深圳债券现券交易询价成交报价回复申报
def func_410676(custid, orgid, market,
    stkcode, bsflag, quotereqid, quteinfo, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410676', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "quotereqid": quotereqid,
            "quteinfo": quteinfo,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410677 深圳现券协商成交申报
def func_410677(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, tradercode, investorid, cpmemberid, cptradercode, cpinvestorid, confirmid, memo, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410677', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "tradercode": tradercode,
            "investorid": investorid,
            "cpmemberid": cpmemberid,
            "cptradercode": cptradercode,
            "cpinvestorid": cpinvestorid,
            "confirmid": confirmid,
            "memo": memo,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410678 深圳现券协商成交申报回复
def func_410678(custid, orgid, market,
    stkcode, bsflag, trdreportid, orderprice, orderqty, tradercode, investorid, cpmemberid, cptradercode, cpinvestorid, cpinvestortype, confirmid, memo, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410678', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "trdreportid": trdreportid,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "tradercode": tradercode,
            "investorid": investorid,
            "cpmemberid": cpmemberid,
            "cptradercode": cptradercode,
            "cpinvestorid": cpinvestorid,
            "cpinvestortype": cpinvestortype,
            "confirmid": confirmid,
            "memo": memo,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410679 深圳现券成交申报、现券竞买发起、现券竞买应价撤单
def func_410679(custid, orgid, market,
    orderdate, ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410679', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 410680 深圳现券协商成交委托查询
def func_410680(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410680', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410681 深圳现券协商成交成交查询
def func_410681(custid, orgid, market,
    stkcode, ordersno, posstr, begindate, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410681', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "posstr": posstr,
            "begindate": begindate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410682 深圳现券协商成交转发成交申报查询
def func_410682(custid, orgid, stkcode,
    side, posstr, tradercode, investorid, confirmid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410682', {
            "stkcode": stkcode,
            "side": side,
            "posstr": posstr,
            "tradercode": tradercode,
            "investorid": investorid,
            "confirmid": confirmid,
            "count": '50',
        })
    return rows

# 410683 深圳现券点击成交报价申报行情查询
def func_410683(custid, orgid, stkcode, side):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410683', {
            "stkcode": stkcode,
            "side": side,
        })
    return rows

# 410684 深圳现券询价成交转发询价请求查询
def func_410684(custid, orgid, market,
    stkcode, side, posstr, investorid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410684', {
            "market": market,
            "stkcode": stkcode,
            "side": side,
            "posstr": posstr,
            "investorid": investorid,
            "count": '50',
        })
    return rows

# 410685 深圳现券询价成交转发报价查询
def func_410685(custid, orgid, market,
    stkcode, quotereqid, posstr, tradercode, investorid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410685', {
            "market": market,
            "stkcode": stkcode,
            "quotereqid": quotereqid,
            "posstr": posstr,
            "tradercode": tradercode,
            "investorid": investorid,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410686 深圳现券竞买成交预约信息查询
def func_410686(custid, orgid, market,
    stkcode, bidid, qrytype, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410686', {
            "market": market,
            "stkcode": stkcode,
            "bidid": bidid,
            "qrytype": qrytype,
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410687 深圳现券竞买应价行情查询
def func_410687(custid, orgid, hqzqdm, hqjmccbh):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410687', {
            "hqzqdm": hqzqdm,
            "hqjmccbh": hqjmccbh,
        })
    return rows

# 410688 深圳现券竞买预约、发起、应价申报
def func_410688(custid, orgid, market,
    stkcode, bsflag, orderqty, orderprice, bidexecinsttype, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410688', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderqty": orderqty,
            "orderprice": orderprice,
            "bidexecinsttype": bidexecinsttype,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410689 深圳现券竞买预约委托查询
def func_410689(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410689', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410690 深圳现券竞买预约成交查询
def func_410690(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410690', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 410691 深圳现券竞买预约撤单
def func_410691(custid, orgid, ordersno,
    sysdate, market, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410691', {
            "ordersno": ordersno,
            "sysdate": sysdate,
            "market": market,
            "fundid": fundid or custid,
        })
    return rows

# 410692 沪深债券交易参数查询
def func_410692(custid, orgid, market,
    stkcode, tradtype, qrytype):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410692', {
            "market": market,
            "stkcode": stkcode,
            "tradtype": tradtype,
            "qrytype": qrytype,
            "count": '50',
        })
    return rows

# 410695 深圳现券可解除成交查询
def func_410695(custid, orgid, orderid,
    stkcode, matchcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410695', {
            "orderid": orderid,
            "stkcode": stkcode,
            "matchcode": matchcode,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 410697 上海报价回购质权信息查询
def func_410697(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410697', {})
    return rows

# 410698 北京债券现券协商成交申报
def func_410698(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, tradercode, cpmemberid, cptradercode, confirmid, memo, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410698', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "tradercode": tradercode,
            "cpmemberid": cpmemberid,
            "cptradercode": cptradercode,
            "confirmid": confirmid,
            "memo": memo,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 410699 深圳债券回售转售申报
def func_410699(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, confernum, secuid='', ownertype='', targetseat='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410699', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "confernum": confernum,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
            "targetseat": targetseat,
        })
    return rows

# 410701 设置数字签名
def func_410701(custid, orgid, identitysign):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410701', {
            "identitysign": identitysign,
        })
    return rows

# 410702 设置客户的扩展属性
def func_410702(custid, orgid, extprop):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410702', {
            "extprop": extprop,
        })
    return rows

# 410708 银证转账历史查询
def func_410708(custid, orgid, moneytype,
    sno, begindate, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410708', {
            "moneytype": moneytype,
            "sno": sno,
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410720 维护客户订阅状态
def func_410720(custid, orgid, operdate,
    strsno, endsno, busitype, checkflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410720', {
            "operdate": operdate,
            "strsno": strsno,
            "endsno": endsno,
            "busitype": busitype,
            "checkflag": checkflag,
            "fundid": fundid or custid,
        })
    return rows

# 410722 客户订阅设置
def func_410722(custid, orgid, productid,
    procductname, brhid, moneytype, busitype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410722', {
            "productid": productid,
            "procductname": procductname,
            "brhid": brhid,
            "moneytype": moneytype,
            "busitype": busitype,
            "fundid": fundid or custid,
        })
    return rows

# 410750 第三方收费结构
def func_410750(custid, orgid, moneytype,
    feetype, otherfee, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410750', {
            "moneytype": moneytype,
            "feetype": feetype,
            "otherfee": otherfee,
            "fundid": fundid or custid,
        })
    return rows

# 410753 密码校验
def func_410753(custid, orgid, fundpwd, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410753', {
            "fundpwd": fundpwd,
            "fundid": fundid or custid,
        })
    return rows

# 410754 资金资料查询
def func_410754(custid, orgid, fundpwd,
    moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410754', {
            "fundpwd": fundpwd,
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 410766 回售转售行情查询
def func_410766(custid, orgid, market,
    posstr, seat=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410766', {
            "market": market,
            "posstr": posstr,
            "seat": seat,
            "count": '50',
        })
    return rows

# 410864 柜台理财产品转让联系人信息查询
def func_410864(custid, orgid, name, telno):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410864', {
            "name": name,
            "telno": telno,
        })
    return rows

# 410865 柜台理财产品份额转让费用计算
def func_410865(custid, orgid, ofcode,
    bsflag, orderprice, orderqty, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410865', {
            "ofcode": ofcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "fundid": fundid or custid,
        })
    return rows

# 410877 柜台理财产品行情查询
def func_410877(custid, orgid, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410877', {
            "market": market,
        })
    return rows

# 410878 柜台理财产品份额转让业务
def func_410878(custid, orgid, market,
    tacode, taacc, transacc, ofcode, bsflag, orderid, orderprice, orderqty, confernum, deaddate, linkname, linktelno, oldorderid='', remark='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410878', {
            "market": market,
            "tacode": tacode,
            "taacc": taacc,
            "transacc": transacc,
            "ofcode": ofcode,
            "bsflag": bsflag,
            "orderid": orderid,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "confernum": confernum,
            "deaddate": deaddate,
            "linkname": linkname,
            "linktelno": linktelno,
            "fundid": fundid or custid,
            "oldorderid": oldorderid,
            "remark": remark,
        })
    return rows

# 410879 柜台理财产品份额转让撤单
def func_410879(custid, orgid, orderid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410879', {
            "orderid": orderid,
            "fundid": fundid or custid,
        })
    return rows

# 410900 柜台理财产品委托查询
def func_410900(custid, orgid, tacode,
    ofcode, bsflag, orderid, orderdate, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410900', {
            "tacode": tacode,
            "ofcode": ofcode,
            "bsflag": bsflag,
            "orderid": orderid,
            "orderdate": orderdate,
            "fundid": fundid or custid,
        })
    return rows

# 410954 黑名单证券查询
def func_410954(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410954', {})
    return rows

# 410978 报价回购质押物查询
def func_410978(custid, orgid, market,
    stkcode, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410978', {
            "market": market,
            "stkcode": stkcode,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410979 成交明细查询
def func_410979(custid, orgid, market,
    stkcode, ordersno, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410979', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 410980 历史资产查询
def func_410980(custid, orgid, sysdate, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410980', {
            "sysdate": sysdate,
            "fundid": fundid or custid,
        })
    return rows

# 410985 自主行权业务
def func_410985(custid, orgid, market,
    stkcode, bsflag, bsflag_sub, orderqty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410985', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "bsflag_sub": bsflag_sub,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410986 取自主行权可委托数量
def func_410986(custid, orgid, market,
    stkcode, bsflag, bsflag_sub, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410986', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "bsflag_sub": bsflag_sub,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 410987 自主行权委托撤单
def func_410987(custid, orgid, orderdate,
    ordersno, ordergroup=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410987', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "ordergroup": ordergroup,
        })
    return rows

# 410989 自主行权委托查询
def func_410989(custid, orgid, bsflag,
    bsflag_sub, qryrec, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410989', {
            "bsflag": bsflag,
            "bsflag_sub": bsflag_sub,
            "qryrec": qryrec,
            "fundid": fundid or custid,
        })
    return rows

# 410990 股权激励人员信息查询
def func_410990(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410990', {})
    return rows

# 410994 资产明细查询
def func_410994(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410994', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 410995 深圳大宗交易行情查询
def func_410995(custid, orgid, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410995', {
            "stkcode": stkcode,
        })
    return rows

# 410996 上海大宗交易行情查询
def func_410996(custid, orgid, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('410996', {
            "stkcode": stkcode,
        })
    return rows

# 411000 深圳债券协议回购委托申报
def func_411000(custid, orgid, market,
    bsflag, duerate, secuid='', ownertype='', orderamt='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411000', {
            "market": market,
            "bsflag": bsflag,
            "duerate": duerate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
            "orderamt": orderamt,
        })
    return rows

# 411001 深圳债券协议回购委托撤单申报
def func_411001(custid, orgid, market,
    orderdate, ordersno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411001', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411002 深圳债券协议回购委托流水查询
def func_411002(custid, orgid, market,
    begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411002', {
            "market": market,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411003 深圳债券协议回购成交查询
def func_411003(custid, orgid, market,
    begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411003', {
            "market": market,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411004 深圳债券协议回购合约查询
def func_411004(custid, orgid, market,
    zqzysno, queryflag, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411004', {
            "market": market,
            "zqzysno": zqzysno,
            "queryflag": queryflag,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "count": '50',
        })
    return rows

# 411005 密码服务委托申报
def func_411005(custid, orgid, market,
    stkcode, validationtype, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411005', {
            "market": market,
            "stkcode": stkcode,
            "validationtype": validationtype,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411006 上海债券协议回购委托流水查询
def func_411006(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411006', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411007 债券协议回购成交查询
def func_411007(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411007', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411008 债券协议回购合约查询
def func_411008(custid, orgid, market,
    stkcode, matchcode, queryflag, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411008', {
            "market": market,
            "stkcode": stkcode,
            "matchcode": matchcode,
            "queryflag": queryflag,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411013 场内产品适当性信息查询
def func_411013(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411013', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 411015 客户适当性信息查询
def func_411015(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411015', {})
    return rows

# 411016 客户与场内产品适当性匹配校验
def func_411016(custid, orgid, market,
    stkcode, bsflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411016', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
        })
    return rows

# 411017 记录场内业务风险揭示书签署流水
def func_411017(custid, orgid, signtype,
    version, market, stkcode, bsflag, confirmflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411017', {
            "signtype": signtype,
            "version": version,
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "confirmflag": confirmflag,
        })
    return rows

# 411020 查询客户的资金情况(资金表单表查询，不含创新业务)
def func_411020(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411020', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 411021 补偿资产明细查询
def func_411021(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411021', {
            "fundid": fundid or custid,
        })
    return rows

# 411022 证券首次交易校验
def func_411022(custid, orgid, market,
    stkcode, bsflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411022', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
        })
    return rows

# 411023 记录证券首次交易风险揭示书签署流水
def func_411023(custid, orgid, market,
    stkcode, bsflag, version, risksignsno=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411023', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "version": version,
            "risksignsno": risksignsno,
        })
    return rows

# 411024 上海债券协议回购成交申报
def func_411024(custid, orgid, market,
    stkcode, bsflag, companyoperid, taroperid, tradedate, tradematchcode, quoterefid, ordtype, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411024', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "companyoperid": companyoperid,
            "taroperid": taroperid,
            "tradedate": tradedate,
            "tradematchcode": tradematchcode,
            "quoterefid": quoterefid,
            "ordtype": ordtype,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411025 上海债券协议回购撤单申报
def func_411025(custid, orgid, market,
    orderdate, ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411025', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 411027 上海债券协议回购非公开报价行情查询
def func_411027(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411027', {})
    return rows

# 411029 上海债券协议回购公开报价行情查询
def func_411029(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411029', {})
    return rows

# 411030 当日委托查询（不含创新业务）
def func_411030(custid, orgid, market,
    stkcode, ordersno, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411030', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411031 上海债券协议回购意向申报
def func_411031(custid, orgid, market,
    stkcode, bsflag, ghdays, companyoperid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411031', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "ghdays": ghdays,
            "companyoperid": companyoperid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411032 上海债券协议回购报价申报
def func_411032(custid, orgid, market,
    stkcode, bsflag, companyoperid, taroperid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411032', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "companyoperid": companyoperid,
            "taroperid": taroperid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411033 上海债券协议回购转发行情查询
def func_411033(custid, orgid, trdtype,
    tradercode, confernum, posstr, qryrec, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411033', {
            "trdtype": trdtype,
            "tradercode": tradercode,
            "confernum": confernum,
            "posstr": posstr,
            "qryrec": qryrec,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411034 上海债券协议回购转发明细行情查询
def func_411034(custid, orgid, tradeid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411034', {
            "tradeid": tradeid,
        })
    return rows

# 411035 上海报价回购组合产品合约查询
def func_411035(custid, orgid, market,
    reqsno, contracttype, status, begindate, queryflag, qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411035', {
            "market": market,
            "reqsno": reqsno,
            "contracttype": contracttype,
            "status": status,
            "begindate": begindate,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 411036 上海报价回购组合产品合约明细查询
def func_411036(custid, orgid, market,
    reqsno, contracttype, status, begindate, queryflag, qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411036', {
            "market": market,
            "reqsno": reqsno,
            "contracttype": contracttype,
            "status": status,
            "begindate": begindate,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 411037 上海报价回购组合产品委托明细查询
def func_411037(custid, orgid, market,
    reqsno, begindate, qryrec, posstr, enddate='', comprodcode='', prodcode=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411037', {
            "market": market,
            "reqsno": reqsno,
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
            "comprodcode": comprodcode,
            "prodcode": prodcode,
        })
    return rows

# 411040 当日成交明细查询（不含创新业务）
def func_411040(custid, orgid, market,
    stkcode, ordersno, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411040', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411041 上海债券协议回购委托质押明细查询
def func_411041(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411041', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411050 深圳债券协议回购成交申报
def func_411050(custid, orgid, market,
    bsflag, execid, investorid, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411050', {
            "market": market,
            "bsflag": bsflag,
            "execid": execid,
            "investorid": investorid,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 411051 深圳债券协议回购转发成交请求查询
def func_411051(custid, orgid, trdtype,
    trdmatchid, cptradercode, cpinvestorid, posstr, qryrec, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411051', {
            "trdtype": trdtype,
            "trdmatchid": trdmatchid,
            "cptradercode": cptradercode,
            "cpinvestorid": cpinvestorid,
            "posstr": posstr,
            "qryrec": qryrec,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411052 深圳债券协议回购委托质押券查询
def func_411052(custid, orgid, market,
    orderdate, ordersno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411052', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411053 深圳债券协议回购成交质押券查询
def func_411053(custid, orgid, market,
    sysdate, matchsno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411053', {
            "market": market,
            "sysdate": sysdate,
            "matchsno": matchsno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411054 深圳债券协议回购合约质押券查询
def func_411054(custid, orgid, market,
    zqzysno, queryflag, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411054', {
            "market": market,
            "zqzysno": zqzysno,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411055 深圳债券协议回购转发成交请求质押券查询
def func_411055(custid, orgid, execid,
    qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411055', {
            "execid": execid,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411056 深圳债券协议回购可质押券查询
def func_411056(custid, orgid, market,
    qryrec, posstr, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411056', {
            "market": market,
            "qryrec": qryrec,
            "posstr": posstr,
            "secuid": secuid,
        })
    return rows

# 411057 初始交易委托校验查询
def func_411057(custid, orgid, market,
    stkcode, orderqty, orderamt=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411057', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "orderamt": orderamt,
        })
    return rows

# 411058 查询客户报价回购组合产品品种信息
def func_411058(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411058', {
            "count": '50',
        })
    return rows

# 411080 跨境理财通签约关系查询
def func_411080(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411080', {})
    return rows

# 411081 跨境理财通划拨额度查询
def func_411081(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411081', {})
    return rows

# 411082 跨境理财通划拨流水查询
def func_411082(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411082', {})
    return rows

# 411083 跨境理财通资金汇出
def func_411083(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411083', {})
    return rows

# 411090 网络投票信息揭示
def func_411090(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411090', {})
    return rows

# 411091 不动产基金非定向扩募信息查询
def func_411091(custid, orgid, stkcode,
    posstr, qrynum):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411091', {
            "stkcode": stkcode,
            "posstr": posstr,
            "qrynum": qrynum,
        })
    return rows

# 411092 VIP客户资金股份划拨流水查询
def func_411092(custid, orgid, market,
    begindate, biztype, direct, status, stkcode, posstr, qrynum, secuid='', enddate='', extsno='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411092', {
            "market": market,
            "begindate": begindate,
            "biztype": biztype,
            "direct": direct,
            "status": status,
            "stkcode": stkcode,
            "posstr": posstr,
            "qrynum": qrynum,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "extsno": extsno,
            "qryflag": '1',
        })
    return rows

# 411093 VIP客户资金股份划拨流水查询
def func_411093(custid, orgid, market,
    begindate, biztype, direct, status, stkcode, posstr, qrynum, secuid='', enddate='', extsno='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411093', {
            "market": market,
            "begindate": begindate,
            "biztype": biztype,
            "direct": direct,
            "status": status,
            "stkcode": stkcode,
            "posstr": posstr,
            "qrynum": qrynum,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "extsno": extsno,
            "qryflag": '1',
        })
    return rows

# 411094 不动产基金扩募配售客户额度查询
def func_411094(custid, orgid, market,
    stkcode, posstr, qrynum, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411094', {
            "market": market,
            "stkcode": stkcode,
            "posstr": posstr,
            "qrynum": qrynum,
            "secuid": secuid,
        })
    return rows

# 411095 北交所代码转换查询
def func_411095(custid, orgid, stkcode, oldstkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411095', {
            "stkcode": stkcode,
            "oldstkcode": oldstkcode,
        })
    return rows

# 411100 深圳债券借贷委托申报
def func_411100(custid, orgid, market,
    bsflag, confernum, tradercode, investorid, cpmemberid, cptradercode, cpinvestorid, supplemental, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411100', {
            "market": market,
            "bsflag": bsflag,
            "confernum": confernum,
            "tradercode": tradercode,
            "investorid": investorid,
            "cpmemberid": cpmemberid,
            "cptradercode": cptradercode,
            "cpinvestorid": cpinvestorid,
            "supplemental": supplemental,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 411101 深圳债券借贷成交申报
def func_411101(custid, orgid, market,
    trdreportid, bsflag, tradercode, investorid, custfullname, cpmemberid, cptradercode, cpinvestorid, supplemental, stkcode, orderqty, duerate, confernum, ghdays, substcash, allocsettlcurramt, accruedinterestamt, settlcurramt, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411101', {
            "market": market,
            "trdreportid": trdreportid,
            "bsflag": bsflag,
            "tradercode": tradercode,
            "investorid": investorid,
            "custfullname": custfullname,
            "cpmemberid": cpmemberid,
            "cptradercode": cptradercode,
            "cpinvestorid": cpinvestorid,
            "supplemental": supplemental,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "duerate": duerate,
            "confernum": confernum,
            "ghdays": ghdays,
            "substcash": substcash,
            "allocsettlcurramt": allocsettlcurramt,
            "accruedinterestamt": accruedinterestamt,
            "settlcurramt": settlcurramt,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 411102 深圳债券借贷委托撤单申报
def func_411102(custid, orgid, market,
    orderdate, ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411102', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 411103 深圳债券借贷委托流水查询
def func_411103(custid, orgid, market,
    ordersno, stkcode, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411103', {
            "market": market,
            "ordersno": ordersno,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411104 深圳债券借贷成交查询
def func_411104(custid, orgid, market,
    ordersno, stkcode, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411104', {
            "market": market,
            "ordersno": ordersno,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411105 深圳债券借贷合约查询
def func_411105(custid, orgid, market,
    targetstkcode, jdsno, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411105', {
            "market": market,
            "targetstkcode": targetstkcode,
            "jdsno": jdsno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411106 深圳债券借贷委托流水明细查询
def func_411106(custid, orgid, market,
    orderdate, ordersno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411106', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411107 深圳债券借贷成交明细查询
def func_411107(custid, orgid, market,
    sysdate, matchsno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411107', {
            "market": market,
            "sysdate": sysdate,
            "matchsno": matchsno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411108 深圳债券借贷合约明细查询
def func_411108(custid, orgid, market,
    jdsno, stkcode, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411108', {
            "market": market,
            "jdsno": jdsno,
            "stkcode": stkcode,
            "qryrec": qryrec,
            "posstr": posstr,
            "qryflag": '1',
        })
    return rows

# 411109 深圳债券借贷转发成交请求查询
def func_411109(custid, orgid, tradercode,
    investorid, confirmid, trdtype, market, stkcode, applid, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411109', {
            "tradercode": tradercode,
            "investorid": investorid,
            "confirmid": confirmid,
            "trdtype": trdtype,
            "market": market,
            "stkcode": stkcode,
            "applid": applid,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 411110 深圳债券借贷转发成交请求明细查询
def func_411110(custid, orgid, sysdate,
    trdreportid, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411110', {
            "sysdate": sysdate,
            "trdreportid": trdreportid,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 411111 深圳债券借贷可质押券查询
def func_411111(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411111', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 411112 深圳债券标的券信息查询
def func_411112(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411112', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 411201 报价行情查询
def func_411201(custid, orgid, recnum,
    market, spcustid, spsecuid, tofundid, stkcode, bsflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411201', {
            "recnum": recnum,
            "market": market,
            "spcustid": spcustid,
            "spsecuid": spsecuid,
            "tofundid": tofundid,
            "stkcode": stkcode,
            "bsflag": bsflag,
        })
    return rows

# 411202 客户定制查询
def func_411202(custid, orgid, market,
    stkcode, status):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411202', {
            "market": market,
            "stkcode": stkcode,
            "status": status,
        })
    return rows

# 411203 客户定制新增接口
def func_411203(custid, orgid, market,
    stkcode, orderqty, orderprice, side, linkname, linktelno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411203', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "orderprice": orderprice,
            "side": side,
            "linkname": linkname,
            "linktelno": linktelno,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411204 客户定制修改接口
def func_411204(custid, orgid, recnum,
    orderqty, orderprice, linkname, linktelno):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411204', {
            "recnum": recnum,
            "orderqty": orderqty,
            "orderprice": orderprice,
            "linkname": linkname,
            "linktelno": linktelno,
        })
    return rows

# 411205 客户定制取消接口
def func_411205(custid, orgid, recnum):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411205', {
            "recnum": recnum,
        })
    return rows

# 411206 报价行情发布接口
def func_411206(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, ytm, yte, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411206', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "ytm": ytm,
            "yte": yte,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411207 报价行情取消
def func_411207(custid, orgid, recnum):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411207', {
            "recnum": recnum,
        })
    return rows

# 411208 点选成交委托接口
def func_411208(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, recnum, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411208', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "recnum": recnum,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411311 上海债券三方回购转发行情查询
def func_411311(custid, orgid, trdtype,
    tradercode, confernum, posstr, qryrec, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411311', {
            "trdtype": trdtype,
            "tradercode": tradercode,
            "confernum": confernum,
            "posstr": posstr,
            "qryrec": qryrec,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411312 上海债券三方回购转发明细行情查询
def func_411312(custid, orgid, tradeid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411312', {
            "tradeid": tradeid,
        })
    return rows

# 411511 当日委托查询
def func_411511(custid, orgid, strdate,
    market, stkcode, ordersno, enddate='', secuid='', ordergroup='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411511', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "ordergroup": ordergroup,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411513 历史成交明细查询
def func_411513(custid, orgid, strdate,
    market, stkcode, enddate='', secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411513', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411515 历史委托汇总查询,按证券代码和买卖方向
def func_411515(custid, orgid, strdate,
    market, stkcode, enddate='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411515', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "enddate": enddate,
            "bankcode": bankcode,
        })
    return rows

# 411517 成交汇总查询,按证券代码和买卖方向
def func_411517(custid, orgid, strdate,
    market, stkcode, enddate='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411517', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "enddate": enddate,
            "bankcode": bankcode,
        })
    return rows

# 411518 新股配号查询
def func_411518(custid, orgid, strdate,
    stkcode, enddate='', secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411518', {
            "strdate": strdate,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411520 交割单查询，根据柜台普通对账的摘要配置打印信息打印单据
def func_411520(custid, orgid, strdate,
    printflag, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411520', {
            "strdate": strdate,
            "printflag": printflag,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411521 对账单查询
def func_411521(custid, orgid, strdate,
    printflag, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411521', {
            "strdate": strdate,
            "printflag": printflag,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411525 对账单查询
def func_411525(custid, orgid, strdate,
    moneytype, printflag, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411525', {
            "strdate": strdate,
            "moneytype": moneytype,
            "printflag": printflag,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411529 资金可取数查询
def func_411529(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411529', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 411545 资管份额转让T+0委托
def func_411545(custid, orgid, market,
    orderqty, orderprice, taacc, ofcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411545', {
            "market": market,
            "orderqty": orderqty,
            "orderprice": orderprice,
            "taacc": taacc,
            "ofcode": ofcode,
            "fundid": fundid or custid,
        })
    return rows

# 411547 客户从外围查询市值中签数据(新股申购、市值配售)
def func_411547(custid, orgid, market,
    stkcode, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411547', {
            "market": market,
            "stkcode": stkcode,
            "secuid": secuid,
        })
    return rows

# 411548 客户从外围发起配售中签缴款优先级设置
def func_411548(custid, orgid, matchdate,
    market, stkcode, clearsno, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411548', {
            "matchdate": matchdate,
            "market": market,
            "stkcode": stkcode,
            "clearsno": clearsno,
            "secuid": secuid,
        })
    return rows

# 411549 沪深新股新债清单查询
def func_411549(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411549', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 411550 客户从外围解冻中签预冻结资金
def func_411550(custid, orgid, matchdate, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411550', {
            "matchdate": matchdate,
            "fundid": fundid or custid,
        })
    return rows

# 411551 RTGS成交查询
def func_411551(custid, orgid, matchcode,
    orderid, moneytype, market, stkcode, posstr, secuid='', seat='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411551', {
            "matchcode": matchcode,
            "orderid": orderid,
            "moneytype": moneytype,
            "market": market,
            "stkcode": stkcode,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "seat": seat,
            "count": '50',
        })
    return rows

# 411552 RTGS交收状态查询
def func_411552(custid, orgid, market,
    orderid, stkcode, status, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411552', {
            "market": market,
            "orderid": orderid,
            "stkcode": stkcode,
            "status": status,
            "fundid": fundid or custid,
            "secuid": secuid,
            "count": '50',
        })
    return rows

# 411553 要约收购收购信息查询
def func_411553(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411553', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 411555 回购业务资产查询
def func_411555(custid, orgid, fortuneid,
    busidirect, busikind, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411555', {
            "fortuneid": fortuneid,
            "busidirect": busidirect,
            "busikind": busikind,
            "fundid": fundid or custid,
        })
    return rows

# 411560 客户从外围查询市值中签数据(新股申购、市值配售)
def func_411560(custid, orgid, market,
    stkcode, issuetype, begindate, secuid='', enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411560', {
            "market": market,
            "stkcode": stkcode,
            "issuetype": issuetype,
            "begindate": begindate,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 411600 综合资金查询(含创新业务)
def func_411600(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411600', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 411601 查询客户国债预发行持仓明细
def func_411601(custid, orgid, market,
    stkcode, trddate, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411601', {
            "market": market,
            "stkcode": stkcode,
            "trddate": trddate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 411602 查询客户国债预发行平仓明细
def func_411602(custid, orgid, market,
    stkcode, closedate, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411602', {
            "market": market,
            "stkcode": stkcode,
            "closedate": closedate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 411603 查询客户国债预发行应付履约金明细。411603这个现在也是明细，与411601有点重复,一开始时平仓时查询用的
def func_411603(custid, orgid, market,
    stkcode, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411603', {
            "market": market,
            "stkcode": stkcode,
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 411604 查询客户ETF篮各成分股的持仓数量
def func_411604(custid, orgid, market,
    etfcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411604', {
            "market": market,
            "etfcode": etfcode,
            "fundid": fundid or custid,
        })
    return rows

# 411605 资金查询(含创新业务)
def func_411605(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411605', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 411606 当日委托查询(含创新业务)
def func_411606(custid, orgid, market,
    stkcode, ordersno, secuid='', bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411606', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "bankcode": bankcode,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411607 当日成交查询(含创新业务)
def func_411607(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411607', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 411608 资金汇总查询(含创新业务)
def func_411608(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411608', {
            "fundid": fundid or custid,
        })
    return rows

# 411816 报价回购批量委托保留额度设置
def func_411816(custid, orgid, reservamt,
    market, action, begindate, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411816', {
            "reservamt": reservamt,
            "market": market,
            "action": action,
            "begindate": begindate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 411817 报价回购批量委托保留额度查询
def func_411817(custid, orgid, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411817', {
            "market": market,
        })
    return rows

# 411818 股转市场非流通股份余额查询
def func_411818(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411818', {
            "count": '50',
        })
    return rows

# 411823 深圳债券三方回购出入库申报
def func_411823(custid, orgid, stkcode,
    bsflag, orderqty, secuid='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411823', {
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ownertype": ownertype,
        })
    return rows

# 411824 深圳债券三方回购初始交易申报
def func_411824(custid, orgid, bsflag,
    ghdays, duerate, confernum, basketnum, baskets, secuid='', orderamt='', targetseat='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411824', {
            "bsflag": bsflag,
            "ghdays": ghdays,
            "duerate": duerate,
            "confernum": confernum,
            "basketnum": basketnum,
            "baskets": baskets,
            "fundid": fundid or custid,
            "secuid": secuid,
            "orderamt": orderamt,
            "targetseat": targetseat,
            "ownertype": ownertype,
        })
    return rows

# 411825 深圳债券三方回购补换券申报
def func_411825(custid, orgid, bsflag,
    sfhgsno, stkcode1, orderqty1, secuid='', targetseat='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411825', {
            "bsflag": bsflag,
            "sfhgsno": sfhgsno,
            "stkcode1": stkcode1,
            "orderqty1": orderqty1,
            "fundid": fundid or custid,
            "secuid": secuid,
            "targetseat": targetseat,
            "ownertype": ownertype,
        })
    return rows

# 411826 深圳债券三方回购提前终止、到期购回、到期续做、解除质押申报
def func_411826(custid, orgid, bsflag,
    sfhgsno, secuid='', targetseat='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411826', {
            "bsflag": bsflag,
            "sfhgsno": sfhgsno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "targetseat": targetseat,
            "ownertype": ownertype,
        })
    return rows

# 411827 深圳债券三方回购撤单申报
def func_411827(custid, orgid, orderdate,
    ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411827', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 411828 深圳债券三方回购委托查询
def func_411828(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411828', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411829 深圳债券三方回购成交查询
def func_411829(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411829', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411830 深圳债券三方回购合约查询
def func_411830(custid, orgid, bqflag,
    queryflag, qryrec, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411830', {
            "bqflag": bqflag,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411831 深圳债券三方回购合约明细查询
def func_411831(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411831', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411832 深圳债券三方回购篮子查询
def func_411832(custid, orgid, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411832', {
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411833 深圳债券三方回购质押库查询
def func_411833(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411833', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411834 深圳债券三方回购对手方成交请求查询
def func_411834(custid, orgid, posstr,
    qryrec, secuid='', targetseat='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411834', {
            "posstr": posstr,
            "qryrec": qryrec,
            "fundid": fundid or custid,
            "secuid": secuid,
            "targetseat": targetseat,
        })
    return rows

# 411835 深圳债券三方回购对手方成交请求质押券查询
def func_411835(custid, orgid, reqsno,
    posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411835', {
            "reqsno": reqsno,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 411836 深圳债券三方回购成交确认申报
def func_411836(custid, orgid, bsflag,
    ghdays, duerate, confernum, reqsno, secuid='', orderamt='', targetseat='', ownertype='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411836', {
            "bsflag": bsflag,
            "ghdays": ghdays,
            "duerate": duerate,
            "confernum": confernum,
            "reqsno": reqsno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "orderamt": orderamt,
            "targetseat": targetseat,
            "ownertype": ownertype,
        })
    return rows

# 411837 报价回购批量委托预约取款查询
def func_411837(custid, orgid, market,
    begindate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411837', {
            "market": market,
            "begindate": begindate,
            "enddate": enddate,
        })
    return rows

# 411838 报价回购批量委托预约取款设置
def func_411838(custid, orgid, action,
    market, regetamt, getamtdate, getstatus, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411838', {
            "action": action,
            "market": market,
            "regetamt": regetamt,
            "getamtdate": getamtdate,
            "getstatus": getstatus,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411839 深圳报价回购历史合约明细查询
def func_411839(custid, orgid, begindate,
    enddate='', prodcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411839', {
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
            "prodcode": prodcode,
        })
    return rows

# 411840 上海报价回购历史合约明细查询
def func_411840(custid, orgid, begindate,
    enddate='', prodcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411840', {
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
            "prodcode": prodcode,
        })
    return rows

# 411841 上海债券三方回购出入库申报
def func_411841(custid, orgid, stkcode,
    companyoperid, bsflag, orderqty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411841', {
            "stkcode": stkcode,
            "companyoperid": companyoperid,
            "bsflag": bsflag,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411842 上海债券三方回购初始交易申报
def func_411842(custid, orgid, bsflag,
    companyoperid, tarcompanyoperid, ghdays, duerate, basketnum, baskets, secuid='', orderamt='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411842', {
            "bsflag": bsflag,
            "companyoperid": companyoperid,
            "tarcompanyoperid": tarcompanyoperid,
            "ghdays": ghdays,
            "duerate": duerate,
            "basketnum": basketnum,
            "baskets": baskets,
            "fundid": fundid or custid,
            "secuid": secuid,
            "orderamt": orderamt,
        })
    return rows

# 411843 上海债券三方回购补换券申报
def func_411843(custid, orgid, bsflag,
    companyoperid, tarcompanyoperid, sfhgsno, stkcode1, orderqty1, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411843', {
            "bsflag": bsflag,
            "companyoperid": companyoperid,
            "tarcompanyoperid": tarcompanyoperid,
            "sfhgsno": sfhgsno,
            "stkcode1": stkcode1,
            "orderqty1": orderqty1,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411844 上海债券三方回购提前终止、到期购回、到期续做、解除质押申报
def func_411844(custid, orgid, bsflag,
    companyoperid, tarcompanyoperid, sfhgsno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411844', {
            "bsflag": bsflag,
            "companyoperid": companyoperid,
            "tarcompanyoperid": tarcompanyoperid,
            "sfhgsno": sfhgsno,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411845 上海债券三方回购撤单申报
def func_411845(custid, orgid, orderdate,
    ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411845', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 411846 上海债券三方回购委托查询
def func_411846(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411846', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411847 上海债券三方回购成交查询
def func_411847(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411847', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411848 上海债券三方回购合约查询
def func_411848(custid, orgid, bqflag,
    queryflag, qryrec, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411848', {
            "bqflag": bqflag,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411849 上海债券三方回购合约质押券查询
def func_411849(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411849', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411850 上海债券三方回购篮子查询
def func_411850(custid, orgid, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411850', {
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411851 上海债券三方回购质押库查询
def func_411851(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411851', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411852 上海债券三方回购非公开报价行情查询
def func_411852(custid, orgid, tarcompanyoperid,
    posstr, qryrec, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411852', {
            "tarcompanyoperid": tarcompanyoperid,
            "posstr": posstr,
            "qryrec": qryrec,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411853 上海债券三方回购非公开报价行情明细查询
def func_411853(custid, orgid, confernum,
    posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411853', {
            "confernum": confernum,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 411854 上海债券三方回购公开报价行情查询
def func_411854(custid, orgid, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411854', {
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 411855 上海债券三方回购未结算合约查询
def func_411855(custid, orgid, qryrec,
    posstr, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411855', {
            "qryrec": qryrec,
            "posstr": posstr,
            "secuid": secuid,
        })
    return rows

# 411856 上海债券三方回购未结算合约明细查询
def func_411856(custid, orgid, tradedate,
    execid, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411856', {
            "tradedate": tradedate,
            "execid": execid,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 411857 上海债券三方回购成交确认申报
def func_411857(custid, orgid, bsflag,
    companyoperid, tarcompanyoperid, confernum, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411857', {
            "bsflag": bsflag,
            "companyoperid": companyoperid,
            "tarcompanyoperid": tarcompanyoperid,
            "confernum": confernum,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411858 债券三方回购可委托数量查询
def func_411858(custid, orgid, market,
    bsflag, stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411858', {
            "market": market,
            "bsflag": bsflag,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411859 债券三方回购可融资金额查询
def func_411859(custid, orgid, market,
    secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411859', {
            "market": market,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 411860 上海报价回购客户特定报价设置
def func_411860(custid, orgid, action,
    prodcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411860', {
            "action": action,
            "fundid": fundid or custid,
            "prodcode": prodcode,
        })
    return rows

# 411888 上海报价回购批量委托保留额度设置
def func_411888(custid, orgid, reservamt,
    market, action, begindate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411888', {
            "reservamt": reservamt,
            "market": market,
            "action": action,
            "begindate": begindate,
            "enddate": enddate,
        })
    return rows

# 411889 上海报价回购批量委托保留额度查询
def func_411889(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411889', {})
    return rows

# 411890 报价回购单客户产品规模上限查询
def func_411890(custid, orgid, market,
    ctrlid, prodcode=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('411890', {
            "market": market,
            "ctrlid": ctrlid,
            "prodcode": prodcode,
        })
    return rows

# 412001 服务器中文名称查询
def func_412001(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412001', {})
    return rows

# 412726 管理人ETF申赎明细查询
def func_412726(custid, orgid, matchsno,
    side, ofmarket, fundcode, busikind, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412726', {
            "matchsno": matchsno,
            "side": side,
            "ofmarket": ofmarket,
            "fundcode": fundcode,
            "busikind": busikind,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 412727 管理人ETF申赎汇总查询
def func_412727(custid, orgid, matchsno,
    side, ofmarket, fundcode, busikind, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412727', {
            "matchsno": matchsno,
            "side": side,
            "ofmarket": ofmarket,
            "fundcode": fundcode,
            "busikind": busikind,
            "fundid": fundid or custid,
        })
    return rows

# 412728 管理人ETF账户基本信息查询
def func_412728(custid, orgid, market, fundcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412728', {
            "market": market,
            "fundcode": fundcode,
        })
    return rows

# 412729 管理人ETF交易属性查询
def func_412729(custid, orgid, market,
    fundcode, busikind):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412729', {
            "market": market,
            "fundcode": fundcode,
            "busikind": busikind,
        })
    return rows

# 412730 管理人ETF预估现金差额属性查询
def func_412730(custid, orgid, market, fundcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412730', {
            "market": market,
            "fundcode": fundcode,
        })
    return rows

# 412731 管理人ETF代收付清算属性查询
def func_412731(custid, orgid, market, fundcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412731', {
            "market": market,
            "fundcode": fundcode,
        })
    return rows

# 412734 外围ETF控制信息查询
def func_412734(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412734', {})
    return rows

# 412735 ETF份额和现金替代查询
def func_412735(custid, orgid, matchsno,
    side, ofmarket, fundcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('412735', {
            "matchsno": matchsno,
            "side": side,
            "ofmarket": ofmarket,
            "fundcode": fundcode,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 420232 查询当前系统状态
def func_420232(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420232', {})
    return rows

# 420507 客户可取资金查询
def func_420507(custid, orgid, moneytype, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420507', {
            "moneytype": moneytype,
            "fundid": fundid or custid,
        })
    return rows

# 420530 股票质押指定合约卖券还款
def func_420530(custid, orgid, gpzysno,
    itemno, price, bsflag, qty):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420530', {
            "gpzysno": gpzysno,
            "itemno": itemno,
            "price": price,
            "bsflag": bsflag,
            "qty": qty,
        })
    return rows

# 420531 股票质押现金还款
def func_420531(custid, orgid, moneytype,
    returnamt, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420531', {
            "moneytype": moneytype,
            "returnamt": returnamt,
            "fundid": fundid or custid,
        })
    return rows

# 420532 指定合约卖券还款最大可委托数量
def func_420532(custid, orgid, gpzysno,
    itemno, bsflag):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420532', {
            "gpzysno": gpzysno,
            "itemno": itemno,
            "bsflag": bsflag,
        })
    return rows

# 420534 债务变动明细查询
def func_420534(custid, orgid, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420534', {
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 420535 融资行权合约延期申请查询
def func_420535(custid, orgid, rzsno,
    reqsno, reqstatus, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420535', {
            "rzsno": rzsno,
            "reqsno": reqsno,
            "reqstatus": reqstatus,
            "fundid": fundid or custid,
        })
    return rows

# 420536 融资行权合约延期申请取消
def func_420536(custid, orgid, rzsno,
    reqsno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420536', {
            "rzsno": rzsno,
            "reqsno": reqsno,
            "fundid": fundid or custid,
        })
    return rows

# 420537 股票质押终止购回
def func_420537(custid, orgid, gpzysno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420537', {
            "gpzysno": gpzysno,
            "fundid": fundid or custid,
        })
    return rows

# 420538 外围融资行权融资金额与费用查询
def func_420538(custid, orgid, market,
    stkcode, orderqty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420538', {
            "market": market,
            "stkcode": stkcode,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 420541 可质押证券持仓查询(含限售股）
def func_420541(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420541', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 420610 卖券还款
def func_420610(custid, orgid, market,
    stkcode, bsflag, price, qty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420610', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 420611 指定合约卖券还款
def func_420611(custid, orgid, rzsno,
    price, qty):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420611', {
            "rzsno": rzsno,
            "price": price,
            "qty": qty,
        })
    return rows

# 420612 指定合约卖券还款最大可委托数量
def func_420612(custid, orgid, rzsno):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420612', {
            "rzsno": rzsno,
        })
    return rows

# 420613 融资行权合约延期申请
def func_420613(custid, orgid, rzsno,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420613', {
            "rzsno": rzsno,
            "fundid": fundid or custid,
            "enddate": enddate,
        })
    return rows

# 420614 外围融资行权合约偿还
def func_420614(custid, orgid, rzsno, returnamt):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420614', {
            "rzsno": rzsno,
            "returnamt": returnamt,
        })
    return rows

# 420615 两网退市投资者受限证券查询
def func_420615(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420615', {
            "market": market,
            "secuid": secuid,
            "count": '50',
        })
    return rows

# 420622 异构订单总部手续费查询
def func_420622(custid, orgid, market,
    stktype, moneytype, trdid, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('420622', {
            "market": market,
            "stktype": stktype,
            "moneytype": moneytype,
            "trdid": trdid,
            "stkcode": stkcode,
        })
    return rows

# 422001 服务器中文名称查询
def func_422001(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('422001', {})
    return rows

# 430001 港股通交易委托明细查询
def func_430001(custid, orgid, market,
    stkcode, ordersno, secuid='', ordergroup='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430001', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ordergroup": ordergroup,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430002 港股通交易历史委托查询
def func_430002(custid, orgid, strdate,
    market, stkcode, ordersno, enddate='', secuid='', ordergroup='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430002', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "ordergroup": ordergroup,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430003 港股通交易成交查询
def func_430003(custid, orgid, market,
    stkcode, ordersno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430003', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430004 港股通资金资产查询
def func_430004(custid, orgid, moneytype,
    fundcode, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430004', {
            "moneytype": moneytype,
            "fundcode": fundcode,
            "fundid": fundid or custid,
        })
    return rows

# 430005 港股通证券组合费交收明细
def func_430005(custid, orgid, moneytype,
    strdate, market, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430005', {
            "moneytype": moneytype,
            "strdate": strdate,
            "market": market,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 430006 客户负债查询
def func_430006(custid, orgid, moneytype,
    debtsid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430006', {
            "moneytype": moneytype,
            "debtsid": debtsid,
            "fundid": fundid or custid,
        })
    return rows

# 430007 港股通最大可交易数量查询
def func_430007(custid, orgid, market,
    stkcode, bsflag, price, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430007', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 430008 港股通最小价差查询
def func_430008(custid, orgid, market,
    stktype, price):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430008', {
            "market": market,
            "stktype": stktype,
            "price": price,
        })
    return rows

# 430009 港股通参考汇率查询
def func_430009(custid, orgid, market, moneytype):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430009', {
            "market": market,
            "moneytype": moneytype,
        })
    return rows

# 430010 港股通委托买卖交易
def func_430010(custid, orgid, market,
    stkcode, bsflag, price, qty, timeinforce, secuid='', ordergroup='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430010', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "timeinforce": timeinforce,
            "fundid": fundid or custid,
            "secuid": secuid,
            "ordergroup": ordergroup,
        })
    return rows

# 430011 港股通撤单委托
def func_430011(custid, orgid, orderdate,
    ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430011', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 430012 委托撤单查询
def func_430012(custid, orgid, orderdate,
    stkcode, ordersno, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430012', {
            "orderdate": orderdate,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430013 港股通交易成交历史查询
def func_430013(custid, orgid, strdate,
    market, stkcode, enddate='', secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430013', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430014 港股通市场交易状态查询
def func_430014(custid, orgid, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430014', {
            "market": market,
        })
    return rows

# 430015 港股通标的证券查询
def func_430015(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430015', {
            "market": market,
            "stkcode": stkcode,
            "count": '50',
        })
    return rows

# 430016 港股通交割单查询
def func_430016(custid, orgid, strdate,
    printflag, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430016', {
            "strdate": strdate,
            "printflag": printflag,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430017 港股通对账单查询
def func_430017(custid, orgid, strdate,
    printflag, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430017', {
            "strdate": strdate,
            "printflag": printflag,
            "fundid": fundid or custid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430018 港股通未交收明细查询
def func_430018(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430018', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430019 港股通交易日历查询
def func_430019(custid, orgid, phydate, market):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430019', {
            "phydate": phydate,
            "market": market,
            "count": '50',
        })
    return rows

# 430020 港股通开户准备
def func_430020(custid, orgid, market, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430020', {
            "market": market,
            "secuid": secuid,
        })
    return rows

# 430021 权益查询
def func_430021(custid, orgid, market,
    stkcode, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430021', {
            "market": market,
            "stkcode": stkcode,
            "secuid": secuid,
        })
    return rows

# 430022 港股通公司行为申报
def func_430022(custid, orgid, market,
    stkcode, bsflag, gsxwcode, qty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430022', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "gsxwcode": gsxwcode,
            "qty": qty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 430023 查询公司行为通知信息
def func_430023(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430023', {})
    return rows

# 430024 港股通投票申报
def func_430024(custid, orgid, market,
    stkcode, noticeno, vid, voteagree, voteagainst, votecancel, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430024', {
            "market": market,
            "stkcode": stkcode,
            "noticeno": noticeno,
            "vid": vid,
            "voteagree": voteagree,
            "voteagainst": voteagainst,
            "votecancel": votecancel,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 430025 投票申报查询
def func_430025(custid, orgid, strdate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430025', {
            "strdate": strdate,
            "enddate": enddate,
        })
    return rows

# 430026 查询投票通知信息
def func_430026(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430026', {})
    return rows

# 430027 公司行为申报查询
def func_430027(custid, orgid, strdate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430027', {
            "strdate": strdate,
            "enddate": enddate,
        })
    return rows

# 430032 H股全流通公司行为申报
def func_430032(custid, orgid, market,
    stkcode, bsflag, gsxwcode, orderqty, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430032', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "gsxwcode": gsxwcode,
            "orderqty": orderqty,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 430033 H股全流通投票申报
def func_430033(custid, orgid, market,
    stkcode, noticeno, vid, voteagree, voteagainst, votecancel, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430033', {
            "market": market,
            "stkcode": stkcode,
            "noticeno": noticeno,
            "vid": vid,
            "voteagree": voteagree,
            "voteagainst": voteagainst,
            "votecancel": votecancel,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 430038 H股全流通公司行为当日撤单申报
def func_430038(custid, orgid, ordersno,
    orderdate, market, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430038', {
            "ordersno": ordersno,
            "orderdate": orderdate,
            "market": market,
            "fundid": fundid or custid,
        })
    return rows

# 430503 银行债券证券信息
def func_430503(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430503', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 430513 银行债券股份明细查询
def func_430513(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430513', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 430622 外围客户手续费查询
def func_430622(custid, orgid, market,
    stktype, trdid, moneytype, bsflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430622', {
            "market": market,
            "stktype": stktype,
            "trdid": trdid,
            "moneytype": moneytype,
            "bsflag": bsflag,
            "fundid": fundid or custid,
        })
    return rows

# 430623 外围客户浮动佣金配置查询
def func_430623(custid, orgid, market,
    stktype, commissiontype, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430623', {
            "market": market,
            "stktype": stktype,
            "commissiontype": commissiontype,
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 430624 外围操作方式指定费率查询
def func_430624(custid, orgid, qryoperway,
    stktype, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430624', {
            "qryoperway": qryoperway,
            "stktype": stktype,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 430625 外围证券代码指定费率查询
def func_430625(custid, orgid, market,
    stkcode, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('430625', {
            "market": market,
            "stkcode": stkcode,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 435001 当日港股通交易成交查询
def func_435001(custid, orgid, market,
    stkcode, ordersno, strdate, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435001', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "strdate": strdate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 435002 历史港股通交易成交查询
def func_435002(custid, orgid, market,
    stkcode, ordersno, strdate, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435002', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "strdate": strdate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 435003 当日成交明细查询
def func_435003(custid, orgid, market,
    stkcode, ordersno, strdate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435003', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "strdate": strdate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 435004 历史成交明细查询
def func_435004(custid, orgid, market,
    stkcode, ordersno, strdate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435004', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "strdate": strdate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 435005
def func_435005(custid, orgid, endflag, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435005', {
            "endflag": endflag,
            "posstr": posstr,
        })
    return rows

# 435006
def func_435006(custid, orgid, endflag, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435006', {
            "endflag": endflag,
            "posstr": posstr,
        })
    return rows

# 435007 当日债务变动明细查询
def func_435007(custid, orgid, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435007', {
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435008 历史债务变动明细查询
def func_435008(custid, orgid, begindate,
    qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435008', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 435009 当日约定购回客户额度查询
def func_435009(custid, orgid, endflag,
    posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435009', {
            "endflag": endflag,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 435010 历史约定购回客户额度查询
def func_435010(custid, orgid, endflag,
    posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435010', {
            "endflag": endflag,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 435019 当日深圳债券协议回购委托流水查询
def func_435019(custid, orgid, market,
    begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435019', {
            "market": market,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435020 历史深圳债券协议回购委托流水查询
def func_435020(custid, orgid, market,
    begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435020', {
            "market": market,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435021 当日深圳债券协议回购合约查询
def func_435021(custid, orgid, market,
    zqzysno, queryflag, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435021', {
            "market": market,
            "zqzysno": zqzysno,
            "queryflag": queryflag,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "count": '50',
        })
    return rows

# 435022 历史深圳债券协议回购合约查询
def func_435022(custid, orgid, market,
    zqzysno, queryflag, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435022', {
            "market": market,
            "zqzysno": zqzysno,
            "queryflag": queryflag,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "count": '50',
        })
    return rows

# 435023 当日上海债券协议回购委托流水查询
def func_435023(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435023', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435024 历史上海债券协议回购委托流水查询
def func_435024(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435024', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435025 当日债券协议回购成交查询
def func_435025(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435025', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435026 历史债券协议回购成交查询
def func_435026(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435026', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435027 当日债券协议回购合约查询
def func_435027(custid, orgid, market,
    stkcode, matchcode, queryflag, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435027', {
            "market": market,
            "stkcode": stkcode,
            "matchcode": matchcode,
            "queryflag": queryflag,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435028 历史债券协议回购合约查询
def func_435028(custid, orgid, market,
    stkcode, matchcode, queryflag, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435028', {
            "market": market,
            "stkcode": stkcode,
            "matchcode": matchcode,
            "queryflag": queryflag,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435029 当日深圳债券三方回购委托查询
def func_435029(custid, orgid, begindate,
    qryrec, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435029', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 435030 历史深圳债券三方回购委托查询
def func_435030(custid, orgid, begindate,
    qryrec, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435030', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 435031 当日深圳债券三方回购成交查询
def func_435031(custid, orgid, begindate,
    qryrec, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435031', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 435032 历史深圳债券三方回购成交查询
def func_435032(custid, orgid, begindate,
    qryrec, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435032', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 435033 当日深圳债券三方回购合约查询
def func_435033(custid, orgid, bqflag,
    queryflag, qryrec, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435033', {
            "bqflag": bqflag,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 435034 历史深圳债券三方回购合约查询
def func_435034(custid, orgid, bqflag,
    queryflag, qryrec, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435034', {
            "bqflag": bqflag,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 435035 当日上海债券三方回购委托查询
def func_435035(custid, orgid, begindate,
    qryrec, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435035', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 435036 历史上海债券三方回购委托查询
def func_435036(custid, orgid, qryrec,
    posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435036', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 435038 历史上海债券三方回购成交查询
def func_435038(custid, orgid, begindate,
    qryrec, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435038', {
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
        })
    return rows

# 435039 当日上海债券三方回购合约查询
def func_435039(custid, orgid, bqflag,
    queryflag, qryrec, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435039', {
            "bqflag": bqflag,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 435040 历史上海债券三方回购合约查询
def func_435040(custid, orgid, bqflag,
    queryflag, qryrec, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435040', {
            "bqflag": bqflag,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 435041 当日深圳协议询价、债券现券询价、债券现券点击交易委托明细查询
def func_435041(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435041', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435042 历史深圳协议询价、债券现券询价、债券现券点击交易委托明细查询
def func_435042(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435042', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435043 当日深圳协议询价、债券现券询价、债券现券点击交易报价回复明细查询
def func_435043(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435043', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435044 历史深圳协议询价、债券现券询价、债券现券点击交易报价回复明细查询
def func_435044(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435044', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435045 当日深圳协议询价、债券现券询价、债券现券点击交易成交查询
def func_435045(custid, orgid, market,
    stkcode, begindate, bsflag, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435045', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "bsflag": bsflag,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435046 历史深圳协议询价、债券现券询价、债券现券点击交易成交查询
def func_435046(custid, orgid, market,
    stkcode, begindate, bsflag, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435046', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "bsflag": bsflag,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435047 当日深圳现券协商成交成交查询
def func_435047(custid, orgid, market,
    stkcode, ordersno, posstr, begindate, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435047', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "posstr": posstr,
            "begindate": begindate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435048 历史深圳现券协商成交成交查询
def func_435048(custid, orgid, market,
    stkcode, ordersno, posstr, begindate, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435048', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "posstr": posstr,
            "begindate": begindate,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435049 当日深圳现券协商成交委托查询
def func_435049(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435049', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435050 历史深圳现券协商成交委托查询
def func_435050(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435050', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435051 当日深圳现券竞买预约委托查询
def func_435051(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435051', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435052 历史深圳现券竞买预约委托查询
def func_435052(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435052', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435053 当日深圳现券竞买预约成交查询
def func_435053(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435053', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435054 历史深圳现券竞买预约成交查询
def func_435054(custid, orgid, market,
    stkcode, ordersno, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435054', {
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435055 当日深圳债券借贷委托流水查询
def func_435055(custid, orgid, market,
    ordersno, stkcode, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435055', {
            "market": market,
            "ordersno": ordersno,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435056 历史深圳债券借贷委托流水查询
def func_435056(custid, orgid, market,
    ordersno, stkcode, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435056', {
            "market": market,
            "ordersno": ordersno,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435057 当日深圳债券借贷成交查询
def func_435057(custid, orgid, market,
    ordersno, stkcode, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435057', {
            "market": market,
            "ordersno": ordersno,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435058 历史深圳债券借贷成交查询
def func_435058(custid, orgid, market,
    ordersno, stkcode, begindate, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435058', {
            "market": market,
            "ordersno": ordersno,
            "stkcode": stkcode,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435059 当日深圳债券借贷合约查询
def func_435059(custid, orgid, market,
    targetstkcode, jdsno, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435059', {
            "market": market,
            "targetstkcode": targetstkcode,
            "jdsno": jdsno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 435060 历史深圳债券借贷合约查询
def func_435060(custid, orgid, market,
    targetstkcode, jdsno, posstr, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435060', {
            "market": market,
            "targetstkcode": targetstkcode,
            "jdsno": jdsno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 435061 当日深圳债券借贷委托流水明细查询
def func_435061(custid, orgid, market,
    orderdate, ordersno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435061', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435062 历史深圳债券借贷委托流水明细查询
def func_435062(custid, orgid, market,
    orderdate, ordersno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435062', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435063 当日深圳债券借贷成交明细查询
def func_435063(custid, orgid, market,
    sysdate, matchsno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435063', {
            "market": market,
            "sysdate": sysdate,
            "matchsno": matchsno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435064 历史深圳债券借贷成交明细查询
def func_435064(custid, orgid, market,
    sysdate, matchsno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435064', {
            "market": market,
            "sysdate": sysdate,
            "matchsno": matchsno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435065 当日深圳债券借贷合约明细查询
def func_435065(custid, orgid, market,
    jdsno, stkcode, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435065', {
            "market": market,
            "jdsno": jdsno,
            "stkcode": stkcode,
            "qryrec": qryrec,
            "posstr": posstr,
            "qryflag": '1',
        })
    return rows

# 435066 历史深圳债券借贷合约明细查询
def func_435066(custid, orgid, market,
    jdsno, stkcode, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435066', {
            "market": market,
            "jdsno": jdsno,
            "stkcode": stkcode,
            "qryrec": qryrec,
            "posstr": posstr,
            "qryflag": '1',
        })
    return rows

# 435067 当日场内基金申赎失败查询
def func_435067(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435067', {})
    return rows

# 435068 历史场内基金申赎失败查询
def func_435068(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435068', {})
    return rows

# 435069 当日港股通证券组合费交收明细
def func_435069(custid, orgid, moneytype,
    strdate, market, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435069', {
            "moneytype": moneytype,
            "strdate": strdate,
            "market": market,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435070 历史港股通证券组合费交收明细
def func_435070(custid, orgid, moneytype,
    strdate, market, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435070', {
            "moneytype": moneytype,
            "strdate": strdate,
            "market": market,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435071 当日上海确定报价委托查询
def func_435071(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435071', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435072 历史上海确定报价委托查询
def func_435072(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435072', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435073 当日上海确定报价成交查询
def func_435073(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435073', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435074 历史上海确定报价成交查询
def func_435074(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435074', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435075 当日上海固收平台现券委托明细查询
def func_435075(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435075', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435076 历史上海固收平台现券委托明细查询
def func_435076(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435076', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435079 当日ETF网下认购申请查询
def func_435079(custid, orgid, sysdate,
    sno, market, ofcode, bsflag, cancelflag, status, tableflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435079', {
            "sysdate": sysdate,
            "sno": sno,
            "market": market,
            "ofcode": ofcode,
            "bsflag": bsflag,
            "cancelflag": cancelflag,
            "status": status,
            "tableflag": tableflag,
            "fundid": fundid or custid,
        })
    return rows

# 435080 历史ETF网下认购申请查询
def func_435080(custid, orgid, sysdate,
    sno, market, ofcode, bsflag, cancelflag, status, tableflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435080', {
            "sysdate": sysdate,
            "sno": sno,
            "market": market,
            "ofcode": ofcode,
            "bsflag": bsflag,
            "cancelflag": cancelflag,
            "status": status,
            "tableflag": tableflag,
            "fundid": fundid or custid,
        })
    return rows

# 435081 当日上海报价回购组合产品合约查询
def func_435081(custid, orgid, market,
    reqsno, contracttype, status, begindate, queryflag, qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435081', {
            "market": market,
            "reqsno": reqsno,
            "contracttype": contracttype,
            "status": status,
            "begindate": begindate,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 435082 历史上海报价回购组合产品合约查询
def func_435082(custid, orgid, market,
    reqsno, contracttype, status, begindate, queryflag, qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435082', {
            "market": market,
            "reqsno": reqsno,
            "contracttype": contracttype,
            "status": status,
            "begindate": begindate,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 435083 当日深圳债券协议回购成交查询
def func_435083(custid, orgid, market,
    begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435083', {
            "market": market,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435084 历史深圳债券协议回购成交查询
def func_435084(custid, orgid, market,
    begindate, ordersno, posstr, secuid='', enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435084', {
            "market": market,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "fundid": fundid or custid,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435085 当日深圳债券协议回购成交质押券查询
def func_435085(custid, orgid, market,
    sysdate, matchsno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435085', {
            "market": market,
            "sysdate": sysdate,
            "matchsno": matchsno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435086 历史深圳债券协议回购成交质押券查询
def func_435086(custid, orgid, market,
    sysdate, matchsno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435086', {
            "market": market,
            "sysdate": sysdate,
            "matchsno": matchsno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435087 当日深圳债券协议回购合约质押券查询
def func_435087(custid, orgid, market,
    zqzysno, queryflag, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435087', {
            "market": market,
            "zqzysno": zqzysno,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435088 历史深圳债券协议回购合约质押券查询
def func_435088(custid, orgid, market,
    zqzysno, queryflag, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435088', {
            "market": market,
            "zqzysno": zqzysno,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435089 当日上海债券协议回购委托质押明细查询
def func_435089(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435089', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435090 历史上海债券协议回购委托质押明细查询
def func_435090(custid, orgid, market,
    stkcode, begindate, ordersno, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435090', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "ordersno": ordersno,
            "posstr": posstr,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435091 当日公司行为申报查询
def func_435091(custid, orgid, strdate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435091', {
            "strdate": strdate,
            "enddate": enddate,
        })
    return rows

# 435092 历史公司行为申报查询
def func_435092(custid, orgid, strdate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435092', {
            "strdate": strdate,
            "enddate": enddate,
        })
    return rows

# 435093 当日投票申报查询
def func_435093(custid, orgid, strdate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435093', {
            "strdate": strdate,
            "enddate": enddate,
        })
    return rows

# 435094 历史投票申报查询
def func_435094(custid, orgid, strdate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435094', {
            "strdate": strdate,
            "enddate": enddate,
        })
    return rows

# 435095 当日业务申请情况查询
def func_435095(custid, orgid, begindate,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435095', {
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
        })
    return rows

# 435096 历史业务申请情况查询
def func_435096(custid, orgid, begindate,
    enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435096', {
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
        })
    return rows

# 435097 融资行权当日合约延期申请查询
def func_435097(custid, orgid, rzsno,
    reqsno, reqstatus, begindate, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435097', {
            "rzsno": rzsno,
            "reqsno": reqsno,
            "reqstatus": reqstatus,
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
        })
    return rows

# 435098 融资行权历史合约延期申请查询
def func_435098(custid, orgid, rzsno,
    reqsno, reqstatus, begindate, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435098', {
            "rzsno": rzsno,
            "reqsno": reqsno,
            "reqstatus": reqstatus,
            "begindate": begindate,
            "fundid": fundid or custid,
            "enddate": enddate,
        })
    return rows

# 435099 当日上海报价回购组合产品合约明细查询
def func_435099(custid, orgid, market,
    reqsno, contracttype, status, begindate, queryflag, qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435099', {
            "market": market,
            "reqsno": reqsno,
            "contracttype": contracttype,
            "status": status,
            "begindate": begindate,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 435100 历史上海报价回购组合产品合约明细查询
def func_435100(custid, orgid, market,
    reqsno, contracttype, status, begindate, queryflag, qryrec, posstr, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435100', {
            "market": market,
            "reqsno": reqsno,
            "contracttype": contracttype,
            "status": status,
            "begindate": begindate,
            "queryflag": queryflag,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
        })
    return rows

# 435101 当日上海报价回购组合产品委托明细查询
def func_435101(custid, orgid, market,
    reqsno, begindate, qryrec, posstr, enddate='', comprodcode='', prodcode=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435101', {
            "market": market,
            "reqsno": reqsno,
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
            "comprodcode": comprodcode,
            "prodcode": prodcode,
        })
    return rows

# 435102 历史上海报价回购组合产品委托明细查询
def func_435102(custid, orgid, market,
    reqsno, begindate, qryrec, posstr, enddate='', comprodcode='', prodcode=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435102', {
            "market": market,
            "reqsno": reqsno,
            "begindate": begindate,
            "qryrec": qryrec,
            "posstr": posstr,
            "enddate": enddate,
            "comprodcode": comprodcode,
            "prodcode": prodcode,
        })
    return rows

# 435103 当日报价回购批量委托预约取款查询
def func_435103(custid, orgid, market,
    begindate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435103', {
            "market": market,
            "begindate": begindate,
            "enddate": enddate,
        })
    return rows

# 435104 历史报价回购批量委托预约取款查询
def func_435104(custid, orgid, market,
    begindate, enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435104', {
            "market": market,
            "begindate": begindate,
            "enddate": enddate,
        })
    return rows

# 435105 当日深圳债券协议回购委托质押券查询
def func_435105(custid, orgid, market,
    orderdate, ordersno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435105', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435106 历史深圳债券协议回购委托质押券查询
def func_435106(custid, orgid, market,
    orderdate, ordersno, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435106', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 435107 当日股息红利扣税查询
def func_435107(custid, orgid, market,
    stkcode, begindate, qryhis, posstr, secuid='', enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435107', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "qryhis": qryhis,
            "posstr": posstr,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435108 历史股息红利扣税查询
def func_435108(custid, orgid, market,
    stkcode, begindate, qryhis, posstr, secuid='', enddate=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435108', {
            "market": market,
            "stkcode": stkcode,
            "begindate": begindate,
            "qryhis": qryhis,
            "posstr": posstr,
            "secuid": secuid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 435109 当日跨境理财通划拨流水查询
def func_435109(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435109', {})
    return rows

# 435111 查询客户发当前起定制报价
def func_435111(custid, orgid, queryflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435111', {
            "queryflag": queryflag,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 435112 查询客户发起历史定制报价
def func_435112(custid, orgid, queryflag, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('435112', {
            "queryflag": queryflag,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 452526 财富星利率查询
def func_452526(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('452526', {})
    return rows

# 460001 固收平台交易委托明细查询
def func_460001(custid, orgid, market, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460001', {
            "market": market,
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 460002 固收平台交易历史委托明细查询
def func_460002(custid, orgid, strdate,
    market, stkcode, ordersno, enddate='', secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460002', {
            "strdate": strdate,
            "market": market,
            "stkcode": stkcode,
            "ordersno": ordersno,
            "fundid": fundid or custid,
            "enddate": enddate,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 460003 固收平台交易成交查询
def func_460003(custid, orgid, market, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460003', {
            "market": market,
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 460009 固收平台最大可交易数量查询
def func_460009(custid, orgid, market,
    stkcode, bsflag, price, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460009', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460010 固收平台委托买卖交易
def func_460010(custid, orgid, market,
    stkcode, bsflag, price, qty, confernum, targettrader, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460010', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "confernum": confernum,
            "targettrader": targettrader,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460011 固收平台撤单委托
def func_460011(custid, orgid, orderdate,
    ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460011', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 460012 委托撤单查询
def func_460012(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460012', {
            "fundid": fundid or custid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# 460013 上海确定报价报价申报
def func_460013(custid, orgid, market,
    stkcode, bsflag, trdanonymous, orderrestric, traderid, fullamounttrade, tarcompany, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460013', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "trdanonymous": trdanonymous,
            "orderrestric": orderrestric,
            "traderid": traderid,
            "fullamounttrade": fullamounttrade,
            "tarcompany": tarcompany,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460014 上海确定报价成交申报
def func_460014(custid, orgid, market,
    stkcode, bsflag, orderprice, orderqty, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460014', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "orderqty": orderqty,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460015 上海确定报价撤单申报
def func_460015(custid, orgid, market,
    orderdate, ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460015', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 460016 上海确定报价委托查询
def func_460016(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460016', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 460017 上海确定报价成交查询
def func_460017(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460017', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 460018 上海确定报价行情查询
def func_460018(custid, orgid, market, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460018', {
            "market": market,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 460019 上海现券非交易申报
def func_460019(custid, orgid, market,
    stkcode, bsflag, orderqty, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460019', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderqty": orderqty,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460020 上海现券非交易撤单申报
def func_460020(custid, orgid, market,
    orderdate, ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460020', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 460021 上海现券意向申报
def func_460021(custid, orgid, market,
    stkcode, bsflag, orderprice, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460021', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460022 上海现券意向撤单申报、上海现券询价交易撤单申报
def func_460022(custid, orgid, market,
    orderdate, ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460022', {
            "market": market,
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 460023 上海现券意向公开报价行情查询
def func_460023(custid, orgid, quotetype,
    market, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460023', {
            "quotetype": quotetype,
            "market": market,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 460024 上海现券询价申报
def func_460024(custid, orgid, market,
    stkcode, bsflag, orderqty, targetcompany, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460024', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderqty": orderqty,
            "targetcompany": targetcompany,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460025 上海现券询价报价申报
def func_460025(custid, orgid, market,
    stkcode, bsflag, orderprice, jysconferid, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460025', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderprice": orderprice,
            "jysconferid": jysconferid,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460026 上海现券询价成交申报
def func_460026(custid, orgid, market,
    stkcode, bsflag, jysconferid, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460026', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "jysconferid": jysconferid,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460027 上海现券询价交易非公开报价行情查询
def func_460027(custid, orgid, quotetype,
    market, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460027', {
            "quotetype": quotetype,
            "market": market,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 460028 上海固收平台现券委托明细查询
def func_460028(custid, orgid, market,
    begindate, posstr, enddate='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460028', {
            "market": market,
            "begindate": begindate,
            "posstr": posstr,
            "fundid": fundid or custid,
            "enddate": enddate,
            "count": '50',
        })
    return rows

# 460030 上海待定报价回复申报
def func_460030(custid, orgid, market,
    stkcode, bsflag, orderqty, quoterefid, traderid, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460030', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "orderqty": orderqty,
            "quoterefid": quoterefid,
            "traderid": traderid,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 460032 上海待定报价撤单申报
def func_460032(custid, orgid, orderdate,
    ordersno, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460032', {
            "orderdate": orderdate,
            "ordersno": ordersno,
            "fundid": fundid or custid,
        })
    return rows

# 460036 上海待定报价行情查询
def func_460036(custid, orgid, market,
    stkcode, bsflag, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460036', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 460037 上海合并申报行情查询
def func_460037(custid, orgid, market,
    stkcode, side, posstr, qryrec):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460037', {
            "market": market,
            "stkcode": stkcode,
            "side": side,
            "posstr": posstr,
            "qryrec": qryrec,
        })
    return rows

# 460040 上海固收对手方申报要素查询
def func_460040(custid, orgid, confernum, targettrader):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460040', {
            "confernum": confernum,
            "targettrader": targettrader,
        })
    return rows

# 460041 上海固收对手方申报要素申报
def func_460041(custid, orgid, confernum,
    targettrader, traderid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460041', {
            "confernum": confernum,
            "targettrader": targettrader,
            "traderid": traderid,
        })
    return rows

# 460042 上海固收收益率查询
def func_460042(custid, orgid, price, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460042', {
            "price": price,
            "stkcode": stkcode,
        })
    return rows

# 460043 上海固收收益率申报
def func_460043(custid, orgid, price,
    stkcode, traderid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460043', {
            "price": price,
            "stkcode": stkcode,
            "traderid": traderid,
        })
    return rows

# 460044 上海逐笔公开行情查询
def func_460044(custid, orgid, market,
    mdstreamid, stkcode, side):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460044', {
            "market": market,
            "mdstreamid": mdstreamid,
            "stkcode": stkcode,
            "side": side,
        })
    return rows

# 460045 上海确定报价行情查询
def func_460045(custid, orgid, market, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460045', {
            "market": market,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 460046 上海现券意向公开报价行情查询
def func_460046(custid, orgid, market,
    stkcode, side, status, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460046', {
            "market": market,
            "stkcode": stkcode,
            "side": side,
            "status": status,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 460047 上海新固收现券询价行情查询
def func_460047(custid, orgid, market,
    stkcode, side, posstr, cpmerberid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460047', {
            "market": market,
            "stkcode": stkcode,
            "side": side,
            "posstr": posstr,
            "cpmerberid": cpmerberid,
            "count": '50',
        })
    return rows

# 460048 新固收平台现券询价报价转发报价行情查询
def func_460048(custid, orgid, market,
    stkcode, orderid, posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460048', {
            "market": market,
            "stkcode": stkcode,
            "orderid": orderid,
            "posstr": posstr,
            "fundid": fundid or custid,
            "count": '50',
        })
    return rows

# 460049 新固收平台待定报价询价行情查询
def func_460049(custid, orgid, market,
    stkcode, side, memberid, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460049', {
            "market": market,
            "stkcode": stkcode,
            "side": side,
            "memberid": memberid,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 460050 新固收平台合并申报行情查询
def func_460050(custid, orgid, market,
    stkcode, side, tradercode, status, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460050', {
            "market": market,
            "stkcode": stkcode,
            "side": side,
            "tradercode": tradercode,
            "status": status,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 460051 上海确定报价行情查询
def func_460051(custid, orgid, market, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('460051', {
            "market": market,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 461036 深圳LOF基金分拆合并信息查询
def func_461036(custid, orgid, market, stkcode):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('461036', {
            "market": market,
            "stkcode": stkcode,
        })
    return rows

# 461037 上海LOF基金分拆合并信息查询
def func_461037(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('461037', {})
    return rows

# 461038 场内基金申赎失败查询
def func_461038(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('461038', {})
    return rows

# 470590 交易商查询
def func_470590(custid, orgid, memberid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('470590', {
            "memberid": memberid,
            "count": '50',
        })
    return rows

# 470591 深圳全市场交易主体查询
def func_470591(custid, orgid, investorid, memberid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('470591', {
            "investorid": investorid,
            "memberid": memberid,
            "count": '50',
        })
    return rows

# 470592 交易员查询
def func_470592(custid, orgid, tradercode, memberid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('470592', {
            "tradercode": tradercode,
            "memberid": memberid,
            "count": '50',
        })
    return rows

# 470593 深圳本方交易员与交易主体关系查询
def func_470593(custid, orgid, tradercode,
    investorid, investortype):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('470593', {
            "tradercode": tradercode,
            "investorid": investorid,
            "investortype": investortype,
            "count": '50',
        })
    return rows

# 470595 当日夜市资金内转查询
def func_470595(custid, orgid, moneytype):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('470595', {
            "moneytype": moneytype,
            "count": '50',
        })
    return rows

# 471107 现金资产转银行，支持当钱不够时，自动从VIP系统转钱，然后再执行从证券转银行
def func_471107(custid, orgid, moneytype,
    fundpwd, bankpwd, banktrantype, tranamt, pwdflag, bankcode='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('471107', {
            "moneytype": moneytype,
            "fundpwd": fundpwd,
            "bankpwd": bankpwd,
            "banktrantype": banktrantype,
            "tranamt": tranamt,
            "pwdflag": pwdflag,
            "fundid": fundid or custid,
            "bankcode": bankcode,
        })
    return rows

# 471204 深圳场内基金分红方式查询
def func_471204(custid, orgid, stkcode, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('471204', {
            "stkcode": stkcode,
            "secuid": secuid,
        })
    return rows

# 471205 受限股东减持额度查询
def func_471205(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('471205', {
            "fundid": fundid or custid,
        })
    return rows

# 471207 限制性股票所得税明细查询
def func_471207(custid, orgid, qryrec,
    posstr, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('471207', {
            "qryrec": qryrec,
            "posstr": posstr,
            "fundid": fundid or custid,
        })
    return rows

# 471209 股票期权所得税明细查询
def func_471209(custid, orgid, qryrec, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('471209', {
            "qryrec": qryrec,
            "posstr": posstr,
        })
    return rows

# 471211 实时代收代付明细查询
def func_471211(custid, orgid, ofcode,
    ywlb, status, market, direction, posstr):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('471211', {
            "ofcode": ofcode,
            "ywlb": ywlb,
            "status": status,
            "market": market,
            "direction": direction,
            "posstr": posstr,
            "count": '50',
        })
    return rows

# 480011 客户从外围预冻结中签资金
def func_480011(custid, orgid, matchdate, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('480011', {
            "matchdate": matchdate,
            "fundid": fundid or custid,
        })
    return rows

# 490133 新三板交易风险提示股票查询
def func_490133(custid, orgid, posstr, qrynum):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('490133', {
            "posstr": posstr,
            "qrynum": qrynum,
        })
    return rows

# 490134 新三板交易风险提示客户查询
def func_490134(custid, orgid, market,
    stkcode, secuid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('490134', {
            "market": market,
            "stkcode": stkcode,
            "secuid": secuid,
        })
    return rows

# 490135 新三板交易风险提示留痕
def func_490135(custid, orgid, market,
    stkcode, bsflag, price, qty, risktype, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('490135', {
            "market": market,
            "stkcode": stkcode,
            "bsflag": bsflag,
            "price": price,
            "qty": qty,
            "risktype": risktype,
            "fundid": fundid or custid,
            "secuid": secuid,
        })
    return rows

# 499502 资金查询，查询客户的资金情况。裁剪业务，不支持LOF,现金宝业务。不支持资产总值，市值，现金宝资产查询。
def func_499502(custid, orgid, fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('499502', {
            "fundid": fundid or custid,
        })
    return rows

# 499503 股份明细查询， 裁剪业务，不支持LOF，现金宝查询
def func_499503(custid, orgid, market,
    stkcode, secuid='', fundid=''):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('499503', {
            "market": market,
            "stkcode": stkcode,
            "fundid": fundid or custid,
            "secuid": secuid,
            "qryflag": '1',
            "count": '50',
        })
    return rows

# R1010004 证券出借委托外围接口
def func_R1010004(custid, orgid, data_ori,
    market, secu_acc, secu_code, lend_qty, credit_days, req_src, report_type, op_secu_acc, channel, stock_chk_flag, stock_frozen_flag, account):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010004', {
            "data_ori": data_ori,
            "market": market,
            "secu_acc": secu_acc,
            "secu_code": secu_code,
            "lend_qty": lend_qty,
            "credit_days": credit_days,
            "req_src": req_src,
            "report_type": report_type,
            "op_secu_acc": op_secu_acc,
            "channel": channel,
            "stock_chk_flag": stock_chk_flag,
            "stock_frozen_flag": stock_frozen_flag,
            "account": account,
        })
    return rows

# R1010005 证券出借委托撤单外围接口
def func_R1010005(custid, orgid, data_ori,
    stock_unfrozen_flag, account):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010005', {
            "data_ori": data_ori,
            "stock_unfrozen_flag": stock_unfrozen_flag,
            "account": account,
        })
    return rows

# R1010006 委托查询外围接口
def func_R1010006(custid, orgid, org_code,
    cust_code, market, secu_acc):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010006', {
            "org_code": org_code,
            "cust_code": cust_code,
            "market": market,
            "secu_acc": secu_acc,
            "count": '50',
        })
    return rows

# R1010007 提前索还外围接口
def func_R1010007(custid, orgid, market,
    secu_acc, opening_date, contract_no, afr_qty, afr_reason):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010007', {
            "market": market,
            "secu_acc": secu_acc,
            "opening_date": opening_date,
            "contract_no": contract_no,
            "afr_qty": afr_qty,
            "afr_reason": afr_reason,
        })
    return rows

# R1010008 同意展期外围接口
def func_R1010008(custid, orgid, market,
    secu_acc, opening_date, contract_no, op_contract_no, op_flag, ex_qty):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010008', {
            "market": market,
            "secu_acc": secu_acc,
            "opening_date": opening_date,
            "contract_no": contract_no,
            "op_contract_no": op_contract_no,
            "op_flag": op_flag,
            "ex_qty": ex_qty,
        })
    return rows

# R1010009 证券出借可撤记录查询外围接口
def func_R1010009(custid, orgid, org_code,
    cust_code, market, secu_acc):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010009', {
            "org_code": org_code,
            "cust_code": cust_code,
            "market": market,
            "secu_acc": secu_acc,
            "count": '50',
        })
    return rows

# R1010010 转融券未了结合约查询外围接口
def func_R1010010(custid, orgid, org_code,
    cust_code, market, secu_acc, bgn_date, end_date):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010010', {
            "org_code": org_code,
            "cust_code": cust_code,
            "market": market,
            "secu_acc": secu_acc,
            "bgn_date": bgn_date,
            "end_date": end_date,
            "count": '50',
        })
    return rows

# R1010011 可出借标的券查询外围接口
def func_R1010011(custid, orgid):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010011', {})
    return rows

# R1010012 出借人信息查询外围接口
def func_R1010012(custid, orgid, org_code,
    cust_code, market, secu_acc):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010012', {
            "org_code": org_code,
            "cust_code": cust_code,
            "market": market,
            "secu_acc": secu_acc,
        })
    return rows

# R1010026 历史出借委托查询
def func_R1010026(custid, orgid, bgn_date, end_date):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010026', {
            "bgn_date": bgn_date,
            "end_date": end_date,
        })
    return rows

# R1010027 证券出借已了结合约查询
def func_R1010027(custid, orgid, bgn_date, end_date):
    cfg = ENVIRONMENTS['JZ']
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=""
    )
    with KcxpClient(cfg) as client:
        rows = client.call('R1010027', {
            "bgn_date": bgn_date,
            "end_date": end_date,
        })
    return rows

def call(funcid, custid=None, orgid=None, trdpwd="", env="JZ", **params):
    """任意功能号一行调用，不用记函数名、不用 import。

    例：
        import funcs_api
        rows = funcs_api.call("410503", custid="1653032985", orgid="1653",
                              market="0", stkcode="000001")
        # custid 与 fundid 互认：只传 fundid 也行
        rows = funcs_api.call("410503", fundid="1653032985",
                              market="0", stkcode="000001")
    业务字段直接作为关键字参数传入，缺失字段由 fill_fields 自动补空串。
    """
    spec = _registry.get(funcid)
    fields = set(spec.all_fields)

    # custid / fundid 互认：两个都是客户资金账号的常见写法
    fundid = params.pop("fundid", None)
    if custid is None and fundid is not None:
        custid = fundid
    if custid is None:
        raise TypeError(
            "缺少客户账号：请传 custid=... 或 fundid=...（两者等价）"
        )
    if orgid is None:
        orgid = params.pop("custorgid", None) or params.pop("orgid", None)
    if orgid is None:
        raise TypeError(
            "缺少营业部 orgid（开户营业部，如 1653）。"
            "也可以传 custorgid=... 等价"
        )
    # fundid 没单独传时默认等于 custid
    if "fundid" in fields and fundid is None:
        fundid = custid
    if fundid is not None and "fundid" in fields:
        params.setdefault("fundid", fundid)

    # 查询类控制字段给默认值： qryflag 送空串柜台会报「取值非法」(-410503020)
    for name, value in _TEMPLATE_HARDCODE.items():
        if name in fields and name not in params:
            params[name] = value

    cfg = ENVIRONMENTS[env]
    cfg.common_params = make_common_params(
        custid=custid, orgid=orgid, trdpwd=trdpwd
    )
    with KcxpClient(cfg) as client:
        return client.call(funcid, params)


def __getattr__(name):
    """funcs_api.func_410503 / funcs_api.func_R1010004 按需生成。

    模块里已预生成全部功能号函数，正常不会走到这里；
    留作兜底：即使注册表更新了新功能号，属性访问也能直接用。
    """
    if name.startswith("func_"):
        funcid = name[len("func_"):]
        try:
            _registry.get(funcid)
        except Exception:
            raise AttributeError(f"funcs_api 没有 {name!r}，请检查功能号是否正确")
        code = compile(gen_func_template(funcid), "<%s>" % funcid, "exec")
        _ns = {}
        exec(code, globals(), _ns)
        fn = _ns[name]
        globals()[name] = fn
        return fn
    raise AttributeError(f"funcs_api 没有 {name!r}，请检查功能号是否正确")


# ---- 模板生成逻辑（自包含，不依赖 demo_usage.py，便于最小部署）----

_TEMPLATE_COMMON = {"custid", "custorgid", "orgid", "trdpwd"}
_TEMPLATE_BIND = {"fundid": "custid"}
_TEMPLATE_HARDCODE = {"qryflag": "1", "count": "50"}
_TEMPLATE_OMIT = {"poststr"}
_TEMPLATE_DEFAULTS = {"secuid": ""}


def gen_func_template(funcid: str, env: str = "JZ") -> str:
    spec = _registry.get(funcid)
    nullable = set(spec.nullable_required)
    positional, kwargs = [], []
    for name in spec.required:
        if name in _TEMPLATE_COMMON or name in _TEMPLATE_BIND or name in _TEMPLATE_HARDCODE                 or name in _TEMPLATE_OMIT:
            continue
        if name in _TEMPLATE_DEFAULTS or name in nullable:
            kwargs.append(name)
        else:
            positional.append(name)
    # fundid 规则：同时填 fundid/custid 说明两者不同；只填一个则相同可互用
    if "fundid" in spec.all_fields:
        kwargs.append("fundid")
    args = ["custid", "orgid"] + positional         + [f"{name}={_TEMPLATE_DEFAULTS.get(name, '')!r}" for name in kwargs]
    sig = (", ".join(args[:3]) + ",\n    " + ", ".join(args[3:])) if len(args) > 4         else ", ".join(args)
    body_items = [f'"{n}": {n}' for n in positional]
    body_items += [f'"{n}": {n} or custid' for n in _TEMPLATE_BIND
                   if n in spec.all_fields and n in kwargs]
    body_items += [f'"{n}": {n}' for n in kwargs if n not in _TEMPLATE_BIND]
    body_items += [f'"{n}": {v!r}' for n, v in _TEMPLATE_HARDCODE.items()
                   if n in spec.all_fields]
    fn_name = f"func_{funcid}"
    if body_items:
        joined = ",\n            ".join(body_items)
        call_text = (
            f"rows = client.call({funcid!r}, {{\n"
            f"            {joined},\n"
            f"        }})"
        )
    else:
        call_text = f"rows = client.call({funcid!r}, {{}})"
    return (
        f"# {funcid} {spec.desc}\n"
        f"def {fn_name}({sig}):\n"
        f"    cfg = ENVIRONMENTS[{env!r}]\n"
        f"    cfg.common_params = make_common_params(\n"
        f'        custid=custid, orgid=orgid, trdpwd=""\n'
        f"    )\n"
        f"    with KcxpClient(cfg) as client:\n"
        f"        {call_text}\n"
        f"    return rows"
    )


# funcid -> 函数 的映射，方便按编号动态调用
FUNC_FUNCS = {
    "410101": func_410101,
    "410102": func_410102,
    "410201": func_410201,
    "410203": func_410203,
    "410204": func_410204,
    "410205": func_410205,
    "410206": func_410206,
    "410210": func_410210,
    "410211": func_410211,
    "410213": func_410213,
    "410214": func_410214,
    "410215": func_410215,
    "410220": func_410220,
    "410231": func_410231,
    "410232": func_410232,
    "410301": func_410301,
    "410302": func_410302,
    "410303": func_410303,
    "410304": func_410304,
    "410305": func_410305,
    "410306": func_410306,
    "410307": func_410307,
    "410308": func_410308,
    "410309": func_410309,
    "410310": func_410310,
    "410311": func_410311,
    "410312": func_410312,
    "410317": func_410317,
    "410318": func_410318,
    "410320": func_410320,
    "410321": func_410321,
    "410323": func_410323,
    "410324": func_410324,
    "410325": func_410325,
    "410326": func_410326,
    "410327": func_410327,
    "410328": func_410328,
    "410330": func_410330,
    "410331": func_410331,
    "410332": func_410332,
    "410334": func_410334,
    "410335": func_410335,
    "410336": func_410336,
    "410338": func_410338,
    "410339": func_410339,
    "410341": func_410341,
    "410342": func_410342,
    "410401": func_410401,
    "410409": func_410409,
    "410410": func_410410,
    "410411": func_410411,
    "410413": func_410413,
    "410415": func_410415,
    "410420": func_410420,
    "410423": func_410423,
    "410424": func_410424,
    "410426": func_410426,
    "410427": func_410427,
    "410428": func_410428,
    "410429": func_410429,
    "410430": func_410430,
    "410431": func_410431,
    "410432": func_410432,
    "410433": func_410433,
    "410434": func_410434,
    "410435": func_410435,
    "410436": func_410436,
    "410437": func_410437,
    "410438": func_410438,
    "410439": func_410439,
    "410440": func_410440,
    "410442": func_410442,
    "410450": func_410450,
    "410451": func_410451,
    "410452": func_410452,
    "410453": func_410453,
    "410457": func_410457,
    "410458": func_410458,
    "410460": func_410460,
    "410462": func_410462,
    "410465": func_410465,
    "410466": func_410466,
    "410467": func_410467,
    "410468": func_410468,
    "410469": func_410469,
    "410470": func_410470,
    "410471": func_410471,
    "410472": func_410472,
    "410473": func_410473,
    "410474": func_410474,
    "410475": func_410475,
    "410476": func_410476,
    "410477": func_410477,
    "410490": func_410490,
    "410491": func_410491,
    "410492": func_410492,
    "410493": func_410493,
    "410494": func_410494,
    "410495": func_410495,
    "410496": func_410496,
    "410497": func_410497,
    "410498": func_410498,
    "410499": func_410499,
    "410501": func_410501,
    "410502": func_410502,
    "410503": func_410503,
    "410504": func_410504,
    "410505": func_410505,
    "410508": func_410508,
    "410509": func_410509,
    "410510": func_410510,
    "410512": func_410512,
    "410514": func_410514,
    "410516": func_410516,
    "410522": func_410522,
    "410523": func_410523,
    "410525": func_410525,
    "410529": func_410529,
    "410531": func_410531,
    "410533": func_410533,
    "410535": func_410535,
    "410536": func_410536,
    "410537": func_410537,
    "410538": func_410538,
    "410539": func_410539,
    "410545": func_410545,
    "410546": func_410546,
    "410547": func_410547,
    "410548": func_410548,
    "410549": func_410549,
    "410551": func_410551,
    "410552": func_410552,
    "410554": func_410554,
    "410556": func_410556,
    "410557": func_410557,
    "410558": func_410558,
    "410559": func_410559,
    "410561": func_410561,
    "410562": func_410562,
    "410564": func_410564,
    "410565": func_410565,
    "410568": func_410568,
    "410569": func_410569,
    "410571": func_410571,
    "410572": func_410572,
    "410573": func_410573,
    "410574": func_410574,
    "410575": func_410575,
    "410576": func_410576,
    "410578": func_410578,
    "410579": func_410579,
    "410583": func_410583,
    "410586": func_410586,
    "410587": func_410587,
    "410588": func_410588,
    "410589": func_410589,
    "410590": func_410590,
    "410596": func_410596,
    "410597": func_410597,
    "410598": func_410598,
    "410601": func_410601,
    "410602": func_410602,
    "410603": func_410603,
    "410604": func_410604,
    "410605": func_410605,
    "410606": func_410606,
    "410607": func_410607,
    "410608": func_410608,
    "410609": func_410609,
    "410610": func_410610,
    "410611": func_410611,
    "410612": func_410612,
    "410614": func_410614,
    "410615": func_410615,
    "410616": func_410616,
    "410617": func_410617,
    "410618": func_410618,
    "410619": func_410619,
    "410620": func_410620,
    "410621": func_410621,
    "410622": func_410622,
    "410623": func_410623,
    "410624": func_410624,
    "410625": func_410625,
    "410627": func_410627,
    "410628": func_410628,
    "410629": func_410629,
    "410630": func_410630,
    "410636": func_410636,
    "410637": func_410637,
    "410639": func_410639,
    "410640": func_410640,
    "410641": func_410641,
    "410642": func_410642,
    "410643": func_410643,
    "410644": func_410644,
    "410645": func_410645,
    "410646": func_410646,
    "410647": func_410647,
    "410648": func_410648,
    "410650": func_410650,
    "410651": func_410651,
    "410652": func_410652,
    "410653": func_410653,
    "410654": func_410654,
    "410655": func_410655,
    "410656": func_410656,
    "410658": func_410658,
    "410659": func_410659,
    "410660": func_410660,
    "410661": func_410661,
    "410662": func_410662,
    "410663": func_410663,
    "410664": func_410664,
    "410665": func_410665,
    "410668": func_410668,
    "410672": func_410672,
    "410673": func_410673,
    "410674": func_410674,
    "410675": func_410675,
    "410676": func_410676,
    "410677": func_410677,
    "410678": func_410678,
    "410679": func_410679,
    "410680": func_410680,
    "410681": func_410681,
    "410682": func_410682,
    "410683": func_410683,
    "410684": func_410684,
    "410685": func_410685,
    "410686": func_410686,
    "410687": func_410687,
    "410688": func_410688,
    "410689": func_410689,
    "410690": func_410690,
    "410691": func_410691,
    "410692": func_410692,
    "410695": func_410695,
    "410697": func_410697,
    "410698": func_410698,
    "410699": func_410699,
    "410701": func_410701,
    "410702": func_410702,
    "410708": func_410708,
    "410720": func_410720,
    "410722": func_410722,
    "410750": func_410750,
    "410753": func_410753,
    "410754": func_410754,
    "410766": func_410766,
    "410864": func_410864,
    "410865": func_410865,
    "410877": func_410877,
    "410878": func_410878,
    "410879": func_410879,
    "410900": func_410900,
    "410954": func_410954,
    "410978": func_410978,
    "410979": func_410979,
    "410980": func_410980,
    "410985": func_410985,
    "410986": func_410986,
    "410987": func_410987,
    "410989": func_410989,
    "410990": func_410990,
    "410994": func_410994,
    "410995": func_410995,
    "410996": func_410996,
    "411000": func_411000,
    "411001": func_411001,
    "411002": func_411002,
    "411003": func_411003,
    "411004": func_411004,
    "411005": func_411005,
    "411006": func_411006,
    "411007": func_411007,
    "411008": func_411008,
    "411013": func_411013,
    "411015": func_411015,
    "411016": func_411016,
    "411017": func_411017,
    "411020": func_411020,
    "411021": func_411021,
    "411022": func_411022,
    "411023": func_411023,
    "411024": func_411024,
    "411025": func_411025,
    "411027": func_411027,
    "411029": func_411029,
    "411030": func_411030,
    "411031": func_411031,
    "411032": func_411032,
    "411033": func_411033,
    "411034": func_411034,
    "411035": func_411035,
    "411036": func_411036,
    "411037": func_411037,
    "411040": func_411040,
    "411041": func_411041,
    "411050": func_411050,
    "411051": func_411051,
    "411052": func_411052,
    "411053": func_411053,
    "411054": func_411054,
    "411055": func_411055,
    "411056": func_411056,
    "411057": func_411057,
    "411058": func_411058,
    "411080": func_411080,
    "411081": func_411081,
    "411082": func_411082,
    "411083": func_411083,
    "411090": func_411090,
    "411091": func_411091,
    "411092": func_411092,
    "411093": func_411093,
    "411094": func_411094,
    "411095": func_411095,
    "411100": func_411100,
    "411101": func_411101,
    "411102": func_411102,
    "411103": func_411103,
    "411104": func_411104,
    "411105": func_411105,
    "411106": func_411106,
    "411107": func_411107,
    "411108": func_411108,
    "411109": func_411109,
    "411110": func_411110,
    "411111": func_411111,
    "411112": func_411112,
    "411201": func_411201,
    "411202": func_411202,
    "411203": func_411203,
    "411204": func_411204,
    "411205": func_411205,
    "411206": func_411206,
    "411207": func_411207,
    "411208": func_411208,
    "411311": func_411311,
    "411312": func_411312,
    "411511": func_411511,
    "411513": func_411513,
    "411515": func_411515,
    "411517": func_411517,
    "411518": func_411518,
    "411520": func_411520,
    "411521": func_411521,
    "411525": func_411525,
    "411529": func_411529,
    "411545": func_411545,
    "411547": func_411547,
    "411548": func_411548,
    "411549": func_411549,
    "411550": func_411550,
    "411551": func_411551,
    "411552": func_411552,
    "411553": func_411553,
    "411555": func_411555,
    "411560": func_411560,
    "411600": func_411600,
    "411601": func_411601,
    "411602": func_411602,
    "411603": func_411603,
    "411604": func_411604,
    "411605": func_411605,
    "411606": func_411606,
    "411607": func_411607,
    "411608": func_411608,
    "411816": func_411816,
    "411817": func_411817,
    "411818": func_411818,
    "411823": func_411823,
    "411824": func_411824,
    "411825": func_411825,
    "411826": func_411826,
    "411827": func_411827,
    "411828": func_411828,
    "411829": func_411829,
    "411830": func_411830,
    "411831": func_411831,
    "411832": func_411832,
    "411833": func_411833,
    "411834": func_411834,
    "411835": func_411835,
    "411836": func_411836,
    "411837": func_411837,
    "411838": func_411838,
    "411839": func_411839,
    "411840": func_411840,
    "411841": func_411841,
    "411842": func_411842,
    "411843": func_411843,
    "411844": func_411844,
    "411845": func_411845,
    "411846": func_411846,
    "411847": func_411847,
    "411848": func_411848,
    "411849": func_411849,
    "411850": func_411850,
    "411851": func_411851,
    "411852": func_411852,
    "411853": func_411853,
    "411854": func_411854,
    "411855": func_411855,
    "411856": func_411856,
    "411857": func_411857,
    "411858": func_411858,
    "411859": func_411859,
    "411860": func_411860,
    "411888": func_411888,
    "411889": func_411889,
    "411890": func_411890,
    "412001": func_412001,
    "412726": func_412726,
    "412727": func_412727,
    "412728": func_412728,
    "412729": func_412729,
    "412730": func_412730,
    "412731": func_412731,
    "412734": func_412734,
    "412735": func_412735,
    "420232": func_420232,
    "420507": func_420507,
    "420530": func_420530,
    "420531": func_420531,
    "420532": func_420532,
    "420534": func_420534,
    "420535": func_420535,
    "420536": func_420536,
    "420537": func_420537,
    "420538": func_420538,
    "420541": func_420541,
    "420610": func_420610,
    "420611": func_420611,
    "420612": func_420612,
    "420613": func_420613,
    "420614": func_420614,
    "420615": func_420615,
    "420622": func_420622,
    "422001": func_422001,
    "430001": func_430001,
    "430002": func_430002,
    "430003": func_430003,
    "430004": func_430004,
    "430005": func_430005,
    "430006": func_430006,
    "430007": func_430007,
    "430008": func_430008,
    "430009": func_430009,
    "430010": func_430010,
    "430011": func_430011,
    "430012": func_430012,
    "430013": func_430013,
    "430014": func_430014,
    "430015": func_430015,
    "430016": func_430016,
    "430017": func_430017,
    "430018": func_430018,
    "430019": func_430019,
    "430020": func_430020,
    "430021": func_430021,
    "430022": func_430022,
    "430023": func_430023,
    "430024": func_430024,
    "430025": func_430025,
    "430026": func_430026,
    "430027": func_430027,
    "430032": func_430032,
    "430033": func_430033,
    "430038": func_430038,
    "430503": func_430503,
    "430513": func_430513,
    "430622": func_430622,
    "430623": func_430623,
    "430624": func_430624,
    "430625": func_430625,
    "435001": func_435001,
    "435002": func_435002,
    "435003": func_435003,
    "435004": func_435004,
    "435005": func_435005,
    "435006": func_435006,
    "435007": func_435007,
    "435008": func_435008,
    "435009": func_435009,
    "435010": func_435010,
    "435019": func_435019,
    "435020": func_435020,
    "435021": func_435021,
    "435022": func_435022,
    "435023": func_435023,
    "435024": func_435024,
    "435025": func_435025,
    "435026": func_435026,
    "435027": func_435027,
    "435028": func_435028,
    "435029": func_435029,
    "435030": func_435030,
    "435031": func_435031,
    "435032": func_435032,
    "435033": func_435033,
    "435034": func_435034,
    "435035": func_435035,
    "435036": func_435036,
    "435038": func_435038,
    "435039": func_435039,
    "435040": func_435040,
    "435041": func_435041,
    "435042": func_435042,
    "435043": func_435043,
    "435044": func_435044,
    "435045": func_435045,
    "435046": func_435046,
    "435047": func_435047,
    "435048": func_435048,
    "435049": func_435049,
    "435050": func_435050,
    "435051": func_435051,
    "435052": func_435052,
    "435053": func_435053,
    "435054": func_435054,
    "435055": func_435055,
    "435056": func_435056,
    "435057": func_435057,
    "435058": func_435058,
    "435059": func_435059,
    "435060": func_435060,
    "435061": func_435061,
    "435062": func_435062,
    "435063": func_435063,
    "435064": func_435064,
    "435065": func_435065,
    "435066": func_435066,
    "435067": func_435067,
    "435068": func_435068,
    "435069": func_435069,
    "435070": func_435070,
    "435071": func_435071,
    "435072": func_435072,
    "435073": func_435073,
    "435074": func_435074,
    "435075": func_435075,
    "435076": func_435076,
    "435079": func_435079,
    "435080": func_435080,
    "435081": func_435081,
    "435082": func_435082,
    "435083": func_435083,
    "435084": func_435084,
    "435085": func_435085,
    "435086": func_435086,
    "435087": func_435087,
    "435088": func_435088,
    "435089": func_435089,
    "435090": func_435090,
    "435091": func_435091,
    "435092": func_435092,
    "435093": func_435093,
    "435094": func_435094,
    "435095": func_435095,
    "435096": func_435096,
    "435097": func_435097,
    "435098": func_435098,
    "435099": func_435099,
    "435100": func_435100,
    "435101": func_435101,
    "435102": func_435102,
    "435103": func_435103,
    "435104": func_435104,
    "435105": func_435105,
    "435106": func_435106,
    "435107": func_435107,
    "435108": func_435108,
    "435109": func_435109,
    "435111": func_435111,
    "435112": func_435112,
    "452526": func_452526,
    "460001": func_460001,
    "460002": func_460002,
    "460003": func_460003,
    "460009": func_460009,
    "460010": func_460010,
    "460011": func_460011,
    "460012": func_460012,
    "460013": func_460013,
    "460014": func_460014,
    "460015": func_460015,
    "460016": func_460016,
    "460017": func_460017,
    "460018": func_460018,
    "460019": func_460019,
    "460020": func_460020,
    "460021": func_460021,
    "460022": func_460022,
    "460023": func_460023,
    "460024": func_460024,
    "460025": func_460025,
    "460026": func_460026,
    "460027": func_460027,
    "460028": func_460028,
    "460030": func_460030,
    "460032": func_460032,
    "460036": func_460036,
    "460037": func_460037,
    "460040": func_460040,
    "460041": func_460041,
    "460042": func_460042,
    "460043": func_460043,
    "460044": func_460044,
    "460045": func_460045,
    "460046": func_460046,
    "460047": func_460047,
    "460048": func_460048,
    "460049": func_460049,
    "460050": func_460050,
    "460051": func_460051,
    "461036": func_461036,
    "461037": func_461037,
    "461038": func_461038,
    "470590": func_470590,
    "470591": func_470591,
    "470592": func_470592,
    "470593": func_470593,
    "470595": func_470595,
    "471107": func_471107,
    "471204": func_471204,
    "471205": func_471205,
    "471207": func_471207,
    "471209": func_471209,
    "471211": func_471211,
    "480011": func_480011,
    "490133": func_490133,
    "490134": func_490134,
    "490135": func_490135,
    "499502": func_499502,
    "499503": func_499503,
    "R1010004": func_R1010004,
    "R1010005": func_R1010005,
    "R1010006": func_R1010006,
    "R1010007": func_R1010007,
    "R1010008": func_R1010008,
    "R1010009": func_R1010009,
    "R1010010": func_R1010010,
    "R1010011": func_R1010011,
    "R1010012": func_R1010012,
    "R1010026": func_R1010026,
    "R1010027": func_R1010027,
}

__all__ = ["func_410101", "func_410102", "func_410201", "func_410203", "func_410204", "func_410205", "func_410206", "func_410210", "func_410211", "func_410213", "func_410214", "func_410215", "func_410220", "func_410231", "func_410232", "func_410301", "func_410302", "func_410303", "func_410304", "func_410305", "func_410306", "func_410307", "func_410308", "func_410309", "func_410310", "func_410311", "func_410312", "func_410317", "func_410318", "func_410320", "func_410321", "func_410323", "func_410324", "func_410325", "func_410326", "func_410327", "func_410328", "func_410330", "func_410331", "func_410332", "func_410334", "func_410335", "func_410336", "func_410338", "func_410339", "func_410341", "func_410342", "func_410401", "func_410409", "func_410410", "func_410411", "func_410413", "func_410415", "func_410420", "func_410423", "func_410424", "func_410426", "func_410427", "func_410428", "func_410429", "func_410430", "func_410431", "func_410432", "func_410433", "func_410434", "func_410435", "func_410436", "func_410437", "func_410438", "func_410439", "func_410440", "func_410442", "func_410450", "func_410451", "func_410452", "func_410453", "func_410457", "func_410458", "func_410460", "func_410462", "func_410465", "func_410466", "func_410467", "func_410468", "func_410469", "func_410470", "func_410471", "func_410472", "func_410473", "func_410474", "func_410475", "func_410476", "func_410477", "func_410490", "func_410491", "func_410492", "func_410493", "func_410494", "func_410495", "func_410496", "func_410497", "func_410498", "func_410499", "func_410501", "func_410502", "func_410503", "func_410504", "func_410505", "func_410508", "func_410509", "func_410510", "func_410512", "func_410514", "func_410516", "func_410522", "func_410523", "func_410525", "func_410529", "func_410531", "func_410533", "func_410535", "func_410536", "func_410537", "func_410538", "func_410539", "func_410545", "func_410546", "func_410547", "func_410548", "func_410549", "func_410551", "func_410552", "func_410554", "func_410556", "func_410557", "func_410558", "func_410559", "func_410561", "func_410562", "func_410564", "func_410565", "func_410568", "func_410569", "func_410571", "func_410572", "func_410573", "func_410574", "func_410575", "func_410576", "func_410578", "func_410579", "func_410583", "func_410586", "func_410587", "func_410588", "func_410589", "func_410590", "func_410596", "func_410597", "func_410598", "func_410601", "func_410602", "func_410603", "func_410604", "func_410605", "func_410606", "func_410607", "func_410608", "func_410609", "func_410610", "func_410611", "func_410612", "func_410614", "func_410615", "func_410616", "func_410617", "func_410618", "func_410619", "func_410620", "func_410621", "func_410622", "func_410623", "func_410624", "func_410625", "func_410627", "func_410628", "func_410629", "func_410630", "func_410636", "func_410637", "func_410639", "func_410640", "func_410641", "func_410642", "func_410643", "func_410644", "func_410645", "func_410646", "func_410647", "func_410648", "func_410650", "func_410651", "func_410652", "func_410653", "func_410654", "func_410655", "func_410656", "func_410658", "func_410659", "func_410660", "func_410661", "func_410662", "func_410663", "func_410664", "func_410665", "func_410668", "func_410672", "func_410673", "func_410674", "func_410675", "func_410676", "func_410677", "func_410678", "func_410679", "func_410680", "func_410681", "func_410682", "func_410683", "func_410684", "func_410685", "func_410686", "func_410687", "func_410688", "func_410689", "func_410690", "func_410691", "func_410692", "func_410695", "func_410697", "func_410698", "func_410699", "func_410701", "func_410702", "func_410708", "func_410720", "func_410722", "func_410750", "func_410753", "func_410754", "func_410766", "func_410864", "func_410865", "func_410877", "func_410878", "func_410879", "func_410900", "func_410954", "func_410978", "func_410979", "func_410980", "func_410985", "func_410986", "func_410987", "func_410989", "func_410990", "func_410994", "func_410995", "func_410996", "func_411000", "func_411001", "func_411002", "func_411003", "func_411004", "func_411005", "func_411006", "func_411007", "func_411008", "func_411013", "func_411015", "func_411016", "func_411017", "func_411020", "func_411021", "func_411022", "func_411023", "func_411024", "func_411025", "func_411027", "func_411029", "func_411030", "func_411031", "func_411032", "func_411033", "func_411034", "func_411035", "func_411036", "func_411037", "func_411040", "func_411041", "func_411050", "func_411051", "func_411052", "func_411053", "func_411054", "func_411055", "func_411056", "func_411057", "func_411058", "func_411080", "func_411081", "func_411082", "func_411083", "func_411090", "func_411091", "func_411092", "func_411093", "func_411094", "func_411095", "func_411100", "func_411101", "func_411102", "func_411103", "func_411104", "func_411105", "func_411106", "func_411107", "func_411108", "func_411109", "func_411110", "func_411111", "func_411112", "func_411201", "func_411202", "func_411203", "func_411204", "func_411205", "func_411206", "func_411207", "func_411208", "func_411311", "func_411312", "func_411511", "func_411513", "func_411515", "func_411517", "func_411518", "func_411520", "func_411521", "func_411525", "func_411529", "func_411545", "func_411547", "func_411548", "func_411549", "func_411550", "func_411551", "func_411552", "func_411553", "func_411555", "func_411560", "func_411600", "func_411601", "func_411602", "func_411603", "func_411604", "func_411605", "func_411606", "func_411607", "func_411608", "func_411816", "func_411817", "func_411818", "func_411823", "func_411824", "func_411825", "func_411826", "func_411827", "func_411828", "func_411829", "func_411830", "func_411831", "func_411832", "func_411833", "func_411834", "func_411835", "func_411836", "func_411837", "func_411838", "func_411839", "func_411840", "func_411841", "func_411842", "func_411843", "func_411844", "func_411845", "func_411846", "func_411847", "func_411848", "func_411849", "func_411850", "func_411851", "func_411852", "func_411853", "func_411854", "func_411855", "func_411856", "func_411857", "func_411858", "func_411859", "func_411860", "func_411888", "func_411889", "func_411890", "func_412001", "func_412726", "func_412727", "func_412728", "func_412729", "func_412730", "func_412731", "func_412734", "func_412735", "func_420232", "func_420507", "func_420530", "func_420531", "func_420532", "func_420534", "func_420535", "func_420536", "func_420537", "func_420538", "func_420541", "func_420610", "func_420611", "func_420612", "func_420613", "func_420614", "func_420615", "func_420622", "func_422001", "func_430001", "func_430002", "func_430003", "func_430004", "func_430005", "func_430006", "func_430007", "func_430008", "func_430009", "func_430010", "func_430011", "func_430012", "func_430013", "func_430014", "func_430015", "func_430016", "func_430017", "func_430018", "func_430019", "func_430020", "func_430021", "func_430022", "func_430023", "func_430024", "func_430025", "func_430026", "func_430027", "func_430032", "func_430033", "func_430038", "func_430503", "func_430513", "func_430622", "func_430623", "func_430624", "func_430625", "func_435001", "func_435002", "func_435003", "func_435004", "func_435005", "func_435006", "func_435007", "func_435008", "func_435009", "func_435010", "func_435019", "func_435020", "func_435021", "func_435022", "func_435023", "func_435024", "func_435025", "func_435026", "func_435027", "func_435028", "func_435029", "func_435030", "func_435031", "func_435032", "func_435033", "func_435034", "func_435035", "func_435036", "func_435038", "func_435039", "func_435040", "func_435041", "func_435042", "func_435043", "func_435044", "func_435045", "func_435046", "func_435047", "func_435048", "func_435049", "func_435050", "func_435051", "func_435052", "func_435053", "func_435054", "func_435055", "func_435056", "func_435057", "func_435058", "func_435059", "func_435060", "func_435061", "func_435062", "func_435063", "func_435064", "func_435065", "func_435066", "func_435067", "func_435068", "func_435069", "func_435070", "func_435071", "func_435072", "func_435073", "func_435074", "func_435075", "func_435076", "func_435079", "func_435080", "func_435081", "func_435082", "func_435083", "func_435084", "func_435085", "func_435086", "func_435087", "func_435088", "func_435089", "func_435090", "func_435091", "func_435092", "func_435093", "func_435094", "func_435095", "func_435096", "func_435097", "func_435098", "func_435099", "func_435100", "func_435101", "func_435102", "func_435103", "func_435104", "func_435105", "func_435106", "func_435107", "func_435108", "func_435109", "func_435111", "func_435112", "func_452526", "func_460001", "func_460002", "func_460003", "func_460009", "func_460010", "func_460011", "func_460012", "func_460013", "func_460014", "func_460015", "func_460016", "func_460017", "func_460018", "func_460019", "func_460020", "func_460021", "func_460022", "func_460023", "func_460024", "func_460025", "func_460026", "func_460027", "func_460028", "func_460030", "func_460032", "func_460036", "func_460037", "func_460040", "func_460041", "func_460042", "func_460043", "func_460044", "func_460045", "func_460046", "func_460047", "func_460048", "func_460049", "func_460050", "func_460051", "func_461036", "func_461037", "func_461038", "func_470590", "func_470591", "func_470592", "func_470593", "func_470595", "func_471107", "func_471204", "func_471205", "func_471207", "func_471209", "func_471211", "func_480011", "func_490133", "func_490134", "func_490135", "func_499502", "func_499503", "func_R1010004", "func_R1010005", "func_R1010006", "func_R1010007", "func_R1010008", "func_R1010009", "func_R1010010", "func_R1010011", "func_R1010012", "func_R1010026", "func_R1010027", "call", "gen_func_template", "FUNC_FUNCS"]
