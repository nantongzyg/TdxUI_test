# encoding: utf-8
# coding = gbk
from common.logger import logger
import datetime
from common.connectSqlServer import SqlServerDb

import config.dateDcit as gb

conDB = SqlServerDb()


class DBGetStkcode:

    def get_stkcode(self, codetype, market, kindtype):
        """
         集中交易 获取证券代码 类型包括： 普通股票代码
        """
        # 导入系统时间
        upddate = datetime.datetime.now().strftime("%Y%m%d")
        # logger.info("upddate is =" + upddate)
        today = datetime.datetime.now().strftime("%Y%m%d")
        codetype = str(codetype)  # 交易类别 ： "","新股申购","增发","配股"
        market = str(market)
        kindtype = str(kindtype)  # 品种类别 ： 'A股','B股' ,'沪港通','新股','创业板','创业板CDR','科创板'

        # 股票品种信息列表【stktype,stklevel,trdid】
        stock = ['0', 'N', '0']
        newstk = ['0', 'N', '7']
        gemstk = ['R', 'N', '0']
        gemcdr = ['X', 'N', '0']
        kcbstk = ['W', 'N', '0']

        # 京A
        # jastock = ['J', 't', '0']
        jastock = ['J', 't', '0']

        # 基金品种信息列表【stktype,stklevel,trdid】
        hjetfstk = ['i','N','0']
        dscetfstk = ['E', 'E', '0']
        zqetfstk = ['g', 'N', '0']
        hbetfstk = ['h', 'N', '0']
        cwfjlofstk = ['r', 'N', '0']
        szlofstk = ['o', 'N', '0']
        jcssjjstk = ['u', 'N', '0']

        # 债券品种信息列表【stktype,stklevel,trdid】
        gz = ['1', 'N', '0']
        kjhz = ['t', 'N', '0']
        kzhz = ['8', 'N', '0']
        qyz = ['2', 'N', '0']
        gsz = ['C', 'N', '0']
        nhg = ['G','N','0']

        # 增发 配股股票品种信息列表[stktype,stklevel,trdid,codeseg]
        SHPG = ['0', 'N', '1', '700000-700999,760000-760999,702000-702999,762000-762999,704000-704999,764000-764999,742000-764999,753000-753999']
        SZPG = ['0', 'N', '1', '080000-089999']
        SHLGD = ['0', 'N', '3', '700000-700999, 760000-760999']
        SHGZTZZ = ['0', 'N', '3', '730000-730999, 780000-780999']
        SZZF = ['0', 'N', '3', '070000-079999']

        # 股票品种信息获取
        if codetype == '配股' and kindtype == '':
            if market in ('1', '3'):
                stktype, stklevel, trdid, codeseg = SHPG
            else:
                stktype, stklevel, trdid, codeseg = SZPG
        elif codetype == '增发' and kindtype == '老股东':
            if market in ('1', '3'):
                stktype, stklevel, trdid, codeseg = SHLGD
            else:
                stktype, stklevel, trdid, codeseg = SZZF
        elif codetype == '增发' and kindtype == '公众投资者':
            if market in ('1', '3'):
                stktype, stklevel, trdid, codeseg = SHGZTZZ
            else:
                stktype, stklevel, trdid, codeseg = SZZF
        elif codetype == '增发' and kindtype == '':
            stktype, stklevel, trdid, codeseg = SZZF
        else:
            stockdict = {'A股': stock, 'B股': stock, '港股通': stock, '新股': newstk, '创业板': gemstk, '创业板CDR': gemcdr,
                         '科创板': kcbstk,'黄金ETF':hjetfstk, '单市场股票ETF':dscetfstk,'债券ETF':zqetfstk,'货币ETF':hbetfstk,
                         '财务分级LOF母基金':cwfjlofstk,'上证LOF':szlofstk,'基础设施基金':jcssjjstk,'国债':gz,'可交换债':kjhz,
                        '可转换债':kzhz, '企业债':qyz,'公司债':gsz,'逆回购债券':nhg, '京A': jastock }
            stktype, stklevel, trdid = stockdict[kindtype]

        # 某些特许情况的赋值
        if codetype == '要约收购' and market == '1':
            stktype = 'Y'

        # 查询条件字符串拼接
        # logger.info("*****make the sql str*****")
        strdict = {"a.market ": market, " a.stktype ": stktype, " a.trdid ": trdid, "b.stklevel ": stklevel}
        result = ["%s='%s'" % (key, strdict[key]) for key in strdict if strdict[key] != '']
        tmpStr = " and ".join(result)
        # logger.info("***tmpStr_ready*** " + tmpStr)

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

        # 业务逻辑处理
        if codetype == '' or codetype == '新股申购':
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s and a.maxrisevalue <99999 and a.stopflag = 'F' and a.upddate = %s and b.jysstktype is not NULL order by NEWID()" % (
                tmpStr, today)
            print(sql)
            if kindtype == '港股通':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype inner join hgt_stktrdstatus as c on b.stkcode = c.stkcode  and c.market=b.market where %s and a.stopflag = 'F' order by NEWID()" % tmpStr
            ret = conDB.sql_select(sql, 'JZJY')[0][0]

            if codetype == '新股申购':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s" \
                      " and a.stopflag = 'T'    order by NEWID()" % (tmpStr)
                stkcode = conDB.sql_select(sql, 'JZJY')[0][0]
                #sql = "update stktrd set stopflag = 'F' where stkcode = '{0}'".format(stkcode)
                #ret = conDB.sql_dml(sql, 'JZJY')

            else:
                stkcode = ret

        elif codetype == '增发' or codetype == '配股':
            strCode = CodesegPick(codeseg)
            # logger.info("*****start*****")
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  %s and a.stopflag = 'F' and a.fixprice <> 0 order by NEWID()" % (
                tmpStr, strCode)
            ret = conDB.sql_select(sql, 'JZJY')[0][0]
            # logger.info("*****start*****" + sql)
            if ret == 'RspMsg=查询成功;RC=0':
                if codetype == '增发' and market == '0':
                    sql = "select top 1 stkcode as STKCODE from stktrd where stkcode like '07%' and market ='0' "
                    ret = conDB.sql_select(sql, 'JZJY')[0][0]
                    stkcode = ret
                    #sql = "update stktrd set trdid = '3' ,stktype = '0', stopflag = 'F', upddate = '{0}' where stkcode = '{1}'".format(upddate, stkcode)
                    #ret = conDB.sql_dml(sql, 'JZJY')
                    #stkcode = ret
                    sql = "update stock set stktype = '0' where stkcode = '{0}'".format(stkcode)
                    ret = conDB.sql_dml(sql, 'JZJY')
                    stkcode = ret
                else:
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  %s and a.stopflag = 'F' order by NEWID()" % (
                        tmpStr, strCode)
                    ret = conDB.sql_select(sql, 'JZJY')[0][0]
                    stkcode = ret
                    #sql = "update stktrd set fixprice = '1.0' where stkcode = '{0}'".format(stkcode)
                    #ret = conDB.sql_dml(sql, 'JZJY')
                    #stkcode = ret

            else:
                stkcode = ret
        elif codetype == '要约收购' and (market == '3' or market == '1'):
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s and a.stopflag = 'F' order by NEWID()" % tmpStr
            ret = conDB.sql_select(sql, 'JZJY')[0][0]
            stkcode = ret

        else:
            raise Exception('交易类别错误，当前交易类别为"{0}"'.format(codetype))
        # logger.info('db查询到的 stkcode : ' + stkcode)
        stkcode =stkcode.replace(' ','')
        return stkcode

    def get_stkcodeB(self, codetype, market, kindtype):
        """
         集中交易 获取证券代码 类型包括： 普通股票代码
        """
        # 导入系统时间
        upddate = datetime.datetime.now().strftime("%Y%m%d")
        # logger.info("upddate is =" + upddate)
        today = datetime.datetime.now().strftime("%Y%m%d")
        codetype = str(codetype)  # 交易类别 ： "","新股申购","增发","配股"
        market = str(market)
        kindtype = str(kindtype)  # 品种类别 ： 'A股','B股' ,'沪港通','新股','创业板','创业板CDR','科创板'

        # 股票品种信息列表【stktype,stklevel,trdid】
        stock = ['0', 'N', '0']
        newstk = ['0', 'N', '7']
        gemstk = ['R', 'N', '0']
        gemcdr = ['X', 'N', '0']
        kcbstk = ['W', 'N', '0']

        # 京A
        # jastock = ['J', 't', '0']
        jastock = ['J', 't', '0']

        # 基金品种信息列表【stktype,stklevel,trdid】
        hjetfstk = ['i','N','0']
        dscetfstk = ['E', 'E', '0']
        zqetfstk = ['g', 'N', '0']
        hbetfstk = ['h', 'N', '0']
        cwfjlofstk = ['r', 'N', '0']
        szlofstk = ['o', 'N', '0']
        jcssjjstk = ['u', 'N', '0']

        # 债券品种信息列表【stktype,stklevel,trdid】
        gz = ['1', 'N', '0']
        kjhz = ['t', 'N', '0']
        kzhz = ['8', 'N', '0']
        qyz = ['2', 'N', '0']
        gsz = ['C', 'N', '0']
        nhg = ['G','N','0']

        # 增发 配股股票品种信息列表[stktype,stklevel,trdid,codeseg]
        SHPG = ['0', 'N', '1', '700000-700999,760000-760999,702000-702999,762000-762999,704000-704999,764000-764999,742000-764999,753000-753999']
        SZPG = ['0', 'N', '1', '080000-089999']
        SHLGD = ['0', 'N', '3', '700000-700999, 760000-760999']
        SHGZTZZ = ['0', 'N', '3', '730000-730999, 780000-780999']
        SZZF = ['0', 'N', '3', '070000-079999']

        # 股票品种信息获取
        if codetype == '配股' and kindtype == '':
            if market in ('1', '3'):
                stktype, stklevel, trdid, codeseg = SHPG
            else:
                stktype, stklevel, trdid, codeseg = SZPG
        elif codetype == '增发' and kindtype == '老股东':
            if market in ('1', '3'):
                stktype, stklevel, trdid, codeseg = SHLGD
            else:
                stktype, stklevel, trdid, codeseg = SZZF
        elif codetype == '增发' and kindtype == '公众投资者':
            if market in ('1', '3'):
                stktype, stklevel, trdid, codeseg = SHGZTZZ
            else:
                stktype, stklevel, trdid, codeseg = SZZF
        elif codetype == '增发' and kindtype == '':
            stktype, stklevel, trdid, codeseg = SZZF
        else:
            stockdict = {'A股': stock, 'B股': stock, '港股通': stock, '新股': newstk, '创业板': gemstk, '创业板CDR': gemcdr,
                         '科创板': kcbstk,'黄金ETF':hjetfstk, '单市场股票ETF':dscetfstk,'债券ETF':zqetfstk,'货币ETF':hbetfstk,
                         '财务分级LOF母基金':cwfjlofstk,'上证LOF':szlofstk,'基础设施基金':jcssjjstk,'国债':gz,'可交换债':kjhz,
                        '可转换债':kzhz, '企业债':qyz,'公司债':gsz,'逆回购债券':nhg, '京A': jastock }
            stktype, stklevel, trdid = stockdict[kindtype]

        # 某些特许情况的赋值
        if codetype == '要约收购' and market == '1':
            stktype = 'Y'

        # 查询条件字符串拼接
        # logger.info("*****make the sql str*****")
        strdict = {"a.market ": market, " a.stktype ": stktype, " a.trdid ": trdid, "b.stklevel ": stklevel}
        result = ["%s='%s'" % (key, strdict[key]) for key in strdict if strdict[key] != '']
        tmpStr = " and ".join(result)
        # logger.info("***tmpStr_ready*** " + tmpStr)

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

        # 业务逻辑处理
        if codetype == '' or codetype == '新股申购':
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s and a.maxrisevalue <99999 and a.stopflag = 'F' and a.upddate = %s order by NEWID()" % (
                tmpStr, today)
            print(sql)
            if kindtype == '港股通':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype inner join hgt_stktrdstatus as c on b.stkcode = c.stkcode  and c.market=b.market where %s and a.stopflag = 'F' order by NEWID()" % tmpStr
            ret = conDB.sql_select(sql, 'JZJYB')[0][0]

            if codetype == '新股申购':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s" \
                      " and a.stopflag = 'T'    order by NEWID()" % (tmpStr)
                stkcode = conDB.sql_select(sql, 'JZJYB')[0][0]
                #sql = "update stktrd set stopflag = 'F' where stkcode = '{0}'".format(stkcode)
                #ret = conDB.sql_dml(sql, 'JZJY')

            else:
                stkcode = ret

        elif codetype == '增发' or codetype == '配股':
            strCode = CodesegPick(codeseg)
            # logger.info("*****start*****")
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  %s and a.stopflag = 'F' and a.fixprice <> 0 order by NEWID()" % (
                tmpStr, strCode)
            ret = conDB.sql_select(sql, 'JZJYB')[0][0]
            # logger.info("*****start*****" + sql)
            if ret == 'RspMsg=查询成功;RC=0':
                if codetype == '增发' and market == '0':
                    sql = "select top 1 stkcode as STKCODE from stktrd where stkcode like '07%' and market ='0' "
                    ret = conDB.sql_select(sql, 'JZJYB')[0][0]
                    stkcode = ret
                    #sql = "update stktrd set trdid = '3' ,stktype = '0', stopflag = 'F', upddate = '{0}' where stkcode = '{1}'".format(upddate, stkcode)
                    #ret = conDB.sql_dml(sql, 'JZJY')
                    #stkcode = ret
                    sql = "update stock set stktype = '0' where stkcode = '{0}'".format(stkcode)
                    ret = conDB.sql_dml(sql, 'JZJYB')
                    stkcode = ret
                else:
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  %s and a.stopflag = 'F' order by NEWID()" % (
                        tmpStr, strCode)
                    ret = conDB.sql_select(sql, 'JZJYB')[0][0]
                    stkcode = ret
                    #sql = "update stktrd set fixprice = '1.0' where stkcode = '{0}'".format(stkcode)
                    #ret = conDB.sql_dml(sql, 'JZJY')
                    #stkcode = ret

            else:
                stkcode = ret
        elif codetype == '要约收购' and (market == '3' or market == '1'):
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s and a.stopflag = 'F' order by NEWID()" % tmpStr
            ret = conDB.sql_select(sql, 'JZJYB')[0][0]
            stkcode = ret

        else:
            raise Exception('交易类别错误，当前交易类别为"{0}"'.format(codetype))
        # logger.info('db查询到的 stkcode : ' + stkcode)
        stkcode =stkcode.replace(' ','')
        return stkcode


    def get_fundstkcode(self, codetype, market, kindtype):
        """
         集中交易 获取证券代码 类型包括： 基金代码
        """
        # 导入系统时间
        today = datetime.datetime.now().strftime("%Y%m%d")
        # logger.info("today is =" + today)

        codetype = str(codetype).strip()  # "申购","二级申购","赎回","二级赎回","","认购","质押"
        market = str(market).strip()
        kindtype = str(kindtype).strip()  # LOF,分级母基金,分级子基金,封闭式基金,单市场股票ETF,单市场实物债券ETF,单市场现金债券ETF,跨市场股票ETF,跨境ETF,黄金ETF,货币ETF

        # LOF基金品种相应信息的列表[stktype,stklevel,trdid,gradefund,comrate]
        LOFlist = ['L', 'L', '0', '0', '']
        SZLOFlist = ['o', 'N', '0', '0', '']
        SHFJMlist = ['r', '', '0', '1', '2']
        SZFJMlist = ['L', 'L', '0', '', '']
        FJZlist = ['L', '', '0', '1', '0']
        SHFJZlist = ['', '', '0', '1', '0']
        FBSlist = ['5', 'N', '0', '', '']
        QYXKFSJJlist = ['L', 'N', '0', '0', '0']
        GPSSKFJJlist = ['L', 'F', '0', '0', '0']

        # ETF基金品种相应信息的列表[stktype,stklevel,trdid,etftype,etfprop]
        DSCGPlist = ['E', '', '0', '1', '1']
        SZ_DSCSWZQlist = ['g', '', '0', '1', '2']
        SH_DSCSWZQlist = ['g', '', '0', '1', '2']
        DSCXJZQlist = ['', '', '0', '1', '6']
        KSCGPlist = ['E', '', '0', '3', '1']
        KJlist = ['E', '', '0', '2', '']
        SZ_HJlist = ['i', 'E', '0', '', '4']
        SH_HJlist = ['i', '', '0', '', '4']
        HBlist = ['h', '', '0', '', '3']
        SZ_HBlist = ['h', '', '0', '', '3']
        JCSSJJlist = ['u', 'N', '0', '', '']
        JCSSJJlist_sz = ['u', 'L', '0', '', '']

        # 基金品种对应字典
        SZ_Fund_dict = {'LOF': LOFlist, '财务分级LOF母基金': SZFJMlist, '分级子基金': FJZlist, '封闭式基金': FBSlist, '单市场股票ETF': DSCGPlist,
                        '债券ETF': SZ_DSCSWZQlist, '单市场现金债券ETF': DSCXJZQlist, '跨市场股票ETF': KSCGPlist, '跨境ETF': KJlist,
                        '黄金ETF': SZ_HJlist, '货币ETF': SZ_HBlist, "挂牌申赎开放基金": GPSSKFJJlist,'基础设施基金':JCSSJJlist_sz}
        SH_Fund_dict = {'LOF': SZLOFlist, '上证LOF': SZLOFlist, '财务分级LOF母基金': SHFJMlist, '分级子基金': SHFJZlist, '封闭式基金': FBSlist,
                        '单市场股票ETF': DSCGPlist, '债券ETF': SH_DSCSWZQlist, '单市场现金债券ETF': DSCXJZQlist,
                        '跨市场股票ETF': KSCGPlist,'跨境ETF': KJlist, '黄金ETF': SH_HJlist, '货币ETF': HBlist, "契约型开放式基金": QYXKFSJJlist,'基础设施基金':JCSSJJlist}

        # 上海基金认购基金品种相应信息的列表[stktype,stklevel,trdid,gradefund,comrate]
        SHRG_LOFlist = ['o', '', '', '0', '']
        SHRG_FJMJJlist = ['r', '', '', '1', '']
        SHRG_FBSlist = ['L', 'N', 'D', '', '']
        SHRG_QYXKFSJJlist = ['L', 'N', 'D', '', '0']

        # 深圳基金认购基金品种相应信息的列表[stktype,stklevel,trdid,gradefund,comrate]
        SZRG_LOFlist = ['L', 'L', '0', '', '']
        SZRG_FJMJJlist = ['L', '', '0', '', '']
        SZRG_FBSlist = ['5', 'N', '0', '', '']
        SZRG_GPSSKFJJlist = ['L', 'F', '0', '', '0']

        # 基金认购基金品种对应字典
        SHRG_Fund_dict = {'LOF': SHRG_LOFlist, '分级母基金': SHRG_FJMJJlist, '封闭式基金': SHRG_FBSlist,
                          '契约型开放式基金': SHRG_QYXKFSJJlist}
        SZRG_Fund_dict = {'LOF': SZRG_LOFlist, '分级母基金': SZRG_FJMJJlist, '封闭式基金': SZRG_FBSlist,
                          '挂牌申赎开放基金': SZRG_GPSSKFJJlist}

        # 代码段处理函数
        def CodesegPick(codeseg):
            if codeseg == '': return codeseg
            strCode = ''
            codeFirst = codeseg.split(',')
            for i in range(len(codeFirst)):
                code = codeFirst[i].split('-')
                strCode = strCode + " b.stkcode between '{0}' and '{1}' ".format(code[0], code[1])
                if i < len(codeFirst) - 1:
                    strCode = strCode + ' or '
            strCode = ' and (' + strCode + ')'
            return strCode

        # ETF 处理函数
        def getETFcode(kindtype, market, codetype):
            logger.info("***This is getETFcode function***")
            stktype, stklevel, trdid, etftype, etfprop = [SH_Fund_dict.get(kindtype, []), SZ_Fund_dict.get(kindtype, [])][ market == '0']
            if codetype == '认购': trdid = 'B'  # 如果是基金认购业务，需要修改 trdid

            # 对交易类型的定义
            codetypeDict = {"申购": "'1','2'", "二级申购": "'1','2'", "赎回": "'1','3'", "二级赎回": "'1','3'", "": "'1','4'",
                            "认购": "'1','4'", "质押": "'1','5'"}
            # logger.info("***tradetype_ready*** ")

            # sql语句中查询条件字符串的拼接
            tmpStrDict = {"a.market ": market, " c.stktype ": stktype, "a.etftype ": etftype, "a.etfprop ": etfprop,
                          "c.stklevel ": stklevel, "b.trdid": trdid}
            result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
            tmpStr = " and ".join(result)
            # logger.info("***tmpStr_ready*** " + tmpStr)

            # 业务逻辑处理
            val = codetypeDict.get(codetype, None)
            if val == "'1','2'" or val == "'1','3'":
                sql = "select top 1 etfcode1 from etfbaseinfo as a inner join stktrd as b on a.ofcode=b.stkcode inner join stock as c on a.ofcode=c.stkcode inner join etfcomponentinfo as d on a.ofcode=d.ofcode where a.tradestate in (%s) and %s and b.stopflag='F' and d.stkmarket in ('0','1')  and c.jysstktype is not NULL  order by NEWID()" % (
                    codetypeDict[codetype], tmpStr)
                # logger.info("***sql ready*** " + sql)
                ret = conDB.sql_select(sql,'JZJY')
                etfcode1 = ret[0][0]
            elif val == "'1','4'":
                sql = "select top 1 b.stkcode as ETFCODE1 from stktrd as b inner join stock as c on b.stkcode = c.stkcode inner join etfbaseinfo as a on b.stkcode = a.etfcode0 where  %s and b.stopflag = 'F' and b.upddate = %s and c.jysstktype is not NULL  order by NEWID();" % (
                    tmpStr, today)
                logger.info("***sql ready*** 认购" + sql)
                ret = conDB.sql_select(sql,'JZJY')
                print(ret)
                if isinstance(ret, list) and ret:
                    etfcode1 = ret[0][0]
                else:
                    tmpStr = tmpStr.replace("b.trdid='B'", "b.trdid in ('0', 'B')")
                    sql = "select top 1 b.stkcode as ETFCODE1 from stktrd as b inner join stock as c on b.stkcode = c.stkcode inner join etfbaseinfo as a on b.stkcode = a.etfcode0 where  %s and b.stopflag = 'F' and b.upddate = %s and c.jysstktype is not NULL  order by NEWID();" % (
                        tmpStr, today)
                    # logger.info("***sql ready*** " + sql)
                    ret = conDB.sql_select(sql, 'JZJY')
                    etfcode1 = ret[0][0]
                    ETFStkcode = etfcode1
                    #sql = "update stktrd set trdid = 'B' where stkcode = '{0}'".format(ETFStkcode)
                    # logger.info("***sql ready*** " + sql)
                    conDB.sql_dml(sql, 'JZJY')
            elif val == "'1','5'":
                sql = "select top 1 b.stkcode as ETFCODE1 from stktrd as b inner join stock as c on b.stkcode = c.stkcode inner join etfbaseinfo as a on b.stkcode = a.etfcode0 inner join stk_exchrate as d on d.stkcode = a.etfcode0 where  %s  and d.exchrate != 0 and b.stopflag = 'F' and b.upddate = %s order by NEWID()" % (
                    tmpStr, today)
                # logger.info("***sql ready*** " + sql)
                ret = conDB.sql_select(sql, 'JZJY')
                etfcode1 = ret[0][0]
            else:
                # logger.info("***sql wrong*** " + sql)
                raise Exception("Not support codetype")
            ETFStkcode = etfcode1
            # logger.info("***ETFStkcode*** " + ETFStkcode)

            if codetype == "二级申购" or codetype == "二级赎回":
                sql = "select etfcode0 from etfbaseinfo where etfcode1='%s'" % (etfcode1)
                ret = conDB.sql_select(sql, 'JZJY')
                etfcode0 = ret[0][0]
                ETFStkcode = etfcode0
            else:
                ETFStkcode = etfcode1

            return ETFStkcode

        # LOF 处理函数
        def getLOFcode(kindtype, market, codetype):
            logger.info("***This is getLOFcode function***")
            stktype, stklevel, trdid, gradefund, comrate = [SH_Fund_dict.get(kindtype, []), SZ_Fund_dict.get(kindtype, [])][market == '0']
            # logger.info("***init end***")

            # sql语句中查询条件字符串的拼接
            tmpStrDict = {"b.market ": market, " c.stktype ": stktype, "a.gradefund ": gradefund, "a.comrate ": comrate,
                          "c.stklevel ": stklevel, "b.trdid": trdid}
            result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
            tmpStr = " and ".join(result)
            # logger.info("***tmpStr_ready*** " + tmpStr)

            # 业务逻辑处理
            if gradefund == '':
                sql = "select top 1 b.stkcode as STKCODE from stktrd as b inner join stock as c on b.stkcode = c.stkcode where %s and b.stopflag='F' and b.maxrisevalue!='0.00' and b.maxdownvalue!='0.00' and b.upddate= '%s' order by NEWID()" % (tmpStr,today)
            else:
                if kindtype == '分级母基金' and market == '0':  # 深圳分级母基金单独分支
                    sql = "SELECT top 1 b.stkcode FROM stktrd b, scdlofinfo e where e.market=b.market AND b.stkcode=e.mststkcode   and b.stkcode in(select stkcode  from stkpropinfo  where bsflag ='03') and b.stktype = 'L' and b.trdid = '0' and b.market ='0' and e.comrate = '2'"
                else:
                    sql = "select top 1 a.stkcode as STKCODE from loftrd as a inner join stktrd as b on a.stkcode=b.stkcode inner join stock as c on a.stkcode = c.stkcode where %s  and b.stkcode in(select stkcode  from stkpropinfo  where bsflag ='03') and b.stopflag='F' and b.maxrisevalue!='0.00' and b.maxdownvalue!='0.00'  and a.market = b.market and a.tradestate = '1' order by NEWID()" % (
                        tmpStr)
            print('基金代码：',sql)
            stkcode = conDB.sql_select(sql, 'JZJY')
            LOFstkcode =stkcode[0][0]

            return LOFstkcode

        # 基金认购sql语句中查询条件字符串的拼接
        def tmpStrFunction(stktype, stklevel, trdid, gradefund, comrate):
            tmpStrDict = {"b.market ": market, " b.stktype ": stktype, "a.gradefund ": gradefund, "a.comrate ": '',
                          "c.stklevel ": stklevel, "b.trdid": trdid}
            result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
            tmpStr = " and ".join(result)
            # logger.info("***tmpStr_ready*** " + tmpStr)
            return tmpStr

        # 基金认购基金部分处理函数
        def getRGJJcode(kindtype, market, codetype):
            logger.info("***This is getRGJJcode function***")
            stktype, stklevel, trdid, gradefund, comrate = \
                [SHRG_Fund_dict.get(kindtype, []), SZRG_Fund_dict.get(kindtype, [])][market == '0']
            # logger.info("***init end***")

            tmpStr = tmpStrFunction(stktype, stklevel, trdid, gradefund, comrate)

            if market == '1' and kindtype == 'LOF':
                logger.info("***上海LOF***")
                sql = "SELECT  top 1 a.stkcode as STKCODE  FROM stktrd as b left join loftrd as a on a.market=b.market AND a.stkcode=b.stkcode WHERE b.stopflag='F' and b.upddate=%s AND charindex('1', a.busistatus)>0 AND {0}".format(
                    today, tmpStr)
                ret = conDB.sql_select(sql, 'JZJY')
                logger.info("***ret = '{0}'***认购 上海LOF".format(ret))
                if ret == 'RspMsg=操作成功;RC=0':
                    sql = "SELECT  top 1 a.stkcode as STKCODE  FROM stktrd as b left join loftrd as a on a.market=b.market AND a.stkcode=b.stkcode WHERE b.stopflag='F'  and b.upddate=%s AND {0}".format(
                        today, tmpStr)
                    ret = conDB.sql_select(sql, 'JZJY')
                    LOFstkcode = ret[0][0]
                    sql = "update loftrd set busistatus = '1' where stkcode = '{0}'".format(LOFstkcode)
                    conDB.sql_dml(sql, 'JZJY')
                else:
                    LOFstkcode = ret[0][0]
            elif kindtype == '分级母基金':
                if market == '1':
                    logger.info("***上海分级母基金***")
                    sql = "SELECT top 1 b.stkcode FROM loftrd a, stktrd b WHERE a.market=b.market AND a.stkcode=b.stkcode and a.comrate = 2 and b.stktype in('r', 's') and b.trdid = '0'  and charindex('1', a.busistatus)>0  and b.upddate=%s and a.market = '1'" % (
                        today)
                    ret = conDB.sql_select(sql, 'JZJY')
                    logger.info("***ret = '{0}'***认购 分级母基金".format(ret))
                    if ret == 'RspMsg=操作成功;RC=0':
                        sql = "SELECT top 1 b.stkcode FROM loftrd a, stktrd b WHERE a.market=b.market AND a.stkcode=b.stkcode and a.comrate <>0 and b.stktype in('r', 's') and b.trdid = '0'  and b.upddate=%s and a.market = '1'" % (
                            today)
                        ret = conDB.sql_select(sql, 'JZJY')
                        LOFstkcode = ret[0][0]
                        sql = "update loftrd set busistatus = '1' where stkcode = '{0}'".format(LOFstkcode)
                        conDB.sql_dml(sql, 'JZJY')
                    else:
                        LOFstkcode = ret[0][0]
                elif market == '0':
                    # logger.info("***深圳分级母基金***")
                    sql = "SELECT top 1 b.stkcode FROM stktrd b, scdlofinfo e where e.market=b.market AND b.stkcode=e.mststkcode  and b.stkcode in(select stkcode  from stkpropinfo  where bsflag ='03')  and b.upddate=%s"%(today)
                    ret = conDB.sql_select(sql, 'JZJY')
                    logger.info("***ret = '{0}'***sz mjj".format(ret))
                    if ret == 'RspMsg=操作成功;RC=0':
                        sql = "SELECT top 1 b.stkcode FROM stktrd b, scdlofinfo e where e.market=b.market AND b.stkcode=e.mststkcode  and b.stkcode in(select stkcode  from stkpropinfo  where bsflag ='03')  and b.upddate=%s and b.stktype = 'L'" % (
                            today)
                        ret = conDB.sql_select(sql, 'JZJY')
                        LOFstkcode = ret[0][0]
                        #sql = "update stktrd set trdid = '2' where stkcode = '{0}'".format(LOFstkcode)
                        #conDB.sql_dml(sql, 'JZJY')
                    else:
                        LOFstkcode = ret[0][0]
            elif market == '0':
                # logger.info("***深圳{0}***".format(kindtype))
                sql = "select top 1 b.stkcode as STKCODE  from stktrd as b inner join stock as c on b.stkcode = c.stkcode and b.market=c.market and b.stktype=c.stktype where {0} and b.stopflag='F' ".format(
                    tmpStr)
                ret = conDB.sql_select(sql, 'JZJY')
                logger.info("***ret = '{0}'***".format(ret))
                if ret == 'RspMsg=操作成功;RC=0':
                    trdid = ''
                    tmpStr = tmpStrFunction(stktype, stklevel, trdid, gradefund, comrate)
                    sql = "select top 1 b.stkcode as STKCODE  from stktrd as b inner join stock as c on b.stkcode = c.stkcode and b.market=c.market and b.stktype=c.stktype where {0} and b.stopflag='F' ".format(
                        tmpStr)
                    ret = conDB.sql_select(sql, 'JZJY')
                    LOFstkcode = ret[0][0]
                    #sql = "update stktrd set trdid = '2' where stkcode = '{0}'".format(LOFstkcode)
                    #conDB.sql_dml(sql, 'JZJY')
                else:
                    LOFstkcode = ret[0][0]
            elif market == '1':
                # logger.info("***上海{0}***".format(kindtype))
                sql = "select top 1 b.stkcode as STKCODE from stktrd as b inner join stock as c on b.stkcode = c.stkcode left join loftrd as a on a.market=b.market AND a.stkcode=b.stkcode where {0} and b.stopflag='F'".format(
                    tmpStr)
                ret = conDB.sql_select(sql, 'JZJY')
                # logger.info("***ret = '{0}'***".format(ret))
                if ret == 'RspMsg=操作成功;RC=0':
                    trdid = ''
                    tmpStr = tmpStrFunction(stktype, stklevel, trdid, gradefund, comrate)
                    sql = "select top 1 b.stkcode as STKCODE from stktrd as b inner join stock as c on b.stkcode = c.stkcode left join loftrd as a on a.market=b.market AND a.stkcode=b.stkcode where {0} and b.stopflag='F'".format(
                        tmpStr)
                    ret = conDB.sql_select(sql, 'JZJY')
                    LOFstkcode = ret[0][0]
                    #sql = "update stktrd set trdid = 'D' where stkcode = '{0}'".format(LOFstkcode)
                    #conDB.sql_dml(sql, 'JZJY')
                else:
                    LOFstkcode = ret[0][0]
            else:
                raise Exception("错误的品种类别")
            LOFstkcode = LOFstkcode.replace(' ','')
            return LOFstkcode

        # 场内开放式申赎
        def getJJSScode(kindtype, market, codetype):
            # 上海基金申赎基金品种相应信息的列表[stktype,stklevel,trdid,gradefund,comrate,coderange]
            SHSS_LOFlist = ['o', '', '', '0', '', '501000-501999']  # 上证LOF
            SHSS_FJMJJlist = ['', '', '0', '', '2', '502000-502999']  # 分级母基金
            SHSS_QYXKFSJJlist = ['L', 'N', '0', '', '', '519000-519799,519900-519999']  # 契约型开放式基金

            # 深圳基金申赎基金品种相应信息的列表[stktype,stklevel,trdid,gradefund,comrate,coderange]
            SZSS_LOFlist = ['L', 'L', '0', '', '', '160000-169999']  # LOF
            SZSS_FJMJJlist = ['L', '', '0', '', '', '160000-169999']  # 分级母基金
            SZSS_QYXKFSJJlist = ['L', 'F', '0', '', '', '160000-169999']  # 挂牌申赎开放基金

            SHSS_Fund_dict = {'LOF': SHSS_LOFlist, '分级母基金': SHSS_FJMJJlist, '契约型开放式基金': SHSS_QYXKFSJJlist}
            SZSS_Fund_dict = {'LOF': SZSS_LOFlist, '分级母基金': SZSS_FJMJJlist, '挂牌申赎开放基金': SZSS_QYXKFSJJlist}

            # logger.info("***This is getJJSScode function***")
            stktype, stklevel, trdid, gradefund, comrate, coderange = [SHSS_Fund_dict.get(kindtype, []), SZSS_Fund_dict.get(kindtype, [])][market == '0']
            strCode = CodesegPick(coderange)
            # logger.info("***init end***")

            # sql语句中查询条件字符串的拼接
            tmpStrDict = {"b.market ": market, " b.stktype ": stktype, "c.stklevel ": stklevel, "b.trdid": trdid,
                          "a.comrate": comrate, "a.gradefund": gradefund}
            result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
            tmpStr = " and ".join(result)
            # logger.info("***tmpStr_ready*** " + tmpStr)

            if kindtype == '挂牌申赎开放基金' or kindtype == 'LOF' and market == '0':
                sql = "select  top 1 b.stkcode from stktrd as b inner join stock as c on b.stkcode = c.stkcode and b.market=c.market and b.stktype=c.stktype where %s %s and b.stopflag='F' order by newid()" % (
                    tmpStr, strCode)
                logger.info("这是 %s 市场的 %s 代码" % (market, kindtype))
            elif kindtype == '分级母基金' and market == '0':
                sql = "SELECT top 1 b.stkcode FROM stktrd b, scdlofinfo e where e.market=b.market AND b.stkcode=e.mststkcode  and b.stkcode in(select stkcode  from stkpropinfo  where bsflag ='03') and %s %s and b.stopflag='F' order by newid()" % (
                    tmpStr, strCode)
                logger.info("这是 %s 市场的 %s 代码" % (market, kindtype))
            elif kindtype == '分级母基金' and market == '1':
                sql = "SELECT top 1 b.stkcode FROM loftrd a, stktrd b WHERE a.market=b.market AND a.stkcode=b.stkcode and %s %s and a.tradestate = '1' and b.stktype in('r', 's')   order by newid()" % (
                    tmpStr, strCode)
                logger.info("这是 %s 市场的 %s 代码" % (market, kindtype))
            elif kindtype == '契约型开放式基金' and market == '1':
                sql = "select top 1 b.stkcode from stktrd as b inner join stock as c on b.stkcode = c.stkcode left join loftrd as a on a.market=b.market AND a.stkcode=b.stkcode where %s %s and b.stopflag='F' order by newid()" % (
                    tmpStr, strCode)
                logger.info("这是 %s 市场的 %s 代码" % (market, kindtype))
            elif kindtype == 'LOF' and market == '1':
                sql = "SELECT  top 1 b.stkcode  FROM stktrd as b left join loftrd as a on a.market=b.market AND a.stkcode=b.stkcode WHERE %s %s and b.stopflag='F' and a.tradestate = '1' order by newid()" % (
                    tmpStr, strCode)
                logger.info("这是 %s 市场的 %s 代码" % (market, kindtype))

            ret = conDB.sql_select(sql, 'JZJY')
            stkcode = ret[0][0]

            return stkcode

        # logger.info("***just begin***")
        if 'ETF' in kindtype:
            # logger.info("***getETFcode begin***")
            stkcode = getETFcode(kindtype, market, codetype)
        else:
            if codetype == '认购':
                # logger.info("***getRGJJcode begin***")
                stkcode = getRGJJcode(kindtype, market, codetype)
            elif codetype == '申购' or codetype == '赎回':
                # logger.info("***getJJSScode begin***")
                stkcode = getJJSScode(kindtype, market, codetype)
            else:
                # logger.info("***getLOFcode begin***")
                stkcode = getLOFcode(kindtype, market, codetype)
        print(stkcode)
        return stkcode

    def get_bondstkcode(self,market,kindtype):
        """
         集中交易 获取证券代码 类型包括：  债券代码
        """
        today = datetime.date.today().strftime('%Y%m%d')

        market = str(market)
        kindtype = str(kindtype)

        if kindtype == '国债':
            stktype ='1'
        elif kindtype == '可交换债':
            stktype = 't'
        elif kindtype == '可转换债':
            stktype = '8'
        elif kindtype == '企业债':
            stktype = '2'
        elif kindtype == '公司债':
            stktype = 'C'
        elif kindtype == '逆回购债券':
            stktype = 'G'
        else:
            print('暂无其他品种债券！')

        stklevel = 'N'
        stkstatus = 'N'
        trdid = '0'

        # logger.info("*****1*****")
        tmpStrDict = {"a.market ": market, " b.stktype ": stktype, "b.stklevel ": stklevel, "b.stkstatus ": stkstatus,
                      "a.trdid ": trdid}
        # logger.info("*****2*****")
        result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
        # logger.info("*****3*****")
        tmpStr = " and ".join(result)
        # logger.info("***tmpStr_ready***    " + tmpStr)

        # 国债‘1’ 可交换债‘t’ 可转换债‘8’ 企业债‘2’ 公司债‘C’
        if market == '0':
            if stktype == '1':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype inner join stkprice as c on a.stkcode = c.stkcode and c.lastprice > 0 where a.stkcode like '100%'" + " and a.stopflag = 'F' and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s and a.upddate = %s and b.jysstktype is not NULL order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == 't':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '120%'" + " and a.stopflag = 'F' and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s and a.upddate = %s and b.jysstktype is not NULL order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == '8':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '123%'" + " and a.stopflag = 'F' and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s and a.upddate = %s and b.jysstktype is not NULL order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == '2':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '111%'" + " and a.stopflag = 'F' and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s and a.upddate = %s and b.jysstktype is not NULL order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == 'C':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '108%'" + " and a.stopflag = 'F' and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s and a.upddate = %s and b.jysstktype is not NULL order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == 'G':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  and a.stopflag = 'F' and a.upddate = %s and (b.jysstktype ='CRP' or b.jysstktype ='12')  order by NEWID()" % (
                    tmpStr, today)
            else:
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode not like '900%'" + " and a.stopflag = 'F' and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s and a.upddate = %s order by NEWID()" % (
                market, tmpStr, today)
            # logger.info("***SqlStr_ready***     "+ sql )
        else:
            if stktype == '1':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype inner join stkprice as c on a.stkcode = c.stkcode and c.lastprice > 0 where  a.stopflag = 'F'   and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '010%%'  and %s and a.upddate = %s order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == 't':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'   and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '132%%'  and %s and a.upddate = %s order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == '8':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'   and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '110%%'  and %s and a.upddate = %s order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == '2':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F' and a.fixprice > 0  and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '152%%'  and %s and a.upddate = %s order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == 'C':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'   and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '124%%'  and %s and a.upddate = %s order by NEWID()" % (
                market, tmpStr, today)
            elif stktype == 'G':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  and a.stopflag = 'F' and a.upddate = %s and (b.jysstktype ='CRP' or b.jysstktype ='12') order by NEWID()" % (
                    tmpStr, today)
            else:
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'   and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s')  and %s and a.upddate = %s order and b.jysstktype = 'CRP' by NEWID()" % (
                market, tmpStr, today)

        ret = conDB.sql_select(sql,'JZJY')
        print('stkcode sql code :',sql)
        stkcode = ret[0][0].replace(' ','')
        return stkcode

    def get_bondstkcode_gs(self,market,kindtype,type):
        """
         集中交易 获取证券代码 类型包括：  固收债券代码
        """
        today = datetime.date.today().strftime('%Y%m%d')

        market = str(market)
        kindtype = str(kindtype)

        if kindtype == '国债':
            stktype ='1'
        elif kindtype == '地方债':
            stktype = '1'
        elif kindtype == '可交换债':
            stktype = 't'
        elif kindtype == '可转换债' or kindtype == '可转债':
            stktype = '8'
        elif kindtype == '企业债':
            stktype = '2'
        elif kindtype == '公司债':
            stktype = 'C'
        elif kindtype == '逆回购债券':
            stktype = 'G'
        elif kindtype == '可转换私募债':
            stktype = 'j'
        else:
            print('暂无其他品种债券！')

        stklevel = 'N'
        stkstatus = 'N'
        trdid = '0'

        # logger.info("*****1*****")
        tmpStrDict = {"a.market ": market, " b.stktype ": stktype, "b.stklevel ": stklevel, "b.stkstatus ": stkstatus,
                      "a.trdid ": trdid}
        # logger.info("*****2*****")
        result = ["%s='%s'" % (key, tmpStrDict[key]) for key in tmpStrDict if tmpStrDict[key] != '']
        # logger.info("*****3*****")
        tmpStr = " and ".join(result)
        # logger.info("***tmpStr_ready***    " + tmpStr)

        # 国债‘1’ 可交换债‘t’ 可转换债‘8’ 企业债‘2’ 公司债‘C’
        # 转股回售-判断
        if kindtype == '可转换私募债' and type.find('换股') < -1:
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where swapflag ='1' and putbackflag='1' and a.stopflag = 'F'  and  a.market ='%s'  and b.stklevel ='N' and b.stkstatus ='N' and a.trdid ='0'  order by NEWID()"%(market)
            # ret = conDB.sql_select(sql, 'JZJY')
            # stkcode = ret[0][0].replace(' ','')
            # sql1 = "update stktrd set stktype='j'  where stkcode='%s'"%(stkcode)
            # conDB.sql_dml(sql1, 'JZJY')
            print('可转换私募债:', sql)
        else:
            if market == '0':
                if stktype == '1':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '100%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                    today, market, tmpStr)
                    if kindtype == '地方债':
                        sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '190%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                            today, market, tmpStr)
                elif stktype == 't':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '120%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == '8':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '123%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == '2':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '111%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == 'C':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '108%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == 'G':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  and a.stopflag = 'F'  order by NEWID()" % (
                        tmpStr)
                elif stktype == 'j':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  and a.stopflag = 'F'  order by NEWID()" % (
                        tmpStr)
                else:
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode not like '900%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                    today, market, tmpStr)
                # logger.info("***SqlStr_ready***     "+ sql )
            else:
                if stktype == '1':
                    print('查代码')
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'  and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s' and stkcode not in (select stkcode from bondvaluation b where valprice <= 95 or valprice >105 )) and a.stkcode like '010%%'  and %s order by NEWID()" % (
                    today, market, tmpStr)
                    if kindtype == '地方债':
                        sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode like '130%'" + " and a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and %s  order by NEWID()" % (
                            today, market, tmpStr)
                elif stktype == 't':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '132%%'  and %s order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == '8':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'  and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s' and stkcode not in (select stkcode from bondvaluation b where valprice <= 95 or valprice >105 )) and a.stkcode like '110%%'  and %s and a.fixprice <>0 order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == '2':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '152%%'  and %s order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == 'C':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F' and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s') and a.stkcode like '124%%'  and %s order by NEWID()" % (
                    today, market, tmpStr)
                elif stktype == 'G':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  and a.stopflag = 'F'  order by NEWID()" % (
                        tmpStr)
                elif stktype == 'j':
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype where %s  and a.stopflag = 'F'  order by NEWID()" % (
                        tmpStr)
                else:
                    sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'  and a.upddate=%s and a.stkcode in(select stkcode from  secubond where proprietyflag!='2' and market='%s')  and %s order by NEWID()" % (
                    today, market, tmpStr)

        ret = conDB.sql_select(sql,'JZJY')
        print('stkcode sql code :',sql)
        stkcode = ret[0][0].replace(' ','')
        return stkcode

    def get_gzstkcode(self,market,stkfc):
        """
        集中交易 获取 股转 证券代码
        """
        today = datetime.date.today().strftime('%Y%m%d')
        market = str(market)
        stkfc = str(stkfc)
        # 股票品种信息列表【stktype,stklevel,trdid】
        if market == '6':
            stktype = 'J'
            stklevel = 't'
            trdid = '0'
        else:
            stktype = '0'
            stklevel = 'b'
            trdid = '0'

        # 查询条件字符串拼接
        # logger.info("*****make the sql str*****")
        strdict = {"a.market ": market, " a.stktype ": stktype, " a.trdid ": trdid, "b.stklevel ": stklevel}
        result = ["%s='%s'" % (key, strdict[key]) for key in strdict if strdict[key] != '']
        tmpStr = " and ".join(result)

        if market == '7':
            sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where a.stkcode not like '900%'" + " and a.stopflag = 'F' and a.upddate=%s and a.pt_ordertype='0' and  %s  order by NEWID()" % (
            today, tmpStr)
        else:
            if stkfc == '2':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'  and a.upddate=%s and b.stkfc='%s' and a.pt_ordertype='01' and  %s order by NEWID()" % (
                    today, stkfc, tmpStr)
            elif stkfc == '3':
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stkcode like '404%%' and  a.stopflag = 'F' and a.upddate=%s order by NEWID()" % (
                    today)
            else:
                sql = "select top 1 a.stkcode as STKCODE from stktrd as a inner join stock as b on a.stkcode = b.stkcode and a.market=b.market and a.stktype=b.stktype where  a.stopflag = 'F'  and a.upddate=%s and b.stkfc='%s' and a.pt_ordertype='0' and  %s order by NEWID()" % (
                today, stkfc, tmpStr)

        ret = conDB.sql_select(sql,"JZJY")
        print(sql)
        stkcode = ret[0][0]
        return stkcode

    def get_ggtstkcode(self,market):
        """
        港股通代码
        :param market:
        :return:
        """
        # 交易状态信息字典
        # statusdict = {'买卖': 'A', '只买': 'B', '只卖': 'S', '不可买卖': 'N'}
        # 股票品种信息列表【stktype,stklevel,trdid】
        stock = ['0', 'N', '0']
        # 信息初始化
        stktype, stklevel, trdid = stock
        # 查询条件字符串拼接
        strdict = {"a.market ": market, " a.stktype ": stktype, " a.trdid ": trdid, "b.stklevel ": stklevel}
        result = ["%s='%s'" % (key, strdict[key]) for key in strdict if strdict[key] != '']
        tmpStr = " and ".join(result)

        # logger.info("***业务处理开始*** ")
        # if codetype == '整手委托':  # 整手处理
        #     statusStr = "c.zstrdstatus = '{0}' and c.objectflag = '{1}'".format(statusdict[statustype], objectflag)
        # elif codetype == '零股委托':  # 零股处理
        #     statusStr = "c.lgtrdstatus = '{0}' and c.objectflag = '{1}'".format(statusdict[statustype], objectflag)
        # else:
        #     raise Exception('处理方式错误,应该为"整手委托"或"零股委托",而现在是 "{0}"'.format(codetype))
        # 沪深同时可用，000开头的代码--dl-20210630
        sql = "select  a.stkcode as STKCODE from stktrd as a inner join stock as b on a.market=b.market and a.stkcode = b.stkcode and a.stktype=b.stktype inner join hgt_stktrdstatus as c on b.stkcode = c.stkcode  and c.market=b.market where a.stkcode in (SELECT a.stkcode FROM stktrd AS a WHERE a.market = 'S') and a.market='5'  and a.stkcode like '000%'  order by NEWID()"
        # logger.info("***** sql is " + sql + " *****")
        print("****港股通证券代码sql：",sql)
        ret = conDB.sql_select(sql,'JZJY')
        stkcode = ret[0][0]

        return stkcode

    def get_wxstkcode(self,market,wxtype):
        """
        网下现金认购基金代码
        """
        today = datetime.date.today().strftime('%Y%m%d')
        market = str(market)
        wxtype = str(wxtype)
        etfcode = ''
        # 0 表示 网下现金认购  1表示网下股票认购
        if wxtype == '现金认购':
            sql = "select top 1 a.ofcode_rg from etfctrlinfo as a inner join  stktrd as b on a.ofcode_rg = b.stkcode where b.trdid ='B' and b.stktype ='E' and a.enddate_gprg > %s  and a.begindate_gprg > 0 and a.market ='%s' and a.extinfo !='1' and a.extinfo!='12' ORDER BY NEWID()" % (today, market)
            ofcode = conDB.sql_select(sql, 'JZJY')
            stkcode = ofcode[0][0].replace(' ', '')
            print('ETF现金认购sql:',sql,'ETF现金认购代码:',stkcode)
        else:
            sql = "select top 1 a.ofcode_rg from etfctrlinfo as a inner join  stktrd as b on a.ofcode_rg = b.stkcode inner join etfbaseinfo as c on a.ofcode =c.etfcode0 where b.trdid ='B' and b.stktype ='E' and  a.enddate_gprg > %s and a.begindate_gprg > 0 and a.market =%s and a.extinfo !='2' and a.extinfo!='12' and c.etftype='1' and c.etfprop ='1'  ORDER BY NEWID()" % (today, market)
            # sql = "select top 1 ofcode_rg from etfctrlinfo where enddate_gprg > %s and begindate_gprg > 0 and market ='%s' and extinfo !='2' and extinfo!='12' ORDER BY NEWID()" % (today, market)
            ofcode = conDB.sql_select(sql, 'JZJY')
            stkcode = ofcode[0][0].replace(' ', '')
            print('ETF股票认购sql:', sql, 'ETF股票认购代码:', stkcode)
            sql2 = "select top 1 stkcode from creationcomponentinfo  where market = stkmarket  and  etfcode ='%s' ORDER BY NEWID()" % (stkcode)
            ofcode2 = conDB.sql_select(sql2, 'JZJY')
            etfcode = ofcode2[0][0].replace(' ', '')
            print('ETF股票认购成分股sql:', sql2, 'ETF股票认购成分股代码:', etfcode)

        # if wxtype == '股票认购':
        #     sql = "select top 1 etfcode from run..etfstock where etfcode in (select etfcode from run.dbo.creationcomponentinfo a where a.market = a.stkmarket and etfcode in (select stkcode from run..stktrd where trdid = 'B')) and ofcode in (select ofcode from run..etfbaseinfo where etftype = '1' and remark ='') and market = '%s' order by newid()" % (
        #         market)
        #     ofcode = conDB.sql_select(sql, 'JZJY')
        #     stkcode = ofcode[0][0].replace(' ', '')
        #     sql = "select top 1 stkcode from creationcomponentinfo  where market = stkmarket  and  etfcode ='%s' ORDER BY NEWID()" % (
        #         stkcode)
        #     ofcode2 = conDB.sql_select(sql, 'JZJY')
        #     etfcode = ofcode2[0][0].replace(' ', '')
        # # elif wxtype == '申购' or wxtype == '赎回':
        # #     sql="select top 1 ofcode from etfbaseinfo where tradingday = '%s' and market='%s' and netcreationlimit > 10000 and netredemptionlimit > 10000 and netcreationlimitperuser>1000 order by newid()" %(today,market)
        # #     ofcode = conDB.sql_select(sql,'JZJY')
        # #     stkcode = ofcode[0][0].replace(' ','')
        # else:
        #     sql = "select top 1 etfcode from run.dbo.etfstock where etfmode = '3' and etfcode in (select stkcode from run..stktrd where trdid = 'B') and market = '%s' order by newid()" % (
        #         market)
        #     print(sql)
        #     ofcode = conDB.sql_select(sql, 'JZJY')
        #     stkcode = ofcode[0][0].replace(' ', '')

        # sql = "select fixprice from stktrd where stkcode = '%s'" % (stkcode)
        # fixprice = conDB.sql_select(sql,'JZJY')
        # if fixprice == 0.000 or fixprice == '.000' or fixprice == 0:
        #     sql = "update stktrd set fixprice ='1' where stkcode= '%s'" % (stkcode)
        #     conDB.sql_dml(sql, 'JZJY')
        # else:
        #     logger.info("fixprice is 222----", fixprice)
        # print(stkcode)
        sqll = "select stkname from stktrd  where stkcode='%s'" % (stkcode)
        ret = conDB.sql_select(sqll, 'JZJY')
        stkname = ret[0][0].replace(' ','')

        return stkcode, stkname, etfcode

    def get_etf_code(self,market,kind):
        # # 获取ETF相关代码
        # market = str(gb.middleDatetfSecuida['market']).strip()
        # kind = str(gb.middleData['secuidType'])  # 申购，赎回
        sh_sg = ['E11', 'E', '申购', '1']  # etf申购
        sh_sh = ['E11', 'E', '赎回', '1']  # 上海 etf赎回
        sz_sg = ['h16', 'E', '申购', '2']  # 深圳  货币ETF申购 如 159001
        sz_sh = ['h16', 'E', '赎回', '2']  # 深圳  货币ETF申购 如 159001
        sh_kj_sg = ['i24', 'E', '申购', '5']  # 跨境etf申购
        sh_kj_sh = ['E21', 'E', '赎回', '5']  # 跨境etf赎回
        sz_kj_sg = ['i24', 'E', '申购', '2']  # 深圳 跨境 etf申购 如 159001
        sz_kj_sh = ['i24', 'E', '赎回', '2']  # 深圳 跨境 etf申购 如 159001

        etfKinds = {
            gb.etfSecuid['sh_sg']: sh_sg,
            gb.etfSecuid['sh_sh']: sh_sh,
            gb.etfSecuid['sh_kj_sg']: sh_kj_sg,
            gb.etfSecuid['sh_kj_sh']: sh_kj_sh,
            gb.etfSecuid['sz_sg']: sz_sg,
            gb.etfSecuid['sz_sh']: sz_sh,
            gb.etfSecuid['sz_kj_sg']: sz_kj_sg,
            gb.etfSecuid['sz_kj_sh']: sz_kj_sh
        }
        stktype, stklevel, tradestate, replaceflag = etfKinds[kind]
        # print(tradestate,replaceflag)
        if tradestate == "申购":  # 是否可以申购赎回标志
            ssstate = "'1','2'"
        elif tradestate == "赎回":  # 是否可以申购赎回标志
            ssstate = "'1','3'"
        else:
            raise Exception("Not support tradestate")
        # group stklevel and market
        if stklevel == "":
            tmpStr = "a.market='%s'" % market
        else:
            tmpStr = "a.market='%s' and c.stklevel='%s'" % (market, stklevel)
        typeList = list(stktype)
        sumList = []
        for i, item in enumerate(typeList):
            if i == 0:
                if item != "-":
                    sumList.append("b.stktype='%s'" % item)
            if i == 1:
                if item != "-":
                    sumList.append("a.etftype='%s'" % item)
            if i == 2:
                if item != "-":
                    sumList.append("a.etfprop='%s'" % item)
        typeStr = " and ".join(sumList)

        if replaceflag == "":  # tradestate 是否可以申购赎回标志
            if market == '0':
                sql = "select top 1 etfcode1 ,a.etfcode0 from etfbaseinfo as a inner join stktrd as b on a.ofcode=b.stkcode inner join stock as c on a.ofcode=c.stkcode inner join etfcomponentinfo as d on a.ofcode=d.ofcode and a.etfcode1 in (SELECT ofcode_sg FROM etfctrlinfo WHERE trdflag_sg=1) where a.tradestate in (%s) and b.trdid='0' and %s and b.stopflag='F' and d.stkmarket in ('0','1') and %s order by NEWID()" % (
                    ssstate, tmpStr, typeStr)
            elif market == '1':
                sql = "select top 1 etfcode1 ,a.etfcode0 from etfbaseinfo as a inner join stktrd as b on a.ofcode=b.stkcode inner join stock as c on a.ofcode=c.stkcode inner join etfcomponentinfo as d on a.ofcode=d.ofcode and a.etfcode1 in (SELECT ofcode_sg FROM etfctrlinfo WHERE trdflag_sg=1) where a.tradestate in (%s) and b.trdid='C' and %s and b.stopflag='F' and d.stkmarket in ('0','1') and %s order by NEWID()" % (
                    ssstate, tmpStr, typeStr)
        else:
            if market == '0':
                sql = "select top 1 etfcode1 ,a.etfcode0 from etfbaseinfo as a inner join stktrd as b on a.ofcode=b.stkcode inner join stock as c on a.ofcode=c.stkcode inner join etfcomponentinfo as d on a.ofcode=d.ofcode and a.etfcode1 in (SELECT ofcode_sg FROM etfctrlinfo WHERE trdflag_sg=1) where a.tradestate in (%s) and %s and b.stopflag='F' and b.trdid='0' and d.stkmarket in ('0','1') and %s and d.replaceflag='%s' order by NEWID()" % (
                    ssstate, tmpStr, typeStr, replaceflag)
            elif market == '1':
                sql = "select top 1 etfcode1 ,a.etfcode0 from etfbaseinfo as a inner join stktrd as b on a.ofcode=b.stkcode inner join stock as c on a.ofcode=c.stkcode inner join etfcomponentinfo as d on a.ofcode=d.ofcode and a.etfcode1 in (SELECT ofcode_sg FROM etfctrlinfo WHERE trdflag_sg=1) where a.tradestate in (%s) and %s and b.stopflag='F' and b.trdid='0' and d.stkmarket in ('0','1') and %s and d.replaceflag='%s' order by NEWID()" % (
                    ssstate, tmpStr, typeStr, replaceflag)
        print('****sql stkcode*****',sql)
        ret = conDB.sql_select(sql, 'JZJY')
        print('ret',ret)
        if ret[0][0] != '0' and ret[0][1] != '0':
            etfcode1 = ret[0][0].replace(' ','')
            stkcode = ret[0][1].replace(' ','')
            sql = "update etfbaseinfo set tradingday=convert(varchar(10),getdate(),112) where etfcode1='%s'" % etfcode1
            conDB.sql_dml(sql, 'JZJY')
            # gb.middleData['ETFcode'] = etfcode1
            # gb.middleData['stkcode'] = stkcode
        return etfcode1,stkcode




if __name__ == '__main__':
    # stk = DBGetStkcode.get_stkcode('','', '0', 'A股')
    stk = DBGetStkcode.get_bondstkcode_gs('','1','可转换私募债','债券固收换股')
    # stk = DBGetStkcode.get_fundstkcode('','','1','黄金ETF')
    # stk = DBGetStkcode.get_gzstkcode('','7','2')
    # stk = DBGetStkcode.get_ggtstkcode('','S')
    # stk = DBGetStkcode.get_etf_code('','1','上海_赎回')
    # stk = DBGetStkcode.get_wxstkcode('','1','股票认购')
    # stk= DBGetStkcode.get_newstkcodekzz('','1')

    # print('db查询到的 stkcode1 : ', stk1)
    print('db查询到的 stkcode : ', stk)
