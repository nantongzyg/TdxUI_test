# encoding: utf-8
# coding = gbk
from common.logger import logger
import datetime
from common.connectSqlServer import SqlServerDb

conDB = SqlServerDb()


class DBSRGetStkcode:

    def get_stkcode_sr(self, codetype, market, kindtype):
        """
         融资融券交易 获取证券代码 类型包括： 普通股票代码
        """
        # 导入系统时间
        today = datetime.datetime.now().strftime("%Y%m%d")

        codetype = str(codetype)  # 交易类别 ： "融资","融券","信用申购","担保品"
        market = str(market)
        kindtype = str(kindtype)  # 品种类别 ： 'A股','国债' ,'记账式国债','地方政府债','公募公司债''公开发行公司债',,'股票ETF','LOF','上证LOF','新股_A股','新股_创业板','新债_可转债','新债_可交换债','新股_科创板'

        # 股票品种信息列表【stktype,stklevel,trdid,stkstatus,limitpriceflag】
        stock = ['0', 'N', '0', 'N', '1']
        newstk = ['0', 'N', '7', 'F', '0']
        newKCBstk = ['W', 'N', '7', 'F', '0']
        CYBstock = ['R', 'N', '0', 'N', '1']
        newCYBstock = ['R', 'N', '7', 'F', '0']
        CYBCDRstock = ['X', 'N', '0', 'N', '1']
        newCYBCDRstock = ['X', 'N', '7', 'F', '0']
        CYBF5stock = ['R', 'N', '0', 'C,Y', '0']
        CYBCDRF5stock = ['X', 'N', '0', 'C,Y', '0']
        KCBStock = ['W', 'N', '0', 'N', '1']

        BJS_stock = ['J', 't', '0', 'N', '1']

        # LOF基金品种相应信息的列表[stktype,stklevel,trdid,stkstatus,gradefund,comrate]
        LOFlist = ['L', 'L', '0', 'N', '', '']
        SZLOFlist = ['o', 'N', '0', 'N', '', '']
        CWFJLOF = ['r', 'N', '0', 'N', '', '']
        DKFJLOF = ['s', 'N', '0', 'N', '', '']
        JCSSlist = ['u', 'L', '0', 'N', '', '']
        # LOF基金品种相应信息的列表[stktype,stklevel,trdid,stkstatus,codeseg] 上海lof
        SHLOFList = ['', 'N', '0', 'N', '501000-501999,502000-502999']
        # ETF基金品种相应信息的列表[stktype,stklevel,trdid,stkstatus]  ETF 黄金ETF 货币ETF
        DSCGPlist = ['E', '', '0', 'N']
        HJETFList = ['i', 'E', '0', 'N']
        HBETFList = ['h', 'E', '0', 'N']
        ZQETFList = ['g', 'E', '0', 'N']
        SZ_ZXB = ['', 'N', '0', 'N', '002000-002999,003000-003999,004000-004999']
        # 深圳债券品种相应信息的列表[stktype,stklevel,stkstatus,trdid,codeseg]
        GZlist = ['1', 'N', 'N', '0',
                  '010000-010999,100000-101599,101800-109999,106000-107999,101600-101649,101650-101699,101700-101799']
        # GMGSZlist = ['C', 'N', 'N', '0', '127000-155999']
        GMGSZlist = ['C', 'N', 'N', '0', '124000-124999,108000-108999']
        DFZlist = ['1', 'N', 'N', '0', '104001-105999,109000-109999']
        SZ_XZ_KJHGMZlist = ['t', 'N', 'N', '7', '120000-120999']
        SZ_XZ_KZZlist = ['8', 'N', 'N', '7', '123000-123999,127000-127999,128000-128999']
        SZ_KJHZList = ['t', 'N', 'N', '0', '120003-120004']
        SZ_KZHZQList = ['8', 'N', 'N', '0', '']
        SZ_ZCXJRZList = ['', 'N', 'N', '0', '108600-108999']
        SZ_ZFZCZQList = ['', 'N', 'N', '0', '111900-111999']
        # 上海债券品种相应信息的列表[stktype,stklevel,stkstatus,trdid,codeseg]
        JZSGZlist = ['1', 'N', 'N', '0', '010000-010999,019000-019999,020000-020999']
        DFZFZlist = ['1', 'N', 'N', '0', '130000-130999,140000-140999,147000-147999']
        GKFXGSZlist = ['C', 'N', 'N', '0', '104000-104999,122000-122499,124000-124999,127000-127999,136000-136999']
        SH_XZ_KJHGMZlist = ['t', 'N', 'F', '7', '132000-132999']
        SH_XZ_KZZlist = ['8', 'N', 'F', '7', '100000-100999,110000-110999,113000-113999']
        QYZList = ['2', 'N', 'N', '0', '']
        SWGZList = ['A', 'N', 'N', '0', '']
        SWQZList = ['B', 'N', 'N', '0', '']
        SMZList = ['e', 'N', 'N', '0', '']
        ZHZQ = ['8', 'N', 'N', '0', '110000-110999']
        KJHZ = ['t', 'N', 'N', '0', '']
        GKZList = ['1', 'N', 'N', '0', '018000-018999']
        XZ_KJHGMZlist = [SZ_XZ_KJHGMZlist, SH_XZ_KJHGMZlist][market == '1']
        XZ_KZZlist = [SZ_XZ_KZZlist, SH_XZ_KZZlist][market == '1']
        # 品种对应字典
        if market == '0' and kindtype == "可转换债":
            kindtype = '深圳可转换债'
        if market == '0' and kindtype == "可交换债":
            kindtype = '深圳可交换债'
        kind_dict = {
            'A股': stock,
            '新股_A股': newstk,
            '新股_科创板': newKCBstk,
            '科创板': KCBStock,
            'LOF': LOFlist,
            '上证LOF': SZLOFlist,
            '单市场股票ETF': DSCGPlist,
            '基础设施基金': JCSSlist,
            '国债': GZlist,
            '公司债': GMGSZlist,
            '地方债': DFZlist,
            '记账式国债': JZSGZlist,
            '公开发行公司债': GKFXGSZlist,
            '地方政府债': DFZFZlist,
            '新债_可交换公募债': XZ_KJHGMZlist,
            '新债_可转债': XZ_KZZlist,
            '创业板': CYBstock,
            '新股_创业板': newCYBstock,
            '创业板CDR': CYBCDRstock,
            '新股_创业板CDR': newCYBCDRstock,
            '创业板前五日': CYBF5stock,
            '创业板CDR前五日': CYBCDRF5stock,
            '黄金ETF': HJETFList,
            '货币ETF': HBETFList,
            '债券ETF': ZQETFList,
            '财务分级LOF母基金': CWFJLOF,
            '多空分级LOF': DKFJLOF,
            '企业债': QYZList,
            '实物国债': SWGZList,
            '实物企债': SWQZList,
            '私募债': SMZList,
            '可转换债': ZHZQ,
            '可交换债': KJHZ,
            '上海LOF': SHLOFList,
            '国开债': GKZList,
            '深圳可转换债': SZ_KZHZQList,
            '深圳可交换债': SZ_KJHZList,
            '政策性金融债': SZ_ZCXJRZList,
            '政府支持债券': SZ_ZFZCZQList,
            '中小板': SZ_ZXB,
            '京A': BJS_stock
        }
        ret = 0
        # 为品种赋值
        if kindtype == 'A股' or kindtype == '京A' or kindtype == '新股_A股' or kindtype == '新股_科创板' or kindtype == '科创板' or kindtype == '创业板' or kindtype == '新股_创业板' or kindtype == '创业板CDR' or kindtype == '新股_创业板CDR' or kindtype == '创业板前五日' or kindtype == '创业板CDR前五日':
            stktype, stklevel, trdid, stkstatus, limitpriceflag = kind_dict[kindtype]
        elif kindtype == 'LOF' or kindtype == '上证LOF' or kindtype == '财务分级LOF母基金' or kindtype == '多空分级LOF' or kindtype == '基础设施基金':
            stktype, stklevel, trdid, stkstatus, gradefund, comrate = kind_dict[kindtype]
        elif kindtype == '上海LOF' or kindtype == '中小板':
            stktype, stklevel, trdid, stkstatus, codeseg = kind_dict[kindtype]
        elif kindtype == '单市场股票ETF' or kindtype == '黄金ETF' or kindtype == '债券ETF' or kindtype == '货币ETF':
            stktype, stklevel, trdid, stkstatus = kind_dict[kindtype]
        elif '债' in kindtype:
            stktype, stklevel, stkstatus, trdid, codeseg = kind_dict[kindtype]
            logger.info("债券")
        else:
            raise ('不支持的品种类别: ' + kindtype)

        # 代码段处理函数
        def CodesegPick(codeseg):
            if codeseg == '': return codeseg
            strCode = ''
            codeFirst = codeseg.split(',')
            for i in range(len(codeFirst)):
                code = codeFirst[i].split('-')
                strCode = strCode + " a.stkcode between '{0}' and '{1}' ".format(code[0], code[1])
                if i < len(codeFirst) - 1:
                    strCode = strCode + ' or '
            strCode = ' and (' + strCode + ')'
            return strCode

        # 信用申购函数
        def GetNewStock(kindtype, market):
            # make the sql str
            # logger.info("*****信用申购*****")
            dict = {"a.market ": market, " a.stktype ": stktype, " a.trdid ": trdid, "b.stklevel ": stklevel,
                    "b.stkstatus ": stkstatus}
            result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
            tmpStr = " and ".join(result)

            if kindtype == '新股_A股' or kindtype == '新股_科创板' or kindtype == '新股_创业板' or kindtype == '新股_创业板CDR':
                logger.info("*****新股*****")
                sql = "select top 1 a.stkcode from stktrd as a inner join stock as b  on a.stkcode = b.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode where %s and a.stopflag='F' and c.jysstktype is not null order by NEWID()" % (
                    tmpStr)
                ret = conDB.sql_select(sql,'RZRQ')

                if ret.find("STKCODE") != -1:
                    stkcode = ret[0][0]
                else:
                    tmpSql = "select top 1 a.stkcode FROM stktrd as a inner join totalstkcodescale as d on a.stkcode=d.stkcode where stopflag='F' and stktype  = '%s' and a.market = '%s' and c.jysstktype is not null order by NEWID()" % (
                    stktype, market)
                    tmpValue =conDB.sql_select(tmpSql,'RZRQ')
                    tmpStkCode = tmpValue[0][0]
                    upSql = "update stktrd set trdid='%s' where stopflag='F' and stktype = '%s' and market = '%s' and stkcode='%s'" % (
                    trdid, stktype, market, tmpStkCode)
                    conDB.sql_dml(upSql,'RZRQ')
                    stkcode = tmpStkCode

            elif kindtype == '新债_可转债' or kindtype == '新债_可交换公募债':
                strCode = CodesegPick(codeseg)
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where %s and a.stopflag = 'F' %s and a.upddate = '%s' and a.intrdate = '%s' and c.jysstktype is not null order by NEWID()" % (
                tmpStr, strCode, today, today)
                ret = conDB.sql_select(sql,'RZRQ')
                if ret.find(str("STKCODE")) != -1:
                    stkcode = ret[0][0]

                else:
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype  inner join totalstkcodescale as d on a.stkcode=d.stkcode where a.market = '%s' and a.stktype = '%s' and b.stklevel = '%s' and b.stkstatus = '%s' and a.stopflag = 'F' and c.jysstktype is not null %s order by NEWID()" % (
                    market, stktype, stklevel, stkstatus, strCode)
                    ret = conDB.sql_select(sql,'RZRQ')

                    stkcode = ret[0][0]
                    sql = "update stktrd set trdid = '%s' where  market = '%s' and stkcode = '%s'" % (
                    trdid, market, stkcode)
                    conDB.sql_dml(sql, 'RZRQ')
            else:
                logger.info("*****没有符合的债券代码*****")

            return stkcode

        # 融资融券函数
        def GetRZRQstkcode(codetype, market, kindtype):
            if 'ETF' in kindtype:
                # sql语句中查询条件字符串的拼接
                tmpStrDict = {"b.market ": market, " c.stktype ": stktype,
                              "c.stklevel ": stklevel, "b.trdid": trdid, "c.stkstatus": stkstatus}
                result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                tmpStr = " and ".join(result)
                # logger.info("***tmpStr_ready*** " + tmpStr)
                if codetype == '融资':
                    creditfundctrl = '0'
                    sql = "select top 1 b.stkcode as STKCODE from stktrd as b inner join stock as c on b.stkcode = c.stkcode inner join credittargetstk as e on c.stkcode = e.stkcode  inner join totalstkcodescale as f on b.stkcode=f.stkcode inner join stkpositionstock as g on b.stkcode=g.stkcode  where %s and  b.stopflag='F' and b.upddate = '%s' and e.creditfundctrl = '%s'order by NEWID()" % (
                    tmpStr, today, creditfundctrl)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')
                elif codetype == '融券':
                    creditstkctrl = '0'
                    sql = "select top 1 b.stkcode as STKCODE from stktrd as b inner join stock as c on b.stkcode = c.stkcode inner join credittargetstk as e on c.stkcode = e.stkcode  inner join totalstkcodescale as f on b.stkcode=f.stkcode inner join stkpositionstock as g on b.stkcode=g.stkcode  where %s and  b.stopflag='F' and b.upddate = '%s' and e.creditstkctrl = '%s'order by NEWID()" % (
                    tmpStr, today, creditstkctrl)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')

            elif '债' in kindtype:
                strCode = CodesegPick(codeseg)
                # make the sql str
                dict = {"a.market ": market, " b.stktype ": stktype, " b.trdid ": trdid, "c.stklevel ": stklevel,
                        "c.stkstatus ": stkstatus}
                result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
                tmpStr = " and ".join(result)
                if codetype == '融资':
                    creditfundctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode inner join stkpositionstock as g on a.stkcode=g.stkcode where %s and a.creditfundctrl='%s' and b.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s')  and b.stopflag ='F' and b.upddate = '%s'  and c.stkright='N' and c.jysstktype is not null %s order by NEWID()" % (
                        tmpStr, creditfundctrl, market, today, strCode)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')
                elif codetype == '融券':
                    creditstkctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode inner join stkpositionstock as e on a.stkcode=e.stkcode where %s and  a.creditfundctrl='%s' and b.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s')  and b.stopflag ='F' and  b.upddate = '%s' and c.stkright='N' and c.jysstktype is not null %s order by NEWID()" % (
                        tmpStr, creditstkctrl, market, today, strCode)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')

            elif '股' in kindtype or kindtype == '京A' or kindtype == '创业板' or kindtype == '创业板CDR' or kindtype == '科创板' or kindtype == '创业板前五日' or kindtype == '创业板CDR前五日':
                # make the sql str
                dict = {"a.market ": market, " b.stktype ": stktype, " b.trdid ": trdid, "c.stklevel ": stklevel,
                        "b.limitpriceflag": limitpriceflag}
                result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
                tmpStr = " and ".join(result)
                if codetype == '融资':
                    creditfundctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode  inner join stkpositionstock as g on a.stkcode=g.stkcode where %s and a.creditfundctrl='%s' and b.stopflag ='F' and c.stkright='N' and b.upddate = '%s' and charindex(c.stkstatus,'%s')>0 and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, creditfundctrl, today, stkstatus)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')
                elif codetype == '融券':
                    creditstkctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode inner join stkpositionstock as e on a.stkcode=e.stkcode  inner join stkpositionstock as g on a.stkcode=g.stkcode where %s and  a.creditstkctrl='%s' and b.stopflag ='F' and c.stkright='N' and b.upddate = '%s' and charindex(c.stkstatus,'%s')>0 and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, creditstkctrl, today, stkstatus)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')
            elif kindtype == '中小板':
                # make the sql str
                strCode = CodesegPick(codeseg)
                dict = {"b.market ": market, " b.stktype ": stktype, " b.trdid ": trdid, "c.stklevel ": stklevel,
                        "c.stkstatus": stkstatus}
                result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
                tmpStr = " and ".join(result)
                if codetype == '融资':
                    # logger.info("*****%s融资*****" % kindtype)
                    creditfundctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode inner join stkpositionstock as g on a.stkcode=g.stkcode  where %s and a.creditfundctrl='%s' and b.stopflag ='F' and c.stkright='N' and b.upddate = '%s' %s and charindex(c.stkstatus,'%s')>0  and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, creditfundctrl, today, strCode, stkstatus)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')
                elif codetype == '融券':
                    # logger.info("*****%s融券*****" % kindtype)
                    creditstkctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on a.stkcode=d.stkcode  inner join stkpositionstock as e on a.stkcode=e.stkcode inner join stkpositionstock as g on b.stkcode=g.stkcode  where %s and  a.creditfundctrl='%s' and b.stopflag ='F' and c.stkright='N' and b.upddate = '%s' and charindex(c.stkstatus,'%s')>0 and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, creditstkctrl, today, stkstatus)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')

            elif 'LOF' in kindtype:
                # sql语句中查询条件字符串的拼接
                logger.info("*****%s双融LOF*****" % kindtype)

                # 业务逻辑处理
                if codetype == '融资':
                    if kindtype == '上海LOF':
                        strCode = CodesegPick(codeseg)
                        tmpStrDict = {"b.market ": market, " c.stktype ": stktype, "c.stklevel ": stklevel,
                                      "b.trdid": trdid, "c.stkstatus": stkstatus}
                        result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                        tmpStr = " and ".join(result)
                        # logger.info("***tmpStr_ready*** " + tmpStr)
                        creditfundctrl = '0'
                        sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join loftrd as d on a.stkcode=d.stkcode  inner join totalstkcodescale as e on a.stkcode=e.stkcode inner join stkpositionstock as g on b.stkcode=g.stkcode where %s and a.creditfundctrl='%s' and b.stopflag ='F' and c.stkright='N' and d.tradestate = '1' and b.upddate = '%s' and c.jysstktype is not null order by NEWID()" % (
                            tmpStr, creditfundctrl, today)
                        print(sql)
                        ret = conDB.sql_select(sql,'RZRQ')
                    else:
                        tmpStrDict = {"b.market ": market, " c.stktype ": stktype, "d.gradefund ": gradefund,
                                      "d.comrate ": comrate,
                                      "c.stklevel ": stklevel, "b.trdid": trdid, "c.stkstatus": stkstatus}
                        result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                        tmpStr = " and ".join(result)
                        # logger.info("***tmpStr_ready*** " + tmpStr)
                        creditfundctrl = '0'
                        sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join loftrd as d on a.stkcode=d.stkcode  inner join totalstkcodescale as e on a.stkcode=e.stkcode inner join stkpositionstock as g on b.stkcode=g.stkcode  where %s and a.creditfundctrl='%s' and b.stopflag ='F' and c.stkright='N' and d.tradestate = '1' and b.upddate = '%s' and c.jysstktype is not null order by NEWID()" % (
                            tmpStr, creditfundctrl, today)
                        print(sql)
                        ret = conDB.sql_select(sql,'RZRQ')
                elif codetype == '融券':
                    # logger.info("*****%s融券*****" % kindtype)
                    tmpStrDict = {"b.market ": market, " c.stktype ": stktype, "d.gradefund ": gradefund,
                                  "d.comrate ": comrate,
                                  "c.stklevel ": stklevel, "b.trdid": trdid, "c.stkstatus": stkstatus}
                    result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                    tmpStr = " and ".join(result)
                    # logger.info("***tmpStr_ready*** " + tmpStr)
                    creditstkctrl = '0'
                    sql = "select top 1 a.stkcode as STKCODE from credittargetstk as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join loftrd as d on a.stkcode=d.stkcode  inner join totalstkcodescale as e on a.stkcode=e.stkcode inner join stkpositionstock as g on b.stkcode=g.stkcode  where %s and  a.creditfundctrl='%s' and b.stopflag ='F' and c.stkright='N' and d.tradestate = '1' and b.upddate = '%s' and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, creditstkctrl, today)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')

            else:
                raise ("错误的品种类别")
            stkcode = ret[0][0]
            return stkcode

        # 担保品函数
        def GetCollateralCode(kindtype, market):
            try:

                if 'ETF' in kindtype:
                    # sql语句中查询条件字符串的拼接
                    tmpStrDict = {"b.market ": market, " c.stktype ": stktype,
                                  "c.stklevel ": stklevel, "b.trdid": trdid, "c.stkstatus": stkstatus}
                    result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                    tmpStr = " and ".join(result)

                    sql = "select top 1 b.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode  inner join totalstkcodescale as d on b.stkcode=d.stkcode where %s and b.stopflag ='F' and b.limitpriceflag='1' and c.stkright='N' and b.totalqty > 0 and b.cirqty >0  and b.upddate = '%s'" % (
                    tmpStr, today)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')

                elif '债' in kindtype:
                    strCode = CodesegPick(codeseg)
                    # make the sql str
                    dict = {"b.market ": market, " b.stktype ": stktype, " b.trdid ": trdid, "c.stklevel ": stklevel,
                            "c.stkstatus ": stkstatus}
                    result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
                    tmpStr = " and ".join(result)

                    sql = "select top 1 a.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join secubond as d on a.stkcode=d.stkcode inner join creditmarketpledgestkrate as e on a.stkcode=e.stkcode  inner join totalstkcodescale as f on a.stkcode=f.stkcode where %s and  a.market='%s' and b.stopflag ='F' and b.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and  b.totalqty > 0 and b.cirqty >0 and d.proprietyflag = '0' and c.stkright='N' and e.stkcode is not NULL and c.jysstktype is not null %s order by NEWID()" % (
                    tmpStr, market, market, strCode)
                    ret = conDB.sql_select(sql,'RZRQ')
                    print(sql)
                    if ret[0][0]=='':
                        sql = "select top 1 a.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join creditmarketpledgestkrate as e on a.stkcode=e.stkcode  inner join totalstkcodescale as f on a.stkcode=f.stkcode where %s and b.stopflag ='F' and b.stkcode in(select stkcode from  secubond where proprietyflag!='2'  and market='%s')  and  b.totalqty > 0 and b.cirqty >0 and c.stkright='N' and e.stkcode is not NULL and c.jysstktype is not null %s order by NEWID()" % (
                        tmpStr, market, strCode)
                        kindtype.select = conDB.sql_select(sql, 'RZRQ')
                        ret = kindtype.select
                        print(sql)
                    stkcode = ret[0][0]

                elif '股' in kindtype or kindtype == '京A' or kindtype == '创业板' or kindtype == '科创板' or kindtype == '创业板CDR' or kindtype == '创业板前五日' or kindtype == '创业板CDR前五日':
                    # make the sql str
                    dict = {"a.market ": market, " b.stktype ": stktype, " b.trdid ": trdid, "c.stklevel ": stklevel,
                            "b.limitpriceflag": limitpriceflag}
                    result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
                    tmpStr = " and ".join(result)

                    sql = "select top 1 a.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join totalstkcodescale as d on a.stkcode=d.stkcode where %s and b.stopflag ='F' and c.stkright='N' and b.totalqty > 0 and b.cirqty >0 and charindex(c.stkstatus,'%s')>0 and c.jysstktype is not null order by NEWID()" % (
                    tmpStr, stkstatus)
                    print(sql)
                    ret = conDB.sql_select(sql,'RZRQ')

                elif kindtype == '中小板':
                    # logger.info("*****%s*****" % kindtype)
                    # make the sql str
                    strCode = CodesegPick(codeseg)
                    dict = {"b.market ": market, " b.stktype ": stktype, " b.trdid ": trdid, "c.stklevel ": stklevel,
                            "c.stkstatus": stkstatus}
                    result = ["%s='%s'" % (key, dict[key]) for key in dict if dict[key] != '']
                    tmpStr = " and ".join(result)

                    sql = "select top 1 a.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join totalstkcodescale as d on a.stkcode=d.stkcode where %s and b.stopflag ='F' and c.stkright='N' and b.totalqty > 0 and b.cirqty >0  %s and charindex(c.stkstatus,'%s')>0 and c.jysstktype is not null order by NEWID()" % (
                    tmpStr, strCode, stkstatus)
                    ret = conDB.sql_select(sql,'RZRQ')
                    print(sql)

                elif 'LOF' in kindtype or kindtype == '基础设施基金':
                    # sql语句中查询条件字符串的拼接
                    if kindtype == '上海LOF':
                        # sql语句中查询条件字符串的拼接
                        strCode = CodesegPick(codeseg)
                        tmpStrDict = {"b.market ": market, " c.stktype ": stktype, "c.stklevel ": stklevel,
                                      "b.trdid": trdid, "c.stkstatus": stkstatus}
                        result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                        tmpStr = " and ".join(result)
                        # logger.info("***tmpStr_ready*** " + tmpStr)

                        sql = "select top 1 a.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode where %s and b.stopflag ='F' and c.stkright='N' and b.totalqty > 0 and b.cirqty >0  %s and b.upddate = '%s' and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, strCode, today)
                        print(sql)
                        ret = conDB.sql_select(sql,'RZRQ')
                    else:
                        # logger.info("*****%s细化LOF品种*****" % kindtype)
                        tmpStrDict = {"b.market ": market, " c.stktype ": stktype, "d.gradefund ": gradefund,
                                      "d.comrate ": comrate,
                                      "c.stklevel ": stklevel, "b.trdid": trdid, "c.stkstatus": stkstatus}
                        result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
                        tmpStr = " and ".join(result)
                        logger.info("***tmpStr_ready*** " + tmpStr)

                        sql = "select top 1 a.stkcode as STKCODE from creditpledgestkrate as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode=c.stkcode inner join totalstkcodescale as d on a.stkcode=d.stkcode where %s and b.stopflag ='F' and c.stkright='N' and b.totalqty > 0 and b.cirqty >0  and b.upddate = '%s' and c.jysstktype is not null order by NEWID()" % (
                        tmpStr, today)
                        print(sql)

                        ret = conDB.sql_select(sql,'RZRQ')
                stkcode = ret[0][0]
            except:
                raise ("没有此类型债券代码：<NG>")

            # logger.info("证券代码为 " + stkcode)
            return stkcode

        # 跟据入参的不同决定调用的函数
        codetypedict = {
            '信用申购': "GetNewStock(kindtype, market)",
            '融资': "GetRZRQstkcode(codetype, market,kindtype)",
            '融券': "GetRZRQstkcode(codetype, market,kindtype)",
            '担保品': "GetCollateralCode(kindtype,market)"
        }
        result = codetypedict[codetype]
        result = eval(result)
        # logger.info("最终的证券代码为: %s" % str(result))

        sql = "update stktrd set cancelflag = '1' where stkcode = '%s' and market = '%s'" % (result, market)
        conDB.sql_dml(sql, 'RZRQ')

        stkcode = result.replace(' ', '')

        return stkcode



if __name__ == '__main__':
    # stk = DBGetStkcode.get_bondstkcode('','1','可转换债')
    # stk = DBGetStkcode.get_fundstkcode('','','0','基础设施基金')
    # stk = DBGetStkcode.get_gzstkcode('','7','2')
    # stk = DBGetStkcode.get_ggtstkcode('','S')
    # stk = DBGetStkcode.get_stkcode('','','0', '逆回购债券')
    stk = DBSRGetStkcode.get_stkcode_sr('','融资','B','京A')
    print('db查询到的 stkcode : ', stk)
