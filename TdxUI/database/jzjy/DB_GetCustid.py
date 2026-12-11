# coding=gbk

from config.configInfo import JZJY_SZA, JZJY_SHA, JZJY_SZB, JZJY_SHB, JZJY_GZ,JZJY_SGT
from common.connectSqlServer import SqlServerDb

conDB = SqlServerDb()


class DBGetCustid:
    def get_custid(self, market, orderstatus):

        orderstatus = str(orderstatus)
        market = str(market)
        singleflag = '0'

        # 根据市场找席位
        if market in ("深A", "0", "深港通", "S"):  # shenA
            DemoDb_SEAT = JZJY_SZA
        if market in ("沪A", "1", "沪港通", "5"):  # huA
            DemoDb_SEAT = JZJY_SHA
        if market in ("深B", "2"):  # shenB
            DemoDb_SEAT = JZJY_SZB
        if market in ("沪B", "3"):  # huB
            DemoDb_SEAT = JZJY_SHB
        if market in ("股转A", "股转B", "6", "7","股转","京","B"):  # huB
            DemoDb_SEAT = JZJY_GZ

        seatNo = ""

        # 根据“状态”，找出对应的席位号
        if (orderstatus == "已报"):
            seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
        if (orderstatus == "部成"):
            seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
        if (orderstatus == "已成"):
            seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        market = "(" + ",".join(["\'%s\'" % item for item in market.split("|")]) + ")"

        sql = "select top 1 a.custid from secuid as a inner join fundinfo as b on a.custid=b.custid and b.fundpwd != '' inner join custbaseinfo as c on a.custid=c.custid inner join customer as d on a.custid=d.custid where a.market in %s and a.foreignflag='0' and a.status='0' and b.status='0' and a.custid like ('1653%%') and (b.operway like '%%t%%' or b.operway='@') and b.custid not in (select custid from fundinfo group by custid having count(custid)>1) and b.fundlimit not like '%%[Q|R|1|2]%%' and c.singleflag='%s' and a.seat='%s' and a.orgid in(1653,1647,1648) and d.status='0' and a.bondreg != '1' order by NEWID()" % (
            market, singleflag,seatNo)

        ret = conDB.sql_select(sql, 'JZJY')[0][0]
        print(sql)

        return ret
        # print(self.sql_select(sql,'JZJY')[0][0])

    def get_custidDZ(self, market, orderstatus):

        orderstatus = str(orderstatus)
        market = str(market)
        singleflag = '0'

        # 根据市场找席位
        if market in ("深A", "0", "深港通", "S"):  # shenA
            DemoDb_SEAT = JZJY_SZA
        if market in ("沪A", "1", "沪港通", "5"):  # huA
            DemoDb_SEAT = JZJY_SHA
        if market in ("深B", "2"):  # shenB
            DemoDb_SEAT = JZJY_SZB
        if market in ("沪B", "3"):  # huB
            DemoDb_SEAT = JZJY_SHB
        if market in ("股转A", "股转B", "6", "7", "股转", "京", "B"):  # huB
            DemoDb_SEAT = JZJY_GZ

        seatNo = ""

        # 根据“状态”，找出对应的席位号
        if (orderstatus == "已报"):
            seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
        if (orderstatus == "部成"):
            seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
        if (orderstatus == "已成"):
            seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        market = "(" + ",".join(["\'%s\'" % item for item in market.split("|")]) + ")"

        sql = "select top 1 a.custid from secuid as a inner join fundinfo as b on a.custid=b.custid and b.fundpwd != '' inner join custbaseinfo as c on a.custid=c.custid inner join customer as d on a.custid=d.custid where a.market in %s and a.foreignflag='0' and a.status='0' and b.status='0' and a.custid in ('1653101266','1653101313','1653101327','1653101353','1653101359','1653101370','1653101451','1653101457','1653101497','1653101545','1653101546','1653101658','1653101679','1653101760','1653101787','1653101793','1653101887','1653101896','1653002061','1653002235','1653002256','1653003288','1653003364','1653003685','1653003814','1653104743','1653002011','1653002165','1653002392','1653002473','1653002811','1653003052','1653003226','1653003507','1653003925','1653003926','1653003943','1653034111','1653006075','1653032930','1653047981','1653048257','1653049649','1653049833','1653050176','1653050392','1653050618') and (b.operway like '%%t%%' or b.operway='@') and b.custid not in (select custid from fundinfo group by custid having count(custid)>1) and b.fundlimit not like '%%[Q|R|1|2]%%' and c.singleflag='%s' and a.seat='%s' and a.orgid in(1653,1647,1648) and d.status='0' and a.bondreg != '1' order by NEWID()" % (
            market, singleflag, seatNo)
        print(sql)
        ret = conDB.sql_select(sql, 'JZJY')[0][0]
        return ret
        # print(self.sql_select(sql,'JZJY')[0][0])

    def get_custidDZlimit(self, market, orderstatus):

        orderstatus = str(orderstatus)
        market = str(market)
        singleflag = '0'

        # 根据市场找席位
        if market in ("深A", "0", "深港通", "S"):  # shenA
            DemoDb_SEAT = JZJY_SZA
        if market in ("沪A", "1", "沪港通", "5"):  # huA
            DemoDb_SEAT = JZJY_SHA
        if market in ("深B", "2"):  # shenB
            DemoDb_SEAT = JZJY_SZB
        if market in ("沪B", "3"):  # huB
            DemoDb_SEAT = JZJY_SHB
        if market in ("股转A", "股转B", "6", "7", "股转", "京", "B"):  # huB
            DemoDb_SEAT = JZJY_GZ

        seatNo = ""

        # 根据“状态”，找出对应的席位号
        if (orderstatus == "已报"):
            seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
        if (orderstatus == "部成"):
            seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
        if (orderstatus == "已成"):
            seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        market = "(" + ",".join(["\'%s\'" % item for item in market.split("|")]) + ")"

        sql = "select top 1 a.custid from secuid as a inner join fundinfo as b on a.custid=b.custid and b.fundpwd != '' inner join custbaseinfo as c on a.custid=c.custid inner join customer as d on a.custid=d.custid where a.market in %s and a.foreignflag='0' and a.status='0' and b.status='0' and a.custid in ('1653101266','1653101313','1653101327','1653101353','1653101359','1653101370','1653101451','1653101457','1653101497','1653101545','1653101546','1653101658','1653101679','1653101760','1653101787','1653101793','1653101887','1653101896','1653002061','1653002235','1653002256','1653003288','1653003364','1653003685','1653003814','1653104743','1653002011','1653002165','1653002392','1653002473','1653002811','1653003052','1653003226','1653003507','1653003925','1653003926','1653003943','1653034111') and (b.operway like '%%t%%' or b.operway='@') and b.custid not in (select custid from fundinfo group by custid having count(custid)>1) and b.fundlimit not like '%%[Q|R|1|2]%%' and c.singleflag='%s' and a.seat='%s' and a.orgid in(1653,1647,1648) and d.status='0' and a.bondreg != '1' order by NEWID()" % (
            market, singleflag, seatNo)
        print(sql)
        ret = conDB.sql_select(sql, 'JZJY')[0][0]
        return ret
        # print(self.sql_select(sql,'JZJY')[0][0])

    def get_newstk_custid(self, orderstatus,market,orderstatussz,marketsz):
        """
        获取 新股新债 账号
        :param market:
        :param orderstatus:
        :param marketsz:
        :return:
        """
        seatNo = ""
        singleflag ='0'

        seatdict = {'0': JZJY_SZA, '1': JZJY_SHA, '2': JZJY_SZB, '3': JZJY_SHB, 'S': JZJY_SGT}

        DemoDb_SEAT = seatdict[market]
        DemoDb_SEATSZ = seatdict[marketsz]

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

        sql = "select top 1 a.custid from secuid as a inner join fundinfo as b on a.custid=b.custid inner join custbaseinfo as c on a.custid=c.custid inner join customer as d on a.custid=d.custid where a.custid in (select custid from secuid where market='%s' and seat='%s' and custid in (select custid from secuid where market='%s' and seat='%s'))  and a.status='0' and b.status='0' and (b.operway like '%%1%%' or b.operway='@') and b.fundlimit not like '%%[1|2]%%' and a.seculimit not like '%%[B|S]%%'and c.singleflag='%s' and d.status='0' order by NEWID()" % (
        market, seatNo, marketsz, seatNosz, singleflag)
        # print(sql)
        custid = conDB.sql_select(sql,"JZJY")[0][0]

        return custid

    def get_fundcustid(self,market,orderstatus):
        """
        场内基金-客户代码
        :param market:
        :param orderstatus:
        :return:
        """
        seatNo = ""
        singleflag = '0'

        seatdict = {'0': JZJY_SZA, '1': JZJY_SHA, '2': JZJY_SZB}
        DemoDb_SEAT = seatdict[market]

        if (orderstatus == "已报"):
            seatNo = DemoDb_SEAT.split(",")[0].split(":")[1].replace(' ', '')
        if (orderstatus == "部成"):
            seatNo = DemoDb_SEAT.split(",")[1].split(":")[1].replace(' ', '')
        if (orderstatus == "已成"):
            seatNo = DemoDb_SEAT.split(",")[2].split(":")[1].replace(' ', '')

        market = "(" + ",".join(["\'%s\'" % item for item in market.split("|")]) + ")"
        sql = "select top 1 a.custid from secuid as a inner join fundinfo as b on a.custid=b.custid inner join custbaseinfo as c on a.custid=c.custid inner join customer as d on a.custid=d.custid where a.market in %s and a.status='0' and b.status='0' and (b.operway like '%%1%%' or b.operway='@') and b.fundlimit not like '%%[1|2]%%' and a.seculimit not like '%%[B|S]%%'and c.singleflag='%s' and a.seat='%s'  and d.status='0' and d.investortype='0' order by NEWID()" % (
        market, singleflag, seatNo)

        ret = conDB.sql_select(sql, 'JZJY')

        custid = ret[0][0]

        return custid

    def get_openfundcustid(self,tacode):
        """开放式基金- 转换/赎回 代码"""
        sql = "select top 1 custid from oftaaccinfo where tacode='%s' and taacc!='' and orgid= '1653'" % (tacode)
        ret = conDB.sql_select(sql,'JZJY')

        custid = ret[0][0]

        return custid


if __name__ == '__main__':
    ret = DBGetCustid().get_custid("1", "已报")
    # ret = DBGetCustid().get_fundcustid("0","已报")
    print(ret)
