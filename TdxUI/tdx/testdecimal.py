from decimal import Decimal, ROUND_HALF_UP
from common.logger import logger
from common.connectSqlServer import SqlServerDb
conDB = SqlServerDb()

def getFix_Lastestprice(pricetype, stkcode):
    print(stkcode)
    newdict = {'固定价': 'fixprice as FINALPRICE from stktrd', '最新价': 'lastprice as FINALPRICE from stkprice'}
    sql = "select %s where stkcode='%s'" % (newdict[pricetype], stkcode)
    print(sql)
    # 原始值
    raw_finalprice = conDB.sql_select(sql, 'JZJY')[0][0]
    # 转Decimal，用字符串中转，规避float精度坑
    finalprice = Decimal(str(raw_finalprice))
    print(finalprice)

    valuationsql = "select valprice from bondvaluation where stkcode ='%s'" % (stkcode)
    valuation = conDB.sql_select(valuationsql, 'JZJY')
    if valuation[0][0] > 0:
        raw_val = valuation[0][0]
        # 先转Decimal，再做3位四舍五入，不要用round！
        d_val = Decimal(str(raw_val))
        d_val = d_val.quantize(Decimal("0.00"), rounding=ROUND_HALF_UP)
        finalprice = str(d_val).rstrip('0').rstrip('.')
        print(finalprice)
    # 内部直接格式化，返回字符串；None则返回None
    if finalprice is not None:
        return finalprice
    else:
        return None

finalprice = getFix_Lastestprice('最新价', '010706')