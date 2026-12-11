# encoding: utf-8
from common.logger import logger
from common.connectSqlServer import SqlServerDb
from decimal import Decimal, ROUND_HALF_UP
conDB = SqlServerDb()


class DBSRGetPrice:


    def get_lastprice_sr(self, stkcode):
        """
          获取昨收价
        """
        stkcode = str(stkcode)
        sql = "select lastprice as LASTPRICE from stkprice where stkcode = '%s'" % stkcode
        ret = conDB.sql_select(sql, 'RZRQ')[0][0]

        print('<价格：',ret,'>')
        return ret


    def get_price_sr(self, pricetype, market, stkcode):
        """
          获取普通价格
        """
        pricetype = str(pricetype)  # '涨板价','跌板价','随机价','固定价','最新价'
        market = str(market)
        stkcode = str(stkcode)
        finalprice = ''
        def getFix_Lastestprice(pricetype, stkcode):
            newdict = {'固定价': 'fixprice as FINALPRICE from stktrd', '最新价': 'lastprice as FINALPRICE from stkprice'}
            sql = "select %s where stkcode='%s'" % (newdict[pricetype], stkcode)
            print(sql)
            # 原始值
            raw_finalprice = str(conDB.sql_select(sql, 'RZRQ')[0][0])
            # 转Decimal，用字符串中转，规避float精度坑
            finalprice = Decimal(str(raw_finalprice))
            print(finalprice)

            valuationsql = "select valprice from bondvaluation where stkcode ='%s'" % (stkcode)
            print(valuationsql)
            valuation = conDB.sql_select(valuationsql, 'RZRQ')
            if valuation and valuation[0][0] > 0:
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

        def getHigh_Low_Ranprice(pricetype, stkcode, market):
            newdict = {'涨板价': 'maxrisevalue', '跌板价': 'maxdownvalue',
                       '随机价': 'ROUND(((maxrisevalue - maxdownvalue) * RAND() + maxdownvalue), 2) '}
            sql = "select %s as FINALPRICE from stktrd where stkcode = '%s'and market = '%s'" % (
                newdict[pricetype], stkcode, market)
            # logger.info(sql)
            raw_finalprice = str(conDB.sql_select(sql, 'RZRQ')[0][0])
            # 转Decimal，用字符串中转，规避float精度坑
            finalprice = Decimal(str(raw_finalprice))
            #finalprice = conDB.sql_select(sql, 'RZRQ')[0][0]
            return finalprice

        # logger.info('***** DB_GetPrice begining *****')
        if pricetype == '固定价' or pricetype == '最新价':
            finalprice = getFix_Lastestprice(pricetype, stkcode)
        elif pricetype == '涨板价' or pricetype == '跌板价' or pricetype == '随机价':
            finalprice = getHigh_Low_Ranprice(pricetype, stkcode, market)
        else:
            logger.info('***** wrong pricetype *****')

        print('<价格：', finalprice, '>')
        return finalprice


    def get_close_price_sr(self, stkcode):
        sql = "select closeprice as CLOSEPRICE from stkprice where stkcode = '%s'" %(stkcode)
        ret = conDB.sql_select(sql, 'RZRQ')[0][0]
        print('<价格：', ret,'>')
        return ret


if __name__ == '__main__':
    price = DBSRGetPrice().get_price_sr('随机价', '1', 510010)
    print(price)
