# coding=gbk

from config.configInfo import RZRQ_SZA, RZRQ_SHA, RZRQ_JA
from common.connectSqlServer import SqlServerDb

conDB = SqlServerDb()


class DBSRGetCustid:
    def get_custid_sr(self, market, orderstatus):
        """
        双融 客户代码
        :param market:
        :param orderstatus:
        :return:
        """
        orderstatus = str(orderstatus)
        market = str(market)

        seatNo = ""
        seatdict = {'0': RZRQ_SZA, '1': RZRQ_SHA, 'B': RZRQ_JA}
        DemoDb_SEAT = seatdict[market]

        if str(market) in ("1"):
            if (orderstatus == "已报"):
                seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
            if (orderstatus == "部成"):
                seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
            if (orderstatus == "已成"):
                seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        if str(market) in ("0"):
            if (orderstatus == "已报"):
                seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
            if (orderstatus == "部成"):
                seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
            if (orderstatus == "已成"):
                seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        if str(market) in ("B"):
            if (orderstatus == "已报"):
                seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
            if (orderstatus == "部成"):
                seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
            if (orderstatus == "已成"):
                seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        market = "(" + ",".join(["\'%s\'" % item for item in market.split("|")]) + ")"

        # 账号
        SQL = "select top 1 custid from secuid as a where market in %s and status='0' and seat='%s' and foreignflag='0' and custid in ( SELECT custid FROM fundinfo where activeflag = '1' and creditstatus = '0'  and status='0' and fundlimit = '') order by NEWID()" % (market, seatNo)
        print(SQL)
        ret = conDB.sql_select(SQL,'RZRQ')
        custid = ret[0][0]

        return custid

    def get_newstk_custid_sr(self, orderstatus,market,orderstatussz,marketsz):
        """
        双融-新股新债custid
        """
        seatdict = {'0': RZRQ_SZA, '1': RZRQ_SHA}

        DemoDb_SEAT = seatdict[market]
        DemoDb_SEATSZ = seatdict[marketsz]

        singleflag = '0'

        orderstatus = str(orderstatus)
        market = str(market)
        orderstatussz = str(orderstatussz)
        marketsz = str(marketsz)

        seatNo = ""
        ret = ""

        if (orderstatus == "已报"):
            seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
        if (orderstatus == "部成"):
            seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
        if (orderstatus == "已成"):
            seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        if (orderstatussz == "已报"):
            seatNosz = DemoDb_SEATSZ.split(",")[0].split(":")[1].replace(' ', '')
        if (orderstatussz == "部成"):
            seatNosz = DemoDb_SEATSZ.split(",")[1].split(":")[1].replace(' ', '')
        if (orderstatussz == "已成"):
            seatNosz = DemoDb_SEATSZ.split(",")[2].split(":")[1].replace(' ', '')

        # market = "(" + ",".join(["\'%s\'" % item for item in market.split("|")]) + ")"

        sql = "select top 1 a.custid from secuid as a inner join fundinfo as b on a.custid=b.custid inner join custbaseinfo as c on a.custid=c.custid inner join customer as d on a.custid=d.custid where a.custid in (select custid from secuid where market='%s' and seat='%s' and custid in (select custid from secuid where market='%s' and seat='%s'))  and a.status='0' and b.status='0' and (b.operway like '%%1%%' or b.operway='@') and b.fundlimit not like '%%[1|2]%%' and a.seculimit not like '%%[B|S]%%'and c.singleflag='%s'  and d.status='0' order by NEWID()" % (
            market, seatNo, marketsz, seatNosz, singleflag)
        ret = conDB.sql_select(sql,'RZRQ')
        custid=ret[0][0]

        return custid


if __name__ == '__main__':
    # ret = DBSRGetCustid().get_newstk_custid_sr("1","部成","0","已成")
    ret = DBSRGetCustid().get_custid_sr('B','已报')
    print(ret)
