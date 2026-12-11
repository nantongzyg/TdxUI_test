# encoding: utf-8
from common.logger import logger
from common.connectSqlServer import SqlServerDb
from decimal import Decimal, ROUND_HALF_UP
conDB = SqlServerDb()


class DBGetPrice:


    def get_lastprice(self, stkcode):
        """
          获取昨收价
        """
        stkcode = str(stkcode)
        sql = "select lastprice as LASTPRICE from stkprice where stkcode = '%s'" % stkcode
        ret = conDB.sql_select(sql, 'JZJY')[0][0]

        print('<价格：',ret,'>')
        return ret


    def get_price(self, pricetype, market, stkcode):
        """
          获取普通价格
        """
        pricetype = str(pricetype)  # '涨板价','跌板价','随机价','固定价','最新价'
        market = str(market)
        stkcode = str(stkcode)
        finalprice = ''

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
            print(valuationsql)
            valuation = conDB.sql_select(valuationsql, 'JZJY')
            if valuation and valuation[0][0] > 0\
                    :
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
            print(sql)
            # logger.info(sql)
            raw_finalprice = str(conDB.sql_select(sql, 'JZJY')[0][0])
            print('raw_finalprice:', raw_finalprice)
            finalprice = Decimal(raw_finalprice).quantize(Decimal('0.00'))
            print('finalprice:', finalprice)
            return finalprice


        def get_lastprice(stkcode):
            sql = "select lastprice as LASTPRICE from stkprice where stkcode = '%s'" % stkcode
            print(sql)
            raw_finalprice = str(conDB.sql_select(sql, 'JZJY')[0][0])
            print('raw_finalprice:', raw_finalprice)
            finalprice = Decimal(str(raw_finalprice))
            print('finalprice:', finalprice)
            return finalprice

        # logger.info('***** DB_GetPrice begining *****')
        if pricetype == '固定价' or pricetype == '最新价':
            finalprice = getFix_Lastestprice(pricetype, stkcode)
        elif pricetype == '涨板价' or pricetype == '跌板价' or pricetype == '随机价':
            finalprice = getHigh_Low_Ranprice(pricetype, stkcode, market)
        elif pricetype == '昨收价':
            finalprice = get_lastprice(stkcode)
        else:
            logger.info('***** wrong pricetype *****')
        print('<价格：',finalprice,'>')
        return finalprice

    def get_priceB(self, pricetype, market, stkcode):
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
            finalprice = conDB.sql_select(sql, 'JZJYB')[0][0]
            return finalprice

        def getHigh_Low_Ranprice(pricetype, stkcode, market):
            newdict = {'涨板价': 'maxrisevalue', '跌板价': 'maxdownvalue',
                       '随机价': 'ROUND(((maxrisevalue - maxdownvalue) * RAND() + maxdownvalue), 2) '}
            sql = "select %s as FINALPRICE from stktrd where stkcode = '%s'and market = '%s'" % (
                newdict[pricetype], stkcode, market)

            # logger.info(sql)
            finalprice = conDB.sql_select(sql, 'JZJYB')[0][0]
            return finalprice

        def get_lastprice(stkcode):
            sql = "select lastprice as LASTPRICE from stkprice where stkcode = '%s'" % stkcode
            finalprice = conDB.sql_select(sql, 'JZJYB')[0][0]
            return finalprice

        # logger.info('***** DB_GetPrice begining *****')
        if pricetype == '固定价' or pricetype == '最新价':
            finalprice = getFix_Lastestprice(pricetype, stkcode)
        elif pricetype == '涨板价' or pricetype == '跌板价' or pricetype == '随机价':
            finalprice = getHigh_Low_Ranprice(pricetype, stkcode, market)
        elif pricetype == '昨收价':
            finalprice = get_lastprice(stkcode)
        else:
            logger.info('***** wrong pricetype *****')
        print('<价格：',finalprice,'>')
        return finalprice

    def get_bond_price(self, stkcode, price, pricetype, exchrate):
        """
         获取债券价格
        """
        stkcode = str(stkcode)
        price = str(price)
        pricetype = str(pricetype).strip()
        exchrate = str(exchrate).strip()
        orderPrice = ''
        sql = ''
        if pricetype == "":
            pricetype = "最新价"
        if exchrate == "":
            exchrate = "0.1"
        exchrate = float(exchrate)

        if pricetype == "最新价":
            sql = "select lastprice as BASEPRICE from stkprice where stkcode='%s'" % stkcode
        if pricetype == "前日收盘价":
            sql = "select closeprice as BASEPRICE from stkprice where stkcode='%s'" % stkcode
        baseprice = conDB.sql_select(sql, 'JZJY')[0][0]
        # baseprice = ckDbResult(ret, 'BASEPRICE', NOP)
        baseprice = float(baseprice)
        # logger.info("Base price is " + str(baseprice))
        # logger.info("exchrate is " + str(exchrate))

        if price == "涨停价":
            orderPrice = baseprice * (1 + exchrate)
            # logger.info("Order price is " + str(orderPrice))

            intPart = int(str(orderPrice).split(".")[0])
            decimalPart = orderPrice - intPart

            if len(str(decimalPart)) > 4:
                tmpValue = str(decimalPart)[:4]
                orderPrice = intPart + float(tmpValue)

        elif price == "跌停价":
            orderPrice = baseprice * (1 - exchrate)
            # logger.info("Order price is " + str(orderPrice))

            intPart = int(str(orderPrice).split(".")[0])
            decimalPart = orderPrice - intPart

            if len(str(decimalPart)) > 4:
                checkValue = str(decimalPart)[4:]
                tmpValue = str(decimalPart)[:4]
                if checkValue.count("0") == len(checkValue):
                    orderPrice = intPart + float(tmpValue)
                else:
                    orderPrice = intPart + float(tmpValue) + 0.01

        elif price == "随机价":
            orderPrice = baseprice
            # logger.info("Order price is " + str(orderPrice))

        elif price == "当日收盘价":
            sql = "select price1 from szjys_phhq where stkcode='%s'" %(stkcode)
            ret = conDB.sql_select(sql, 'JZJY')
            orderPrice = ret[0][0]

            # orderPrice = ckDbResult(ret, 'PRICE1', NOP)

        elif price == "加权平均价":
            sql = "select price2 from szjys_phhq where stkcode='%s'" %(stkcode)
            ret = conDB.sql_select(sql, 'JZJY')
            orderPrice = ret[0][0]

        return orderPrice

    def get_close_price(self, stkcode):
        sql = "select closeprice as CLOSEPRICE from stkprice where stkcode = '%s'" %(stkcode)
        ret = conDB.sql_select(sql, 'JZJY')[0][0]
        print('<价格：', ret,'>')
        return ret


if __name__ == '__main__':
    # DBGetPrice().get_Lastprice('600000')
    price = DBGetPrice().get_price('跌板价', '1', 600001)
    print(price)
