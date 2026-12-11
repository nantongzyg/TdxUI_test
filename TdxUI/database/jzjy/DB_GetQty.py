# encoding: utf-8
from common.connectSqlServer import SqlServerDb

conDB = SqlServerDb()


class DBGetQty:
    '''
    获取最小交易数量
    根据证券代码从集中交易数据库的stktrd获取buyunit和minqty，取二者中的最大值作为最小交易数量
    '''

    def get_MinQty(self, stkcode):
        sysName = "JZJY"
        stkcode = str(stkcode)

        sql = "select buyunit,minqty from stktrd where stkcode='%s'" % stkcode
        result = conDB.sql_select(sql, 'JZJY')
        minQty = result[0][1]
        buyUnit = result[0][0]

        # print("minQty =" , minQty)
        # print("buyUnit =" , buyUnit)
        maxValue = max(minQty, buyUnit)
        # print(maxValue)
        return maxValue

    '''
    获取最大委托数量
    根据证券代码从集中交易数据库中的stktrd表格获取maxqty作为最大委托数量
    '''

    def get_MaxQty(self, stkcode):
        stkcode = str(stkcode)
        sql = "select maxqty from stktrd where stkcode='%s'" % stkcode
        print(sql)
        # result = runService("SQLSERVER", "QUERY", "USER %s PASSWORD %s IP %s PORT %s SID %s  Sql \"%s\"" % (
        # DemoDbUser, DemoDbPwd, DemoDbIp, DemoDbPort, DemoDbName, sql))
        result = conDB.sql_select(sql, 'JZJY')
        maxQty = result[0][0]

        # print("MaxQty =" , maxQty)

        return maxQty


if __name__ == '__main__':
    # 获取最小数量
    DBGetQty().get_MinQty('000001')
    # 获取最大数量
    DBGetQty().get_MaxQty('000001')
