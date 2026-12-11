# encoding: utf-8
import datetime
import sys
from datetime import date, datetime, timedelta
import time
import requests
import json
import pywinauto
import uiautomation as uiauto
from common.logger import logger
import config.dateDcit as gb
from pywinauto import mouse
from common.connectSqlServer import SqlServerDb
from database.jzjy.DB_GetCustid import DBGetCustid
from database.jzjy.DB_GetStkcode import DBGetStkcode
from common.public_funciton import PublicFunc
from database.rzrq.DB_SRGetStkcode import DBSRGetStkcode
from database.rzrq.DB_SRGetCustid import DBSRGetCustid

conDB = SqlServerDb()
getstkcode = DBGetStkcode()
getcustid = DBGetCustid()
pubfun = PublicFunc()
getsrstkcode = DBSRGetStkcode()
getsrcustid = DBSRGetCustid()


class DataPrepare:

    def CZpassword(self, fundid):
        #重置密码，自动化123123，其他135246
        # fundid = "1653041477"
        val = str(fundid)
        url = "http://192.168.177.183:8080/bigdata-build/auto/runBuildData"
        params = {
            "runMode": 0,
            "systemNo": "JZJY",
            # 自动化环境AUTO-ZQ，其他如UAT-ZQ
            "EnvNo": "AUTO-ZQ",
            "dataStr": "重置交易密码",
            "dtoStr": json.dumps([{"fund_acc": val}])
        }

        headers = {
            "Content-Type": "application/json"
        }

        resp = requests.get(url, headers=headers, params=params)


    def XGpassword(self, fundid):
        #重置密码，135246
        # fundid = "1653041477"
        val = str(fundid)
        url = "http://192.168.177.183:8080/bigdata-build/auto/runBuildData"
        params = {
            "runMode": 0,
            "systemNo": "JZJY",
            "EnvNo": "AUTO-ZQ",
            "dataStr": "修改交易密码",
            "dtoStr": json.dumps([{"fund_acc": val}])
        }
        headers = {
            "Content-Type": "application/json"
        }
        resp = requests.get(url, headers=headers, params=params)


    def XGpasswordB(self, fundid):
        #重置密码，135246
        # fundid = "1653041477"
        val = str(fundid)
        url = "http://192.168.177.183:8080/bigdata-build/auto/runBuildData"
        params = {
            "runMode": 0,
            "systemNo": "JZJY",
            "EnvNo": "UAT-ZQ",
            "dataStr": "修改交易密码",
            "dtoStr": json.dumps([{"fund_acc": val}])
        }
        headers = {
            "Content-Type": "application/json"
        }
        resp = requests.get(url, headers=headers, params=params)

        print("完整请求地址：", resp.url)
        print("返回结果：", resp.text)

    def todayentrust(self, custid, sno):
        custid = str(custid)
        url = "http://192.168.177.183:8080/bigdata-build/auto/runBuildData"
        params = {
            "runMode": 0,
            "systemNo": "APPAUTO",
            "EnvNo": "AUTO-ZQ",
            "dataStr": "集中交易_获取当日委托",
            "dtoStr": json.dumps([{"custid": custid}, {"sno": sno}])
        }
        headers = {
            "Content-Type": "application/json"
        }
        resp = requests.get(url, headers=headers, params=params)

        print("完整请求地址：", resp.url)
        print("返回结果：", resp.text)
        res_data = resp.json()
        return res_data


    def get_fundid(self, custid):
        '''
        获取资金账号
        '''
        custid = str(custid)
        sql = "select fundid as FUNDID from fundinfo where custid='%s'" % custid
        ret = conDB.sql_select(sql, "JZJY")
        fundid = ret[0][0]
        print('资金账号:', fundid)
        return fundid

    def get_stkname(self, stkcode,market):
        """
        获取证券名称
        """
        sql = "select stkname from stktrd  where stkcode='%s' and market='%s'" % (stkcode,market)
        ret = conDB.sql_select(sql, "JZJY")
        stkname = ret[0][0]
        print('stkname:', stkname)
        return stkname

    def get_db_secuid(self, custid, market):
        """
        查询股东代码
        """
        custid = str(custid)
        market = str(market)
        sql = "select secuid as SECUID FROM secuid WHERE custid='%s' AND market='%s' and secuseq='0'" % (custid, market)
        ret = conDB.sql_select(sql, "JZJY")
        secuid = ret[0][0]
        # print('secuid：', secuid)
        return secuid

    def get_db_secuidB(self, custid, market):
        """
        查询股东代码
        """
        custid = str(custid)
        market = str(market)
        sql = "select secuid as SECUID FROM secuid WHERE custid='%s' AND market='%s' and secuseq='0'" % (custid, market)
        ret = conDB.sql_select(sql, "JZJYB")
        secuid = ret[0][0]
        # print('secuid：', secuid)
        return secuid

    def get_db_orgid(self, custid):
        """
        查询机构代码
        """
        custid = str(custid)
        sql = "select orgid as ORGID from customer where custid='%s'" % custid
        ret = conDB.sql_select(sql, "JZJY")
        orgid = ret[0][0]
        # print('orgid',orgid)
        return orgid

    def get_db_orgidB(self, custid):
        """
        查询机构代码
        """
        custid = str(custid)
        sql = "select orgid as ORGID from customer where custid='%s'" % custid
        ret = conDB.sql_select(sql, "JZJYB")
        orgid = ret[0][0]
        # print('orgid',orgid)
        return orgid

    def get_transfertype(self, market, stktype, securitytype):
        """
        解析市场名称
        :param market:
        :param stktype:
        :param securitytype:
        :return:
        """
        if stktype in ("债券", "基金", "创业板", "科创板", "股转京"):
            securitytype = "A股"
        elif stktype in ("股票", "股转AB") and securitytype == "A股":
            securitytype = "A股"
        else:
            securitytype = "B股"

        if market == "京":
            marketname = "北京A股"
        else:
            marketname = market + securitytype

        return marketname

    def read_excel_init(self, resp):
        """
        初始化获取excel的数据
        """
        param = {}
        try:
            param["case_id"] = resp["case_id"]
            param["用例名称"] = resp["用例名称"]
            param["市场"] = self.read_market(resp)
            param["成交策略"] = self.order_strategy(resp)
            param["交易类型"] = resp["交易类型"]
            param["证券类型"] = resp["证券类型"]
            param["品种"] = resp["品种"]
            param["委托方式"] = self.order_type(resp)
            param["价格"] = resp["价格"]
            param["委托数量"] = resp["委托数量"]
            param["币种"] = self.read_moneytype(resp)
            param["股转层级"] = resp["股转层级"]
            param["成交编号"] = resp["成交编号"]
            param["当日委托校验"] = resp["当日委托校验"]
            print("**************数据字典start*****************")
            print("<用例名称：", resp["用例名称"],'>',"<市场：", resp["市场"], '>',"<交易类型：", param["交易类型"], '>',"<委托数量：",param["委托数量"],'>',"<委托方式：", param["委托方式"],'>','<业务类型：集中买卖>')
        except:
            raise Exception("数据格式有误")
        return param

    def read_excel_ggtinit(self, resp):
        """
        初始化获取excel的数据-港股通
        """
        param = {}
        try:
            param["case_id"] = resp["case_id"]
            param["用例名称"] = resp["用例名称"]
            param["市场"] = self.read_market(resp)
            param["成交策略"] = self.order_strategy(resp)
            param["交易类型"] = resp["交易类型"]
            param["委托方式"] = self.order_type(resp)
            param["价格"] = resp["价格"]
            param["委托数量"] = resp["委托数量"]
            param["处理方式"] = resp["处理方式"]
            print("**************数据字典start*****************")
            print("<用例名称：", resp["用例名称"],"><市场：", resp["市场"],'>',"<委托数量：", param["委托数量"],'>','<业务类型：港股通买卖>')
        except:
            raise Exception("数据格式有误")
        return param

    def read_excel_ggtvoteinit(self, resp):
        """
        初始化获取excel的数据-港股通投票和公司行为申报
        """
        param = {}
        try:
            param["case_id"] = resp["case_id"]
            param["用例名称"] = resp["用例名称"]
            param["市场"] = self.read_market(resp)
            param["业务类型"] = resp["业务类型"]
            param["交易类型"] = resp["交易类型"]
            param["委托方式"] = resp["委托方式"]
            param["委托数量"] = resp["委托数量"]
            print("**************数据字典start*****************")
            print("<用例名称：", resp["用例名称"],'>',"<市场：", resp["市场"], '>',"<业务类型：", param["业务类型"], '>',"<交易类型：", param["交易类型"], '>',"<委托方式：", param["委托方式"],'>'"<委托数量：", param["委托数量"],'>')
        except:
            raise Exception("数据格式有误")
        return param

    def read_excel_srinit(self, resp):
        """
        初始化获取excel的数据
        """
        param = {}
        try:
            param["用例名称"] = resp["用例名称"]
            param["市场"] = self.read_market(resp)
            param["业务类型"] = resp["业务类型"]
            param["成交策略"] = self.order_strategy(resp)
            param["交易类型"] = resp["交易类型"]
            param["证券类型"] = resp["证券类型"]
            param["品种"] = resp["品种"]
            param["委托方式"] = self.order_type(resp)
            param["价格"] = resp["价格"]
            param["委托数量"] = resp["委托数量"]
            param["成交编号"] = resp["成交编号"]
            param["币种"] = self.read_moneytype(resp)
            param["当日委托校验"] = resp["当日委托校验"]
            print("**************数据字典start*****************")
            print("<用例名称：", resp["用例名称"], '>',"<市场：", resp["市场"], '>',"<委托数量：",param["委托数量"],'>',"<委托方式：", param["委托方式"],'>','<业务类型：双融买卖>')
        except:
            raise Exception("数据格式有误")
        return param

    def order_strategy(self, param):
        """
        成交策略返回
        """
        if param["成交策略"] == '已报' and param["交易类型"].find('还') > -1:
            if param["成交策略"] == gb.cjcl['report']:
                orderstrategy = gb.cjcl['real']
            elif param["成交策略"] == gb.cjcl['part']:
                orderstrategy = gb.cjcl['part']
            elif param["成交策略"] == gb.cjcl['real']:
                orderstrategy = gb.cjcl['real']
            else:
                raise Exception("未知成交策略")
        else:
            if param["成交策略"] == gb.cjcl['report']:
                orderstrategy = gb.cjcl['report']
            elif param["成交策略"] == gb.cjcl['part']:
                orderstrategy = gb.cjcl['part']
            elif param["成交策略"] == gb.cjcl['real']:
                orderstrategy = gb.cjcl['real']
            else:
                raise Exception("未知成交策略")
        return orderstrategy

    def order_withdraw(self, param):
        """
        撤单-成交策略返回
        :param param:
        :return:
        """
        orderwithdraw=''
        if param["交易类型"].find('撤单') > -1:
            if param["成交策略"] == gb.cjcl['report']:
                orderwithdraw = gb.cjcl['reportwithdraw']
            elif param["成交策略"] == gb.cjcl['part']:
                orderwithdraw = gb.cjcl['partwithdraw']
        elif param["委托方式"] == gb.cjcl['part']:
            if param["委托方式"] == gb.cjcl['wdjscs'] or param["委托方式"] == gb.cjcl['jscjsy']:
                orderwithdraw = gb.cjcl['partwithdraw']
        else:
            orderwithdraw = param["成交策略"]

        return orderwithdraw

    def creditflag_sr(self, param):
        """
        双融-信用交易类型-kcbp接口入参
        :param param:
        :return:
        """
        creditflag = ''
        if param["业务类型"] == '担保品':
            if param["交易类型"] == '买入' or param["交易类型"] == '买入撤单':
                creditflag = gb.creditflag['担保品买入']
            elif param["业务类型"] == '卖出' or param["交易类型"] == '卖出撤单':
                creditflag = gb.creditflag['担保品卖出']
            elif param["业务类型"] == '担保品划入':
                creditflag = gb.creditflag['担保品划入']
            elif param["业务类型"] == '担保品划出':
                creditflag = gb.creditflag['担保品划出']
            else:
                print('无此担保品类型!',param["业务类型"],param['交易类型'])
        elif param["业务类型"] == '融资':
            if param["交易类型"] == '买入' or param["交易类型"] == '买入撤单' or param["交易类型"] == '直接还款':
                creditflag = gb.creditflag['融资买入']
            elif param["交易类型"] == '卖券还款' or param["交易类型"] == '卖券还款撤单':
                creditflag = gb.creditflag['卖券还款']
            else:
                print('无此融资类型!', param["业务类型"], param['交易类型'])
        elif param["业务类型"] == '融券':
            if param["交易类型"] == '买入' or param["交易类型"] == '买入撤单' or param["交易类型"] == '直接还券':
                creditflag = gb.creditflag['融券卖出']
            elif param["交易类型"] == '买券还券' or param["交易类型"] == '买券还券撤单':
                creditflag = gb.creditflag['买券还券']
            else:
                print('无此融资类型!', param["业务类型"], param['交易类型'])

        return creditflag

    def order_type(self, param):
        """
        委托方式返回 ordertype
        :param param:
        :return:
        """
        if param["委托方式"] == gb.xjwt or param["委托方式"] == gb.phdj or param["委托方式"] in gb.SH_market.values() or param["委托方式"] in gb.SZ_market.values():
            ordertype = param["委托方式"]

        #港股通委托方式
        elif param["委托方式"] in gb.GGT_OrderType.values():
            ordertype = param["委托方式"]

        else:
            raise Exception("未知委托方式")

        return ordertype

    def read_moneytype(self,param):
        """
        获取字典 币种值
        :param param:
        :return:
        """
        if param["币种"] == gb.money_type['0']:
            moneytype = '0'
        elif param["币种"] == gb.money_type['1']:
            moneytype = '1'
        elif param["币种"] == gb.money_type['2']:
            moneytype = '2'
        else:
            raise Exception("币种不正确！")
        # print(moneytype)
        return moneytype

    def get_bsflag(self,bstype,ordertype):
        """获取买卖类型"""
        if ordertype == '限价委托':
            # if busniesstype == '融资':
            #     bsflag = gb.bsflag['融资']
            # elif busniesstype == '融券':
            #     bsflag = gb.bsflag['融券']
            # else:
            if bstype.find('买入') > -1 or bstype.find('买券还券') > -1:
                bsflag = gb.bsflag['买入']
            else:
                bsflag = gb.bsflag['卖出']
        else:
            if bstype.find('买入') > -1:
                if ordertype == '对方最优价格':
                    bsflag = gb.bsflag['对方买入']
                elif ordertype == '本方最优价格':
                    bsflag = gb.bsflag['本方买入']
                elif ordertype == '五档即成剩撤':
                    bsflag = gb.bsflag['五档买入']
                elif ordertype == '五档即成转限价':
                    bsflag = gb.bsflag['即时买入']
                elif ordertype == '全额成交或撤销':
                    bsflag = gb.bsflag['全额买入']
                else:
                    print('无此委托类型：', ordertype)
            elif bstype.find('卖出') > -1:
                if ordertype == '对方最优价格':
                    bsflag = gb.bsflag['对方卖出']
                elif ordertype == '本方最优价格':
                    bsflag = gb.bsflag['本方卖出']
                elif ordertype == '五档即成剩撤':
                    bsflag = gb.bsflag['五档卖出']
                elif ordertype == '五档即成转限价':
                    bsflag = gb.bsflag['即时卖出']
                elif ordertype == '全额成交或撤销':
                    bsflag = gb.bsflag['全额卖出']
                else:
                    print('无此委托类型：', ordertype)
        return bsflag

    def read_market(self, param):
        """
        市场返回market
        """
        print("market", param["市场"])
        market = ''
        if param["市场"] != "":
            # 上海
            if param["市场"] == gb.gp_market["sh"]:
                if param["证券类型"] == gb.stk_type['gp'] or param["证券类型"] == gb.stk_type['kcb']:
                    if param["品种"] == gb.gp_kind['A']:
                        market = gb.hu_A
                    elif param["品种"] == gb.gp_kind['B']:
                        market = gb.hu_B
                    else:
                        raise Exception("未知市场类型")
                elif param["证券类型"] == gb.stk_type['jj'] or param["证券类型"] == gb.stk_type['zq']:
                    market = gb.hu_A
                elif param["证券类型"] == gb.stk_type['kzhz'] or param["证券类型"] == gb.stk_type['gz'] \
                        or param["证券类型"] == gb.stk_type['gsz'] or param["证券类型"] == gb.stk_type['qyz'] \
                        or param["证券类型"] == gb.stk_type['kjhz']:
                    market = gb.hu_A    
                else:
                    raise Exception("未知市场类型")
            # 深圳
            elif param["市场"] == gb.gp_market["sz"]:
                if param["证券类型"] == gb.stk_type['gp'] or param["证券类型"] == gb.stk_type['cyb']:
                    if param["品种"] == gb.gp_kind['A']:
                        market = gb.sz_A
                    elif param["品种"] == gb.gp_kind['B']:
                        market = gb.sz_B
                    else:
                        raise Exception("未知市场类型")
                elif param["证券类型"] == gb.stk_type['jj'] or param["证券类型"] == gb.stk_type['zq']:
                    market = gb.sz_A
                elif param["证券类型"] == gb.stk_type['kzhz'] or param["证券类型"] == gb.stk_type['gz'] \
                        or param["证券类型"] == gb.stk_type['gsz'] or param["证券类型"] == gb.stk_type['qyz'] \
                        or param["证券类型"] == gb.stk_type['kjhz']:
                    market = gb.sz_A    
                else:
                    raise Exception("未知市场类型")
            #股转
            elif param["市场"] == gb.gp_market["gz"]:
                if param["品种"] == gb.gp_kind['A']:
                    market = gb.gz_A
                elif param["品种"] == gb.gp_kind['B']:
                    market = gb.gz_B
                elif param["品种"] == gb.gp_kind['ZQ']:
                    market = gb.gz_A
                else:
                    raise Exception("未知市场类型")
            # 市场京
            elif param["市场"] == gb.gp_market["j"]:
                if param["品种"] == gb.gp_kind['JA']:
                    market = gb.j_A
                else:
                    raise Exception("未知市场类型")
            #港股通
            elif param["市场"] == gb.gp_market["hgt"]:
                    market = gb.hgt
            elif param["市场"] == gb.gp_market["sgt"]:
                    market = gb.sgt
            else:
                print("没有找到对应的市场-------",market)
            return market
        else:
            raise Exception("证券市场为空！")

    def init_JZJY(self, market, orderstatus, securityType,stktype,stkfc):
        """
        初始化入参数据，并返回对应的值
        """
        try:
            # 初始化账号
            custid = getcustid.get_custid(market, orderstatus)
            if stktype == '科创板':
                securityType = '科创板'
            elif stktype == '创业板':
                securityType = '创业板'
            else:
                securityType =securityType
            # 初始化证券-判断股转市场
            if market in ('6','7'):
                if stkfc == '基础层' and securityType == 'A股' or securityType == 'B股':
                    stkfc = '0'
                # elif securityType == '京A' or stkfc == '基础层' or stkfc == '' or stkfc == '创新层':
                #     stkfc = '2'
                elif securityType == '两网退市可转债':
                    stkfc = '3'
                else:
                    stkfc = '1'
                stkcode = getstkcode.get_gzstkcode(market, stkfc)
            elif stkfc.find('债券固收') > -1:
                print('-----债券固收------',market, securityType,stkfc)
                stkcode = getstkcode.get_bondstkcode_gs(market, securityType,stkfc)
            #非股转市场
            else:
                if securityType == '黄金ETF' or securityType == '单市场股票ETF' or securityType == '债券ETF' or securityType == '货币ETF' or securityType == '财务分级LOF母基金' or securityType == 'LOF' or securityType == '基础设施基金':
                   stkcode = getstkcode.get_fundstkcode('', market, securityType)
                # elif securityType == '国债' or securityType == '可交换债' or securityType == '可转换债' or securityType == '企业债' or securityType == '公司债':
                elif securityType.find('债') > -1:
                   stkcode = getstkcode.get_bondstkcode(market, securityType)
                else:
                    stkcode = getstkcode.get_stkcode('', market, securityType)
                    # print(stkcode)
            stkcode = pubfun.delete_strip(stkcode)
            # 证券名称
            sql = "select stkname from stktrd where stkcode = '%s'"%(stkcode)
            ret = conDB.sql_select(sql, 'JZJY')
            stkname =pubfun.delete_strip(str(ret[0][0]))
            # 查询股东代码
            secuid = self.get_db_secuid(custid, market)
            # print(secuid)
            # 查询 机构代码
            orgid = self.get_db_orgid(custid)
            # print(orgid)

            print("<客户代码：", custid ,'>',"<证券代码：", stkcode ,'>',"<证券名称：", stkname ,'>',"<机构：", orgid +'>',
                   "<股东代码：", secuid+'>',"<成交策略：", orderstatus+'>',"<品种：", securityType, '>')

            resp = {}
            resp['custid'] = custid
            resp['stkcode'] = stkcode
            resp['stkname'] = stkname
            resp['orgid'] = orgid
            resp['market'] = market
            resp['secuid'] = secuid
            resp['result'] = ''


        except Exception as e:
            logger.info("数据异常：" + str(e))
            resp = {}
            resp['result'] = 'NG'

        return resp

    def init_JZJYDZ(self, market, orderstatus, securityType,stktype,stkfc):
        """
        初始化入参数据，并返回对应的值
        """
        try:
            # 初始化账号
            custid = getcustid.get_custidDZ(market, orderstatus)
            print('custid ok')
            if stktype == '科创板':
                securityType = '科创板'
            elif stktype == '创业板':
                securityType = '创业板'
            else:
                securityType =securityType
            # 初始化证券-判断股转市场
            if market in ('6','7'):
                if stkfc == '基础层' and securityType == 'A股' or securityType == 'B股':
                    stkfc = '0'
                # elif securityType == '京A' or stkfc == '基础层' or stkfc == '' or stkfc == '创新层':
                #     stkfc = '2'
                elif securityType == '两网退市可转债':
                    stkfc = '3'
                else:
                    stkfc = '1'
                stkcode = getstkcode.get_gzstkcode(market, stkfc)
            elif stkfc == '债券固收':
                print('-----债券固收------',market, securityType,stkfc)
                stkcode = getstkcode.get_bondstkcode_gs(market, securityType,stkfc)
            #非股转市场
            else:
                if securityType == '黄金ETF' or securityType == '单市场股票ETF' or securityType == '债券ETF' or securityType == '货币ETF' or securityType == '财务分级LOF母基金' or securityType == 'LOF' or securityType == '基础设施基金':
                    stkcode = getstkcode.get_fundstkcode('', market, securityType)
                # elif securityType == '国债' or securityType == '可交换债' or securityType == '可转换债' or securityType == '企业债' or securityType == '公司债':
                elif securityType.find('债') > -1:
                    stkcode = getstkcode.get_bondstkcode(market, securityType)
                else:
                    stkcode = getstkcode.get_stkcode('', market, securityType)
                    # print(stkcode)
            stkcode = pubfun.delete_strip(stkcode)
            # 证券名称
            sql = "select stkname from stktrd where stkcode = '%s'"%(stkcode)
            ret = conDB.sql_select(sql, 'JZJY')
            stkname =pubfun.delete_strip(str(ret[0][0]))
            # 查询股东代码
            secuid = self.get_db_secuid(custid, market)
            # print(secuid)
            # 查询 机构代码
            orgid = self.get_db_orgid(custid)
            # print(orgid)

            print("<客户代码：", custid ,'>',"<证券代码：", stkcode ,'>',"<证券名称：", stkname ,'>',"<机构：", orgid +'>',
                   "<股东代码：", secuid+'>',"<成交策略：", orderstatus+'>',"<品种：", securityType, '>')

            resp = {}
            resp['custid'] = custid
            resp['stkcode'] = stkcode
            resp['stkname'] = stkname
            resp['orgid'] = orgid
            resp['market'] = market
            resp['secuid'] = secuid
            resp['result'] = ''


        except Exception as e:
            logger.info("数据异常：" + str(e))
            resp = {}
            resp['result'] = 'NG'

        return resp

    def init_JZJYDZlimit(self, market, orderstatus, securityType,stktype,stkfc):
        """
        初始化入参数据，并返回对应的值
        """
        try:
            # 初始化账号
            if market == '1':
                custid = '1653100530'
                if stktype == '科创板':
                    stkcode = '688158'
                else:
                    stkcode = '600372'
            else:
                custid = '1647043210'
                if stktype == '创业板':
                    stkcode = '300005'
                else:
                    stkcode = '000001'



            # 证券名称
            sql = "select stkname from stktrd where stkcode = '%s'"%(stkcode)
            ret = conDB.sql_select(sql, 'JZJY')
            stkname =pubfun.delete_strip(str(ret[0][0]))
            # 查询股东代码
            secuid = self.get_db_secuid(custid, market)
            # print(secuid)
            # 查询 机构代码
            orgid = self.get_db_orgid(custid)
            # print(orgid)

            print("<客户代码：", custid ,'>',"<证券代码：", stkcode ,'>',"<证券名称：", stkname ,'>',"<机构：", orgid +'>',
                   "<股东代码：", secuid+'>',"<成交策略：", orderstatus+'>',"<品种：", securityType, '>')

            resp = {}
            resp['custid'] = custid
            resp['stkcode'] = stkcode
            resp['stkname'] = stkname
            resp['orgid'] = orgid
            resp['market'] = market
            resp['secuid'] = secuid
            resp['result'] = ''


        except Exception as e:
            logger.info("数据异常：" + str(e))
            resp = {}
            resp['result'] = 'NG'

        return resp

    def init_GGTJZJY(self, market, orderstatus):
        """
        初始化港股通入参数据，并返回对应的值
        """
        try:
            # 初始化账号
            custid = getcustid.get_custid(market, orderstatus)
            # 初始化证券
            stkcode = getstkcode.get_ggtstkcode(market)
            # print(stkcode)
            stkcode = pubfun.delete_strip(stkcode)
            # 查询股东代码
            secuid = self.get_db_secuid(custid, market)
            # print(secuid)
            # 查询 机构代码
            orgid = self.get_db_orgid(custid)
            # print(orgid)

            print("<客户代码：", custid, '>', "<证券代码：", stkcode, '>' + "<机构：", orgid + '>',
                  "<股东代码：", secuid + '>', "<成交策略：", orderstatus + '>','<业务类型：集中港股通买卖>')
            resp = {}
            resp['custid'] = custid
            resp['stkcode'] = stkcode
            resp['orgid'] = orgid
            resp['market'] = market
            resp['secuid'] = secuid
            resp['result'] = ''

        except Exception as e:
            logger.info("数据异常：" + str(e))
            resp = {}
            resp['result'] = 'NG'

        return resp

    def init_GGTVOTEJZJY(self, market, orderstatus, trtype, bstype, ordertype):
        """
        初始化港股通投票和公司行为申报入参数据，并返回对应的值
        """
        try:
            if trtype == '公司行为申报' and bstype == '公司收购' and ordertype == '撤销':
                sql = "select top 1 custid,stkcode,gsxwdm as gsxwcode from run..hgt_orderrec_fjy where bsflag='4a' and market='%s' and operdate=convert(varchar(100),getdate(),112);" % (market)
                print(sql)
                result = conDB.sql_select(sql, 'JZJY')
                custid = pubfun.delete_strip(str(result[0][0]))
                stkcode = pubfun.delete_strip(str(result[0][1]))
                gsxwcode = pubfun.delete_strip(str(result[0][2]))
                secuid = self.get_db_secuid(custid, market)
                orgid = self.get_db_orgid(custid)
            elif trtype == '公司行为申报' and bstype == '公开招股' and ordertype == '撤销':
                sql = "select top 1 custid,stkcode,gsxwdm as gsxwcode from run..hgt_orderrec_fjy where bsflag='4b' and market='%s' and operdate=convert(varchar(100),getdate(),112);" % (market)
                print(sql)
                result = conDB.sql_select(sql, 'JZJY')
                custid = pubfun.delete_strip(str(result[0][0]))
                stkcode = pubfun.delete_strip(str(result[0][1]))
                gsxwcode = pubfun.delete_strip(str(result[0][2]))
                secuid = self.get_db_secuid(custid, market)
                orgid = self.get_db_orgid(custid)
            elif trtype == '公司行为申报' and bstype == '供股行权' and ordertype == '撤销':
                sql = "select top 1 custid,stkcode,gsxwdm as gsxwcode from run..hgt_orderrec_fjy where bsflag='4c' and market='%s' and operdate=convert(varchar(100),getdate(),112);" % (market)
                print(sql)
                result = conDB.sql_select(sql, 'JZJY')
                custid = pubfun.delete_strip(str(result[0][0]))
                stkcode = pubfun.delete_strip(str(result[0][1]))
                gsxwcode = pubfun.delete_strip(str(result[0][2]))
                secuid = self.get_db_secuid(custid, market)
                orgid = self.get_db_orgid(custid)
            elif trtype == '公司行为申报' and bstype == '红利选择权' and ordertype == '撤销':
                sql = "select top 1 custid,stkcode,gsxwdm as gsxwcode from run..hgt_orderrec_fjy where bsflag='4d' and market='%s' and operdate=convert(varchar(100),getdate(),112);" % (market)
                print(sql)
                result = conDB.sql_select(sql, 'JZJY')
                custid = pubfun.delete_strip(str(result[0][0]))
                stkcode = pubfun.delete_strip(str(result[0][1]))
                gsxwcode = pubfun.delete_strip(str(result[0][2]))
                secuid = self.get_db_secuid(custid, market)
                orgid = self.get_db_orgid(custid)
            else:
                # 初始化账号
                custid = getcustid.get_custid(market, orderstatus)
                # 查询股东代码
                secuid = self.get_db_secuid(custid, market)
                # print(secuid)
                # 查询 机构代码
                orgid = self.get_db_orgid(custid)
                # print(orgid)
                # 初始化证券
                # stkcode = getstkcode.get_ggtvotestkcode(market,trtype,bstype)
                # # print(stkcode)
                # stkcode = pubfun.delete_strip(stkcode)
                # 查询 证券代码、公告编号、议案编号
                if trtype == '投票申报':
                    sql = "SELECT stkcode,fzdm1 as noticeno,fzdm2 as vid FROM  run..hgt_tzxx where market='%s' and tzlb in ('H06','H12') and fzdm1!='' and fzdm2!='' and tzrq=convert(varchar(100),getdate(),112) and stkcode in (select stkcode from run..stktrd);"  % (market)
                    print("****港股通投票和公司行为申报证券代码sql：", sql)
                    result = conDB.sql_select(sql, 'JZJY')
                    stkcode = pubfun.delete_strip(str(result[0][0]))
                    noticeno = pubfun.delete_strip(str(result[0][1]))
                    vid = pubfun.delete_strip(str(result[0][2]))
                    print("<客户代码：", custid, '>', "<市场：", market, '>' + "<证券代码：", stkcode, '>' + "<机构：", orgid + '>',
                          "<股东代码：", secuid + '>', "<业务类型：", trtype + '>', "<交易类型：", bstype + '>', "<委托方式：",
                          ordertype + '>',
                          "<公告编号：", noticeno + '>', "<议案编号：", vid + '>')

                #  查询 证券代码、公司行为代码
                else:
                    if bstype == '公司收购':
                        sql = "select stkcode,gsxwdm as gsxwcode from run..hgt_tzxx where market='%s' and tzlb in ('H07','H08','H09','H13','H14') and gsxwdm!='' and tzrq=convert(varchar(100),getdate(),112);"  % (market)
                    elif bstype == '公开招股':
                        sql = "select stkcode,gsxwdm as gsxwcode from run..hgt_tzxx where market='%s' and tzlb='H14' and gsxwdm!='' and tzrq=convert(varchar(100),getdate(),112);" % (market)
                    elif bstype == '供股行权':
                        sql = "select stkcode,gsxwdm as gsxwcode from run..hgt_tzxx where market='%s' and tzlb='H14' and gsxwdm!='' and tzrq=convert(varchar(100),getdate(),112);" % (market)
                    elif bstype == '红利选择权':
                        sql = "select stkcode,gsxwdm as gsxwcode from run..hgt_tzxx where market='%s' and tzlb in ('H07','H08','H09','H13','H14')  and gsxwdm!='' and tzrq=convert(varchar(100),getdate(),112);" % (market)
                    else:
                        sql = "select stkcode,gsxwdm as gsxwcode from run..hgt_tzxx where market='%s' and tzlb in ('H07','H08','H09','H13','H14')  and gsxwdm!='' and tzrq=convert(varchar(100),getdate(),112);" % (market)
                    print("****港股通投票和公司行为申报证券代码sql：", sql)
                    result = conDB.sql_select(sql, 'JZJY')
                    stkcode = pubfun.delete_strip(str(result[0][0]))
                    gsxwcode = pubfun.delete_strip(str(result[0][1]))
                    print("<客户代码：", custid, '>', "<市场：", market, '>' + "<证券代码：", stkcode, '>' + "<机构：", orgid + '>',
                          "<股东代码：", secuid + '>', "<业务类型：", trtype + '>', "<交易类型：", bstype + '>', "<委托方式：",
                          ordertype + '>', "<公司行为代码：", gsxwcode + '>')

            resp = {}
            resp['custid'] = custid
            resp['stkcode'] = stkcode
            resp['orgid'] = orgid
            resp['market'] = market
            resp['secuid'] = secuid
            resp['trtype'] = trtype
            resp['bstype'] = bstype
            resp['ordertype'] = ordertype
            if trtype == '投票申报':
                resp['noticeno'] = noticeno
                resp['vid'] = vid
            else:
                resp['gsxwcode'] = gsxwcode
            resp['result'] = ''

        except Exception as e:
            logger.info("数据异常：" + str(e))
            resp = {}
            resp['result'] = 'NG'

        return resp

    def init_posi(self, secuid, fundid, custid, stkcode, posi, orgid, market) -> object:
        """
        初始化持仓
        """
        sql = "delete from stkasset where custid='%s'" % custid
        conDB.sql_dml(sql, 'JZJY')
        if custid and market:
            sql = "select seat from secuid where custid='%s' and market='%s'" % (custid, market)
            result = conDB.sql_select(sql, 'JZJY')
            seat = result[0][0]
            # logger.info("seat=" + seat)

        if ',' in stkcode:
            stk = stkcode.replace('(', '')
            stk = stk.replace(')', '')
            stk = stk.replace(' ', '')
            stk = stk.split(',')
            for item in stk:
                # logger.info("***当前证券代码为： " + item)
                sql = "insert into stkasset select a.serverid,a.custid,a.orgid,b.fundid,'0' as moneytype,a.market,a.secuid,'%s' as seat,'%s' AS stkcode,'%s' AS stklastbal,'%s' AS stkbal,'%s' AS stkavl,0,0,0,0,0,0,0,0,0,0,'%s' AS stkdiff,0,0,0,0,0,0,%s*1.00 as lastbuycost,%s*1.00 as lastprofitcost,%s*1.00 as buycost,%s*1.00 as profitcost,%s*1.00 as mktval,0,0,0,0,0.00,0,0,0,0,0,0 from secuid a inner join fundinfo b on a.custid=b.custid  where b.custid='%s' AND a.market='%s' " % (
                    seat, item, posi, posi, posi, posi, posi, posi, posi, posi, posi, custid, market)
                conDB.sql_dml(sql, 'JZJY')
            print(sql)
        else:
            sql = "insert into stkasset select a.serverid,a.custid,a.orgid,b.fundid,'0' as moneytype,a.market,a.secuid,'%s' as seat,'%s' AS stkcode,'%s' AS stklastbal,'%s' AS stkbal,'%s' AS stkavl,0,0,0,0,0,0,0,0,0,0,'%s' AS stkdiff,0,0,0,0,0,0,%s*1.00 as lastbuycost,%s*1.00 as lastprofitcost,%s*1.00 as buycost,%s*1.00 as profitcost,%s*1.00 as mktval,0,0,0,0,0.00,0,0,0,0,0,0 from secuid a inner join fundinfo b on a.custid=b.custid  where b.custid='%s' AND a.market='%s' " % (
                seat, stkcode, posi, posi, posi, posi, posi, posi, posi, posi, posi, custid, market)
            conDB.sql_dml(sql, 'JZJY')
            print(sql)




    def get_securight(self,securitytype,market):
        """
        权限值
        :param param:
        :return:
        """
        if market in('5','S'):
            securight = str('0s')
        else:
            if securitytype == "科创板":
                securight = str('2C')
            elif securitytype == "创业板":
                securight = str('2k')
            elif securitytype == "债券":
                securight = str('0v,2E,2l,0h,0N')
            elif securitytype == "基金":
                securight = str('0k,0^,1n')
            elif securitytype == "股转AB":
                securight = str('2h,2i,2j,0N')
            elif securitytype.find("京") > -1:
                securight = str('2j')
            elif securitytype == "ETF":
                securight = str('0w')
            elif securitytype == "打新":
                securight = str('2C,2k,2l')
            else:
                securight = ''

        # print("<证券类型:", securitytype,'>')

        return securight

    def get_fundid_sr(self,custid):
        """
        获取双融 资金账号
        :param custid:
        :return:
        """
        sql = "select fundid as FUNDID from fundinfo where custid='%s' and specialkind like '%%S%%'" %(custid)
        print(sql)
        ret = conDB.sql_select(sql,'RZRQ')
        fundid = ret[0][0]

        return fundid


    def init_setaccout(self,custid,secuid,securitytype,fundright,market):
        """
        初始化账号权限
        :param custid:
        :param secuid:
        :param securight:
        :param fundright:
        :param market:
        :return:
        """
        # print(securitytype)
        securight = self.get_securight(securitytype,market)
        print("初始化账号权限：",securitytype,securight)
        orgid = self.get_db_orgid(custid)
        # orgid=''
        status = '0'
        if market != '' and market != None:
            # logger.info("有market-------------")
            market = str(market).strip()
        else:
            print("market----为空---------")

        if securight != '':
            # delete data from fundrightvalid
            delSql = "delete from fundrightvalid where custid='%s' and secuid='%s'" % (custid, secuid)
            conDB.sql_dml(delSql,"JZJY")
            # get some data from secuid
            if market != '':
                selectSql = "select serverid,orgid,market,securight from secuid where custid='%s' and secuid='%s' and market ='%s'" % (
                custid, secuid, market)
            else:
                selectSql = "select serverid,orgid,market,securight from secuid where custid='%s' and secuid='%s'" % (
                custid, secuid)
                conDB.sql_select(selectSql,"JZJY")

            try:
                oldSecuright = securight.strip()
            except Exception as e:
                oldSecuright = ""

            securightList = oldSecuright.split(",") + securight.split(",")
            securightList = [item for item in securightList if len(item) != 0]
            securightList = list(set(securightList))
            securightList = [i for i in securightList if not i.startswith('-')]
            delsecurightList = [i for i in securightList if i.startswith('-')]
            if len(delsecurightList) > 0:
                for delsecuright in delsecurightList:
                    if delsecuright.lstrip('-') in securightList:
                        securightList = securightList.remove(delsecuright.lstrip('-'))

            # update data
            sql = "update secuid set securight='%s' where custid='%s' and secuid='%s'" % (
            ",".join(securightList), custid, secuid)
            # sql = "update secuid set securight='' where custid='1653032985' and secuid='0000055555'"
            print('',sql)
            conDB.sql_dml(sql,"JZJY")
            sysdate = datetime.now() - timedelta(days=int(1))
            sysdate = sysdate.strftime("%Y%m%d")
            # logger.info("*****获取前一天日期 : " + sysdate)
            for item in securightList:
                inSql = "insert into fundrightvalid values('%s', '%s', '0', '%s', '%s', '%s', '%s','%s','%s','30001231','','%s','')" % (
                5, orgid, custid, market, secuid, item, sysdate, sysdate, sysdate)
                conDB.sql_dml(inSql ,"JZJY")

        if fundright != "":
            sql = "select fundright from fundinfo where custid='%s'" % custid
            ret = conDB.sql_select(sql,"JZJY")
            try:
                oldFundright = fundright
            except Exception as e:
                oldFundright = ""
            fundrightList = oldFundright.split(",") + fundright.split(",")
            fundrightList = [item for item in fundrightList if len(item) != 0]
            fundrightList = list(set(fundrightList))

        if fundright != "" and status == "":
            sql = "update fundinfo set fundright='%s' where custid='%s'" % (",".join(fundrightList), custid)
            conDB.sql_dml(sql, "JZJY")
        if fundright == "" and status != "":
            sql = "update fundinfo set status='%s' where custid='%s'" % (status, custid)
            conDB.sql_dml(sql, "JZJY")
        if fundright != "" and status != "":
            sql = "update fundinfo set fundright='%s',status='%s' where custid='%s'" % (
            ",".join(fundrightList), status, custid)
            conDB.sql_dml(sql, "JZJY")
        #
        # if fundlimit != '':
        #     fundlimit = ['', fundlimit[1:3]][fundlimit[0] == '+']
        #     sql = "update fundinfo set fundlimit = '{0}' where custid = '{1}'".format(fundlimit, custid)
        #     conDB.sql_dml(sql, "JZJY")
        #     # logger.info("*****sql is : " + sql)

    def init_fund(self, fund, fundid, moneytype):
        """
        初始化资金
        """
        sql = "update fundasset set fundlastbal='%s',fundavl='%s', fundbal='%s', fundfrz='0',fundbuy='0',fundsale='0', fundflag='1',creditbal='0',creditbuysale='0',marketvalue='0',fundbuysale='0',fundavlprefrz='0' where fundid='%s' and moneytype='%s'" % (
            fund, fund, fund, fundid, moneytype)
        print('初始化资金sql:',sql)
        conDB.sql_dml(sql, 'JZJY')

    def select_ordertype(self, ordertype, market, securityType ,bstype):
        """
        选择委托类型：限价/市价/盘后
        """
        # 定义全局变量
        self.app = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=20)
        self.win = self.app.window(title_re='申万宏源金融终端')
        # 报价坐标
        if bstype == '卖出' or bstype == '卖出撤单':
            typecoordinate = self.win.child_window(class_name='AfxWnd42', found_index=0).rectangle()
        else:
            typecoordinate = self.win.child_window(class_name='AfxWnd42', found_index=1).rectangle()
        # time.sleep(0.5)
        if ordertype not in ("限价委托","限价盘","增强限价盘"):
            mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.top + 5))
            time.sleep(1)
            if market == '1' and securityType == '科创板':
                if ordertype == '五档即成剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
                elif ordertype == '五档即成转限价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 54))
                elif ordertype == '对方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 72))
                elif ordertype == '本方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 90))
                elif ordertype == '盘后定价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 108))
                else:
                    print("没有适配科创板的委托类型")
            elif market == '1' or market == '3' and securityType != '科创板' or market == 'B':
                if ordertype == '五档即成剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 72))
                elif ordertype == '五档即成转限价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 90))
                elif ordertype == '对方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
                elif ordertype == '本方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 54))
                elif ordertype == '盘后定价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 108))
                else:
                    print("没有适配的委托类型")
                    # mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 18))
            elif market == '0':
                if ordertype == '对方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
                elif ordertype == '本方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 54))
                elif ordertype == '即时成交剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 72))
                elif ordertype == '五档即成剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 90))
                elif ordertype == '全额成交或撤销':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 108))
                elif ordertype == '盘后定价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 126))
                else:
                    print("没有适配的委托类型")
            elif market in ('S', '5'):
                if ordertype == '竞价限价盘':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
            else:
                print("限价委托")

    def select_NHGordertype(self, ordertype, market, securityType ,bstype):
        """
        选择委托类型：限价/市价/盘后
        """
        # 定义全局变量
        self.app = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=20)
        self.win = self.app.window(title_re='申万宏源金融终端')
        # 报价坐标
        if bstype == '卖出' or bstype == '卖出撤单':
            typecoordinate = self.win.child_window(class_name='AfxWnd42', found_index=0).rectangle()
        else:
            typecoordinate = self.win.child_window(class_name='AfxWnd42', found_index=1).rectangle()
        # time.sleep(0.5)
        if ordertype not in ("限价委托","限价盘","增强限价盘"):
            mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.top + 5))
            time.sleep(1)
            if market == '1' and securityType == '科创板':
                if ordertype == '五档即成剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
                elif ordertype == '五档即成转限价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 54))
                elif ordertype == '对方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 72))
                elif ordertype == '本方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 90))
                elif ordertype == '盘后定价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 108))
                else:
                    print("没有适配科创板的委托类型")
            elif market == '1' or market == '3' and securityType != '科创板' or market == 'B':
                if ordertype == '五档即成剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
                elif ordertype == '五档即成转限价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 54))

                else:
                    print("没有适配的委托类型")
                    # mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 18))
            elif market == '0':
                if ordertype == '对方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
                elif ordertype == '本方最优价格':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 54))
                elif ordertype == '即时成交剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 72))
                elif ordertype == '五档即成剩撤':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 90))
                elif ordertype == '全额成交或撤销':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 108))
                elif ordertype == '盘后定价':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 126))
                else:
                    print("没有适配的委托类型")
            elif market in ('S', '5'):
                if ordertype == '竞价限价盘':
                    mouse.click(button='left', coords=(typecoordinate.left + 5, typecoordinate.bottom + 36))
            else:
                print("限价委托")

    def select_ordertype_new(self, ordertype):
        """
        选择委托类型：限价/市价
        """
        # 定义全局变量
        self.app = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=20)
        self.win = self.app.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 选择报价方式
        if ordertype !='限价委托':
            # 点击下拉菜单
            self.AutoMainWin.ComboBoxControl(Name='交易方式:').Click()
            if ordertype == '五档即成剩撤':
                self.AutoMainWin.ListItemControl(Name='五档即成剩撤').Click()
            elif ordertype == '五档即成转限价':
                self.AutoMainWin.ListItemControl(Name='五档即成转限价').Click()
            elif ordertype == '对方最优价格':
                self.AutoMainWin.ListItemControl(Name='对方最优价格').Click()
            elif ordertype == '本方最优价格':
                self.AutoMainWin.ListItemControl(Name='本方最优价格').Click()
            else:
                print("没有适配的委托类型")
        else:
            print("限价委托")

    def get_today_entrust(self,custid,sno):
        """
        DB当日委托解析
        :param custid:
        :param sno:
        :return:
        """
        sql = "select ordersno,reporttime,operdate,opertime,stkcode,stkname,orderprice,orderqty,matchqty from orderrec where custid = %s and ordersno=%s" % (
        custid, sno)
        print(sql)
        ret = conDB.sql_select(sql,'JZJY')

        opertime = str(ret[0][3])
        reporttime = str(ret[0][1])
        if len(opertime) == 7:
            opertime ='0' + opertime[0:5]
        elif len(opertime) == 8:
            opertime = opertime[0:6]
        if len(reporttime) == 7:
            reporttime = '0' + reporttime[0:5]
        elif len(reporttime) == 8:
            reporttime = reporttime[0:6]

        resp = {}
        resp['委托编号'] = str(ret[0][0])
        resp['报盘时间'] = reporttime
        resp['委托日期'] = ret[0][2]
        resp['委托时间'] = opertime
        resp['证券代码'] = ret[0][4].replace(' ','')
        resp['证券名称'] = ret[0][5].replace(' ','')
        resp['委托价格'] = str(ret[0][6])
        resp['委托数量'] = str(ret[0][7])
        resp['成交数量'] = str(ret[0][8])

        print('*** SQL当日委托 ***:', resp)
        return resp

    def get_today_match(self, custid, sno):
        """
        DB当日成交解析
        :param custid:
        :param sno:
        :return:
        """
        sql = "select stkcode,stkname,ordersno,orderprice,orderqty,matchprice, matchqty, matchamt,matchtime,secuid,market,matchcode from match where matchtype ='0' and custid=%s and ordersno =%s" % (custid,sno)
        ret = conDB.sql_select(sql, 'JZJY')
        matchtime = str(ret[0][8])
        if len(matchtime) == 7:
            matchtime = '0' + matchtime[0:5]
        elif len(matchtime) == 8:
            matchtime = matchtime[0:6]

        resp = {}
        resp['证券代码'] = str(ret[0][0]).replace(' ', '')
        resp['证券名称'] = str(ret[0][1]).replace(' ', '')
        resp['委托编号'] = str(ret[0][2])
        resp['委托价格'] = str(ret[0][3])
        resp['委托数量'] = str(ret[0][4])
        resp['成交价格'] = str(ret[0][5])
        resp['成交数量'] = str(ret[0][6])
        resp['成交金额'] = str(ret[0][7])
        resp['成交时间'] = matchtime
        resp['股东代码'] = str(ret[0][9])
        resp['交易市场'] = str(ret[0][10])
        resp['成交编号'] = str(ret[0][11])

        print('*** SQL当日成交 ***:', resp)
        return resp

    def get_all_holding(self, custid, stkcode,moneytype):
        """
        获取资金和股份
        :param custid:
        :param moneytype:
        :return:
        """
        sql = 'select fundbal,fundavl from fundasset where custid = %s and moneytype = %s' % (custid, moneytype)
        ret = conDB.sql_select(sql, 'JZJY')
        sql2 = 'select a.stkcode, b.stkname,a.stkavl,a.buycost,a.stkbuy,a.stksale, a.stkuncomebuy,a.stkuncomesale from stkasset as a ,stktrd as b where a.stkcode=b.stkcode and  custid=%s and a.stkcode=%s' % (custid,stkcode)
        ret2 = conDB.sql_select(sql2, 'JZJY')

        resp = {}
        if ret != 0 and ret2 != 0:
            resp['总资产'] = str(ret[0][0])
            resp['可用'] = str(ret[0][1])
            resp['证券代码'] = ret2[0][0].replace(' ','')
            resp['证券名称'] = ret2[0][1].replace(' ','')
            resp['持仓'] = str(ret2[0][2])
            resp['成本'] = str(ret2[0][3])
            resp['买入冻结'] = str(ret2[0][4])
            resp['卖出冻结'] = str(ret2[0][5])
            resp['在途买入'] = str(ret2[0][6])
            resp['在途卖出'] = str(ret2[0][7])
            print("*** SQL我的持仓 ***:",resp)
            return resp
        else:
            raise Exception("查询资金或证券有误")

    def get_today_ggtentrust(self,custid,sno):
        """
        DB港股通当日委托解析
        :param custid:
        :param sno:
        :return:
        """
        sql = "select ordersno,reporttime,operdate, opertime ,stkcode,stkname,orderprice,orderqty,matchqty from hgt_orderrec where custid = %s and ordersno =%s" % (custid,sno)
        ret = conDB.sql_select(sql,'JZJY')

        opertime = str(ret[0][3])
        reporttime = str(ret[0][1])
        if len(opertime) == 7:
            opertime ='0' + opertime[0:5]
        elif len(opertime) == 8:
            opertime = opertime[0:6]
        if len(reporttime) == 7:
            reporttime = '0' + reporttime[0:5]
        elif len(reporttime) == 8:
            reporttime = reporttime[0:6]

        resp = {}
        resp['委托编号'] = str(ret[0][0])
        resp['报盘时间'] = reporttime
        resp['委托日期'] = ret[0][2]
        resp['委托时间'] = opertime
        resp['证券代码'] = ret[0][4].replace(' ','')
        resp['证券名称'] = ret[0][5].replace(' ','')
        resp['委托价格'] = str(ret[0][6])
        resp['委托数量'] = str(ret[0][7])
        resp['成交数量'] = str(ret[0][8])

        print('*** SQL当日委托 ***:', resp)
        return resp

    def get_today_ggtmatch(self,sno,stkcode,ordertype):
        """
        DB港股通当日委托解析
        :param custid:
        :param sno:
        :return:
        """
        today = datetime.now().strftime('%Y%m%d')
        if ordertype == "部成":
            sql = "select trddate,secuid,bsflag,ordersno,orderid,market,stkcode,stkname,matchtime,matchcode,matchprice, matchqty, matchamt, matchtype,orderqty,orderprice from hgt_match where matchtype ='1' and stkcode=%s and trddate=%s and ordersno=%s" % (stkcode, today, sno)
        else:
            sql = "select trddate,secuid,bsflag,ordersno,orderid,market,stkcode,stkname,matchtime,matchcode,matchprice, matchqty, matchamt, matchtype,orderqty,orderprice from hgt_match where matchtype ='0' and stkcode =%s and trddate=%s and ordersno=%s" % (stkcode, today, sno)
        # print(sql)
        ret = conDB.sql_select(sql, 'JZJY')
        print(ret)
        matchtime = str(ret[0][8])
        if len(matchtime) == 7:
            matchtime ='0' + matchtime[0:5]
        elif len(matchtime) == 8:
            matchtime = matchtime[0:6]

        resp = {}
        resp["成交日期"] = str(ret[0][0])
        resp["股东代码"] = str(ret[0][1])
        resp["买卖标志"] = str(ret[0][2])
        resp['委托编号'] = str(ret[0][3])
        resp["申报合同序号"] = str(ret[0][4])
        resp['交易市场'] = str(ret[0][5])
        resp['证券代码'] = str(ret[0][6]).replace(' ','')
        resp['证券名称'] = str(ret[0][7]).replace(' ','')
        resp['成交时间'] = matchtime
        resp['成交编号'] = ret[0][9]
        resp['成交价格'] = str(ret[0][10])
        resp['成交数量'] = str(ret[0][11])
        resp['成交金额'] = str(ret[0][12])
        resp['委托数量'] = str(ret[0][14])
        resp['委托价格'] = str(ret[0][15])

        print('*** SQL港股通当日成交 ***:', resp)
        return resp

    def get_today_ggtvoteentrust(self,custid,sno,trtype):
        """
        DB港股通投票申报和公司行为申报当日委托解析
        :param custid:
        :param sno:
        :return:
        """
        if trtype == '投票申报':
            sql = "select ordersno,reporttime,operdate, opertime,stkcode,stkname,voteagree,voteagainst,votecancel,noticeno,vid from run..hgt_orderrec_fjy where custid = %s and ordersno =%s and operdate=convert(varchar(100),getdate(),112)" % (
            custid, sno)
            ret = conDB.sql_select(sql, 'JZJY')

            opertime = str(ret[0][3])
            reporttime = str(ret[0][1])
            if len(opertime) == 7:
                opertime = '0' + opertime[0:5]
            elif len(opertime) == 8:
                opertime = opertime[0:6]
            if len(reporttime) == 7:
                reporttime = '0' + reporttime[0:5]
            elif len(reporttime) == 8:
                reporttime = reporttime[0:6]

            resp = {}
            resp['委托编号'] = str(ret[0][0])
            resp['报盘时间'] = reporttime
            resp['委托日期'] = str(ret[0][2])
            resp['委托时间'] = opertime
            resp['证券代码'] = ret[0][4].replace(' ', '')
            resp['证券名称'] = ret[0][5].replace(' ', '')
            resp['赞成票数'] = str(ret[0][6])
            resp['反对票数'] = str(ret[0][7])
            resp['弃权票数'] = str(ret[0][8])
            resp['议案编号'] = str(ret[0][10])

            print('*** SQL当日委托 ***:', resp)
            return resp
        else:
            sql = "select ordersno,reporttime,operdate,opertime,stkcode,stkname,orderqty,gsxwdm,bsflag,orderid from run..hgt_orderrec_fjy where custid = %s and ordersno =%s and operdate=convert(varchar(100),getdate(),112)" % (
            custid, sno)
            ret = conDB.sql_select(sql, 'JZJY')

            opertime = str(ret[0][3])
            reporttime = str(ret[0][1])
            if len(opertime) == 7:
                opertime ='0' + opertime[0:5]
            elif len(opertime) == 8:
                opertime = opertime[0:6]
            if len(reporttime) == 7:
                reporttime = '0' + reporttime[0:5]
            elif len(reporttime) == 8:
                reporttime = reporttime[0:6]

            resp = {}
            resp['委托编号'] = str(ret[0][0])
            resp['报盘时间'] = reporttime
            resp['委托日期'] = str(ret[0][2])
            resp['委托时间'] = opertime
            resp['证券代码'] = ret[0][4].replace(' ','')
            resp['证券名称'] = ret[0][5].replace(' ','')
            resp['申报数量'] = str(ret[0][6])
            resp['公司行为代码'] = str(ret[0][7])
            resp['申报序号'] = str(ret[0][9])

            print('*** SQL当日委托 ***:', resp)
            return resp


    def init_newstock(self):
        """
        初始化新股新债数据
        :return:
        """
        # 初始化额度
        sql3 = "DELETE  from run..sgmktquota_sz;DELETE  from run..sgmktquota_sh;INSERT INTO run..sgmktquota_sh SELECT DISTINCT  a.serverid,a.custid,a.market, a.secuid,0,a.orgid,20000,30000, convert(VARCHAR(8),getdate(),112),'' FROM run..secuid a WHERE a.status = '0' AND a.market IN ('1') AND a.orgid != '0000' ;INSERT INTO run..sgmktquota_sz SELECT DISTINCT  a.serverid,a.custid,a.market, a.secuid,a.orgid,40000, convert(VARCHAR(8),getdate(),112),'' FROM run..secuid a WHERE a.status = '0' AND a.market IN ('0') AND a.orgid != '0000'"
        conDB.sql_dml(sql3,'JZJY')

        # 初始化新股新债数据
        sql = "delete from run..stkissue ;delete from run..stktrd where stkcode in ('787258','732859','733919','002999','304119','072541') ;delete from run..stock where stkcode in ('787258','732859','733919','002999','304119','072541');delete from run..stkprice where stkcode in ('787258','732859','733919','002999','304119','072541')"
        conDB.sql_dml(sql,'JZJY')

        sql2 = "INSERT INTO stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (5, '1', '732859', 'shxgtest', '603093', '1', convert(VARCHAR(8),getdate(),112), 10.12, 1000, 1, 20000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag)VALUES (5, '1', '732859', '603093', '732859', 'shxgtest', '0', '7', '0', 'F', 0, 0, 0, 0, 10.12, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 1000, 1, 1,1000000, 1, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1000, 0, 0, 0, 0, 0, '', '1');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright, othbusistatus)VALUES (5, '1', 732712, '732859', '603093', '732859', 'shxgtest', '0', '0', 'XKJ', 'F', 'N', 'N', '');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag) values( 5, '1', '732859', 0.000,0.000, 0.000, 10.12, 10.12, 0, 0.00, 0.00000000, '1');INSERT INTO stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (5, '1', '787258', 'kcbxg', '688399', '1', convert(VARCHAR(8),getdate(),112), 1, 500, 1, 10500);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag)VALUES (5, '1', '787258', '688258', '787258', 'kcbxg', 'W', '7', '0', 'F', 0, 0, 0, 0, 1, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 500, 1, 1,10500, 1, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 500, 0, 0, 0, 0, 0, '', '1');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright, othbusistatus)VALUES (5, '1', 787357, '787258', '688258', '787258', 'kcbxg', 'W', '0', 'XKJ', 'F', 'N', 'N', '');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag)values( 5, '1', '787258', 0.000,0.000, 0.000, 9, 9, 0, 0.00, 0.00000000, '1');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright, othbusistatus)VALUES (5, '0', 002999, '002999', '002999', '002999', 'szxgtest', '0', '0', 'XKJ', 'F', 'N', 'N', '');INSERT INTO stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (5, '0', '002999', 'szxgtest', '002999', '1',convert(VARCHAR(8),getdate(),112), 22.52, 500, 500, 20000);INSERT INTO stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag)VALUES (5, '0', '002999', '002999', '002999', 'szxgtest', '0', '7', '0', 'F', 0, 0, 22.52, 22.52, 22.52, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '1', '0', '0', '', 1, 1, '1', '1', 1, 500, 1, 1,20000, 500, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 100, 15000000, 15000000, 0, 0, 0, '', '1');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag)values (5, '0', '002999', 0.000,0.000, 0.000, 22.52, 22.52, 0, 0.00, 0.00000000, '1');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright, othbusistatus)VALUES (6, '0', 304119, '304119', '304119', '304119', '创测119', 'R', '0', 'XKJ', 'F', 'N', 'N', '');INSERT INTO stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (6, '0', '304119', '创测119', '304119', '1',convert(VARCHAR(8),getdate(),112), 11.190, 500, 500, 20000);INSERT INTO stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag)VALUES (6, '0', '304119', '304119', '304119', '创测119', '0', '7', '0', 'F', 0, 0, 11.190, 11.190, 11.190, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '1', '0', '0', '', 1, 1, '1', '1', 1, 500, 1, 1,20000, 500, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 100, 15000000, 15000000, 0, 0, 0, '', '1');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag) values (5, '0', '304119', 0.000,0.000, 0.000, 11.190, 11.190, 0, 0.00, 0.00000000, '1');INSERT INTO dbo.stock(serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright, othbusistatus, stkfc, stkfullname, swapflag, putbackflag, putbackcancelflag, isvie, marketmakerqty, voteassign, jysstktype) VALUES (5, '0', '072541', '072541', '072541', '072541', '鸿路发债', '8', '0', 'ZCFZ    ', 'F', 'N', 'N', '', ' ', '', ' ', ' ', ' ', ' ', 0, ' ', '   ');INSERT INTO dbo.stkprice(serverid, market, stkcode, closeprice, lastcloseprice, openprice, lastprice, highprice, lowprice, matchqty,matchamt, bondintr, mtkcalflag, xrprice) VALUES (5, '1', '072541 ', .000, .000, 100.000, 100.000, .000, .000, 0, .00, .00000000, '1', .000);insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag)values (5, '0', '072541', 0.000,0.000, 0.000, 11.190, 11.190, 0, 0.00, 0.00000000, '1');INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (7, '0', '072541', '鸿路发债', '072541', '1', convert(VARCHAR(8),getdate(),112), 100, 500, 100,9000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue,maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag,priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit,exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, jyssettmode,feestktype, stkattr,noprofit, voterights, dtosbond, marketmaxqty, marketminqty)VALUES (5, '0', '072541', '127007', '072541', '鸿路发债', '8', '7', '0', 'F', 0, 0, 100, 100, 100, '0', '0', 0, 0, '0', '0', 100, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 1, 10, 10, 1, 10000, 10, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1, 17335920, 0, 0, 0, 0, '', '0', '0', '8','','','','','','');INSERT INTO dbo.stock(serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel,stkright, othbusistatus, stkfc, stkfullname, swapflag, putbackflag, putbackcancelflag, isvie, marketmakerqty, voteassign, jysstktype) VALUES (5, '1', '733919', '733919', '733919', '733919', '苏银发债', '8', '0', 'ZCFZ ', 'F', 'N', 'N', '', ' ', '', ' ', ' ', ' ', ' ', 0, ' ', '   ');INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (7, '1', '733919', '苏银发债', '733919', '1', convert(VARCHAR(8),getdate(),112), 100, 500, 100,8000);INSERT INTO dbo.stkprice(serverid, market, stkcode, closeprice, lastcloseprice, openprice, lastprice, highprice, lowprice, matchqty,matchamt, bondintr, mtkcalflag, xrprice) VALUES (5, '1', '733919 ', .000, .000, 100.000, 100.000, .000, .000, 0, .00, .00000000, '1', .000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit,exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty,lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, jyssettmode, feestktype, stkattr, noprofit, voterights, dtosbond, marketmaxqty, marketminqty)VALUES (5, '1', '733919', '127007', '733919', '苏银发债', '8', '7', '0', 'F', 0, 0, 100, 100, 100, '0', '0', 0, 0, '0', '0', 100, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 1, 10, 10, 1, 10000, 10, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1, 17335920, 0, 0, 0, 0, '', '0', '0', '8','','','','','','')"

        return conDB.sql_dml(sql2,'JZJY')

    def init_newstockquota(self,custquota,kccustquota,custid,custquotasz):
        """
        初始化新股新债额度
        """
        sql= "update sgmktquota_sh  set custquota='%s',kccustquota='%s' where custid='%s'; update sgmktquota_sz  set custquota='%s' where custid='%s' " % (
        custquota, kccustquota, custid, custquotasz, custid)

        conDB.sql_dml(sql,'JZJY')

    def init_ggtvote(self):
        """
        初始化投票申报和公司行为申报数据
        :return:
        """
        # 初始化沪港通投票申报
        sql1 = "DELETE FROM run..hgt_tzxx where market='5' and stkcode in('01988','00317','01728') and tzrq=convert(varchar(100),getdate(),112);"
        conDB.sql_dml(sql1,'JZJY')

        sql2 = "INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, 'A00419422', 'H06', '5', '00317', convert(varchar(100),getdate(),112), 'PT', '0', '', '0', '', 'A00419422', 'V001', '20201023', 'GUANGZHOU,PRC', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', 'Y', 'ADD', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, 'A00419423', 'H06', '5', '01728', convert(varchar(100),getdate(),112), 'PT', '0', '', '0', '', 'A00419423', 'V024.1 ', '20200917', 'THE MURRAY,HONG KONG,A NICCOLO HOTEL,   22 COTTON TREE DRIVE,CENTRAL', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', 'Y', 'ADD', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, 'A00419491', 'H06', '5', '01988', convert(varchar(100),getdate(),112), 'PT', '0', '', '0', '', 'A00419491', 'V021.1', '20201016', 'BEIJING,PRC', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', 'Y', 'ADD', '', ' ', '', '', '', ' ');"
        conDB.sql_dml(sql2,'JZJY')

        # 初始化沪港通公司行为申报
        sql3 = "DELETE FROM run..hgt_tzxx WHERE market='5' AND gsxwdm IN ('6202238202105312','6202018202106022','6200004201412012','6200002202106021','6203969202106171','6200038201412019','6100023201412023','8802825202205260','8800173202107199','6202238202009111') and tzrq=convert(varchar(100),getdate(),112);"
        conDB.sql_dml(sql3,'JZJY')

        sql4 = "INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6202238202105312', 'H01', '5', '02238', convert(varchar(100),getdate(),112), 'PT', 'N', 'HL', '2020', '2', '6202238202105312', '02238', '02238HL', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0.15, 0.12, 'CNY', '0.0000000000', '0.0000000000', 'N', 'N', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6202018202106022', 'H01', '5', '02018', convert(varchar(100),getdate(),112), 'PT', 'N', 'HL', '2020', '2', '6202018202106022', '02018', '02018HL', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0.2, 0.16, 'HKD', '0.0000000000', '0.0000000000', 'N', 'N', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6200004201412012', 'H01', '5', '00004', convert(varchar(100),getdate(),112), 'PT', 'N', 'HL', '2014', '2', '6200004201412012', '00004', '00004HL', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 3.155, 2.524, 'HKD', '0.0000000000', '0.0000000000', 'N', 'N', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6200002202106021', 'H01', '5', '00002', convert(varchar(100),getdate(),112), 'PT', 'N', 'HL', '2021', '1', '6200002202106021', '00002', '00002HL', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0.63, 0.504, 'HKD', '0.0000000000', '0.0000000000', 'N', 'N', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6203969202106171', 'H01', '5', '03969', convert(varchar(100),getdate(),112), 'PT', 'N', 'HL', '2020', '1', '6203969202106171', '03969', '03969HL', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0.2, 0.16, 'CNY', '0.0000000000', '0.0000000000', 'N', 'N', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6200038201412019', 'H01', '5', '00038', convert(varchar(100),getdate(),112), 'PT', 'N', 'HL', '2014', '2', '6200038201412012', '00038', '00038HL', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 5.023, 4.019, 'CNY', '0.0000000000', '0.0000000000', 'N', 'N', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6100023201412023', 'H01', '5', '00023', convert(varchar(100),getdate(),112), 'PZ', 'N', 'S', '2014', '2', '6100023201412012', '00023', '00023PZ', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '1.0000000000', '0.1260000000', '', '', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '8802825202205260', 'H07', '5', '02825', convert(varchar(100),getdate(),112), 'JJ', '0', '', '0', '', '8802825202205260', ' ', '标智香港100强制收购', '', convert(varchar(100),getdate(),112), 0, 0, convert(varchar(100),getdate(),112), 88, 0, 'HKD', '0.0000000000', '0.0000000000', '003', 'ADD', '', ' ', '', '', '', ' ');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '8800173202107199', 'H14', '5', '02948', convert(varchar(100),getdate(),112), '00', 'Y', '', '', '', '', ' ', ' ', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', '', '', ' ', ' ', 'Y', '', '', '');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6202238202009111', 'H14', '5', '00966', convert(varchar(100),getdate(),112), 'PG', 'N', 'P', '2020', '2', '6202238202009111', '02238', '02238HL', '', convert(varchar(100),getdate(),112), 0, convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0.03, 0.024, 'CNY', '10', '3.26', '', '', '', ' ', '', '', '', ' ');"
        conDB.sql_dml(sql4,'JZJY')

        # 初始化深港通投票申报
        sql5 = "DELETE FROM run..hgt_tzxx WHERE tzlb IN ('H06','H12') AND market='S' AND gsxwdm in ('A00415377','A00415813','A00416140') AND tzrq=convert(varchar(100),getdate(),112);"
        conDB.sql_dml(sql5,'JZJY')

        sql6 = "INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, 'A00415377', 'H06', 'S', '00579', convert(varchar(100),getdate(),112), '', '', '', '', '', 'A00415377', '1', '20200925 10:00', 'BEIJING,PRC', 20200825, convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', 'Y', '', '', ' ', 'Y', '', '', '');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, 'A00415813', 'H06', 'S', '00857', convert(varchar(100),getdate(),112), '', '', '', '', '', 'A00415813', '1', '20200928 09:00', 'BEIJING,PRC', 20200828, convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', 'Y', '', '', ' ', 'Y', '', '', '');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, 'A00416140', 'H06', 'S', '00386', convert(varchar(100),getdate(),112), '', '', '', '', '', 'A00416140', '1', '20200928 09:00', 'BEIJING,PRC', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', 'Y', '', '', ' ', 'Y', '', '', '');"
        conDB.sql_dml(sql6,'JZJY')

        # 初始化深港通公司行为申报
        sql7 = "DELETE FROM run..hgt_tzxx WHERE market='S' AND gsxwdm in ('6202238202009111','8800173202107199') AND tzrq=convert(varchar(100),getdate(),112);"
        conDB.sql_dml(sql7,'JZJY')

        sql8 = "INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '8800173202107199', 'H14', 'S', '02948', convert(varchar(100),getdate(),112), '00', 'Y', '', '', '', '', ' ', ' ', '', convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), convert(varchar(100),getdate(),112), 0, 0, '', '', '', '', '', ' ', ' ', 'Y', '', '', '');INSERT INTO run..hgt_tzxx (serverid, gsxwdm, tzlb, market, stkcode, tzrq, zqlb, ltlx, qylb, gpnf, qycs, fzdm1, fzdm2, fjsm1, fjsm2, date1, date2, date3, endtrddate, jg1, jg2, bz, bl1, bl2, lx1, lx2, bywb, qybh, zt, votetype, voteno, qsbh) VALUES (5, '6202238202009111', 'H14', 'S', '00966', convert(varchar(100),getdate(),112), 'PG', 'N', 'P', '2020', '2', '6202238202009111', '02238', '02238HL', '', 20200909, 0, convert(varchar(100),getdate(),112), 20200930, 0.03, 0.024, 'CNY', '10', '3.26', '', '', '', ' ', '', '', '', ' ');"
        return conDB.sql_dml(sql8,'JZJY')

    def delete_todayorder(self,custid):
        """
        删除当日委托数据
        :param custid:
        :return:
        """
        sql = "delete from orderrec where custid = %s " % (custid)
        conDB.sql_dml(sql,'JZJY')

    def select_moneytype(self,moneytype):
        """
        银证转账UI - 选择币种
        :param moneytype:
        :return:
        """
        self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class', timeout=10)
        self.win = self.tdx.window(title_re='申万宏源金融终端V')
        bstypetap = self.win.child_window(class_name='AfxWnd42', found_index=1).rectangle()
        mouse.click(button='left', coords=(bstypetap.left + 20, bstypetap.top + 10))
        # 点击选择币种框
        if moneytype == '美元':
            mouse.click(button='left', coords=(bstypetap.left + 20, bstypetap.bottom + 28))
        elif moneytype == '港币':
            mouse.click(button='left', coords=(bstypetap.left + 20, bstypetap.bottom + 50))
        else:
            mouse.click(button='left', coords=(bstypetap.left + 20, bstypetap.bottom + 5))

    def get_banktransfer(self,custid,sno):
        """
        银证转账，当日转账信息查询
        :param custid:
        :param sno:
        :return:
        """
        operdate = datetime.now().strftime('%Y%m%d')
        sql = "select operdate,opertime,sno,custid,fundeffect from logbanktran where custid='%s' and operdate='%s' and sno='%s' " % (
        custid, operdate, sno)
        ret =conDB.sql_select(sql,'JZJY')
        # print(sql)
        opretime = str(ret[0][1])
        if len(opretime) == 7:
            opretime = '0' + opretime[0:5]
        elif len(opretime) == 8:
            opretime = opretime[0:6]

        resp = {}
        resp['转帐日期'] = ret[0][0]
        resp['转帐时间'] = opretime
        resp['流水号'] = ret[0][2]
        resp['客户代码'] = ret[0][3]
        resp['转帐金额'] = str(ret[0][4])

        return resp

    def set_risklevel(self,custid,risklevel,lowriskflag):
        """
        设置客户风险等级
        """
        risklevelvaliddate = datetime.now().strftime('%Y%m%d')
        sql = "update customer set risklevel='%s', lowriskflag='%s',risklevelvaliddate='%s' where custid='%s';update custriskinfo set risklevel='%s' where custid = '%s'" % (
        risklevel, lowriskflag, risklevelvaliddate, custid, risklevel, custid)
        conDB.sql_dml(sql,'JZJY')

    def get_secuid_sr(self,custid,market):
        """
        获取双融 股东代码
        :param custid:
        :param market:
        :return:
        """
        sql = "select secuid as SECUID FROM secuid WHERE custid='%s' AND market='%s'" % (custid, market)
        ret = conDB.sql_select(sql,'RZRQ')
        secuid = ret[0][0]
        return secuid

    def get_orgid_sr(self,custid):
        """
        获取双融 机构号
        :param custid:
        :return:
        """
        sql = "select orgid as ORGID from customer where custid='%s'" % (custid)
        ret = conDB.sql_select(sql,'RZRQ')
        orgid = ret[0][0]
        return orgid

    def init_RZRQ(self, market, orderstatus, securityType,busniesstype,stktype):
        """
        RZRQ初始化入参数据，并返回对应的值
        """
        if stktype == '科创板':
            securityType = '科创板'
        elif stktype == '创业板':
            securityType = '创业板'
        else:
            securityType = securityType
        try:
            # 初始化账号
            print(f"orderstatus repr: {repr(orderstatus)}, 已成 repr: {repr('已成')}")
            custid = getsrcustid.get_custid_sr(market, orderstatus)
            # 资金账号
            fundid = self.get_fundid_sr(custid)
            # 初始化证券
            stkcode = getsrstkcode.get_stkcode_sr(busniesstype, market, securityType)
            # 证券名称
            sql = "select stkname from stktrd where stkcode = '%s'" % (stkcode)
            ret = conDB.sql_select(sql, 'RZRQ')
            stkname = pubfun.delete_strip(str(ret[0][0]))
            # 查询股东代码
            secuid = self.get_secuid_sr(custid, market)
            # 查询 机构代码
            orgid = self.get_orgid_sr(custid)
            print("<客户代码：", custid,'>', "<资金账号：", fundid, '>' + "<证券代码：", stkcode, '>' + "<证券名称：", stkname, '>' +"<机构：", orgid + '>',
                  "<股东代码：", secuid + '>', "<成交策略：", orderstatus + '>', "<品种：", securityType, '>')
            resp = {}
            resp['custid'] = custid
            resp['fundid'] = fundid
            resp['stkcode'] = stkcode
            resp['stkname'] = stkname
            resp['orgid'] = orgid
            resp['market'] = market
            resp['secuid'] = secuid
            resp['result'] = ''

        except Exception as e:
            logger.info("数据异常：" + str(e))
            resp = {}
            resp['result'] = 'NG'
        return resp

    def init_setaccount_sr(self,custid,secuid,securitytype,fundright,market):
        """
        初始化 双融 账号权限
        """
        regflag = ''
        fundlimit = ''
        status = '0'

        securight = self.get_securight(securitytype, market)

        if regflag != '':
            sql = "update secuid set regflag='%s' where custid='%s' and secuid='%s'" % (regflag, custid, secuid)
            conDB.sql_dml(sql,'RZRQ')

        if securight != '':
            # delete data from fundrightvalid
            delSql = "delete from fundrightvalid where custid='%s' and secuid='%s'" % (custid, secuid)
            conDB.sql_dml(delSql, 'RZRQ')

            # get some data from secuid
            selectSql = "select serverid,orgid,market,securight from secuid where custid='%s' and secuid='%s' and market='%s'" % (
            custid, secuid, market)
            ret = conDB.sql_select(selectSql,'RZRQ')
            print(ret)
            serverid = ret[0][0]
            orgid = ret[0][1]
            market = ret[0][2]
            try:
                oldSecuright = ret[0][3]

            except Exception as e:
                # logger.info("oldSecuright-----122-----")
                oldSecuright = ""
            securightList = oldSecuright.split(",") + securight.split(",")
            securightList = [item for item in securightList if len(item) != 0]
            securightList = list(set(securightList))
            securightList = [i for i in securightList if not i.startswith('-')]
            delsecurightList = [i for i in securightList if i.startswith('-')]
            if len(delsecurightList) > 0:
                for delsecuright in delsecurightList:
                    if delsecuright.lstrip('-') in securightList:
                        securightList = securightList.remove(delsecuright.lstrip('-'))

            # update data
            sql = "update secuid set securight='%s' where custid='%s' and secuid='%s'" % (
            ",".join(securightList), custid, secuid)
            conDB.sql_dml(sql, 'RZRQ')
            print('set securight: ', sql)

            sysdate = time.strftime("%Y%m%d", time.localtime())
            for item in securightList:
                inSql = "insert into fundrightvalid values('%s', '%s', '0', '%s', '%s', '%s', '%s','%s','%s','30001231','','%s','')" % (
                serverid, orgid, custid, market, secuid, item, sysdate, sysdate, sysdate)
                conDB.sql_dml(inSql, 'RZRQ')
                print('fundrightvalid,',inSql)

        if fundright != "":
            sql = "select fundright from fundinfo where custid='%s'" % (custid)
            ret = conDB.sql_select(sql,'RZRQ')
            try:
                oldFundright = ret[0][0]
            except Exception as e:
                oldFundright = ""
            fundrightList = oldFundright.split(",") + fundright.split(",")
            fundrightList = [item for item in fundrightList if len(item) != 0]
            fundrightList = list(set(fundrightList))

        if fundright != "" and status == "":
            sql = "update fundinfo set fundright='%s' where custid='%s'" % (",".join(fundrightList), custid)
            conDB.sql_dml(sql, 'RZRQ')
        if fundright == "" and status != "":
            sql = "update fundinfo set status='%s' where custid='%s'" % (status, custid)
            conDB.sql_dml(sql, 'RZRQ')
        if fundright != "" and status != "":
            sql = "update fundinfo set fundright='%s',status='%s' where custid='%s'" % (
            ",".join(fundrightList), status, custid)
            conDB.sql_dml(sql, 'RZRQ')

        if fundlimit != '':
            fundlimit = ['', fundlimit[1:3]][fundlimit[0] == '+']
            sql = "update fundinfo set fundlimit = '{0}' where custid = '{1}'".format(fundlimit, custid)
            conDB.sql_dml(sql, 'RZRQ')

    def init_posi_sr(self,fundid,custid,stkcode,posi,market):
        """
        初始化双融持仓
        """
        fundid = str(fundid)
        custid = str(custid)
        stkcode = str(stkcode)
        posi = str(posi)
        market = str(market)

        sql = "delete from stkasset where custid='%s' and stkcode='%s';delete from creditdebts where custid='%s' and stkcode='%s';delete from rightsadjustasset where custid='%s';delete from applydefer where fundid='%s'" % (
        custid, stkcode, custid, stkcode, custid, fundid)
        print(sql)
        conDB.sql_dml(sql,'RZRQ')

        sql = "update creditassetdebts set alllimitamt='10000000000',fundlimitamt='10000000000',stklimitamt='10000000000',fundbal='0',creditbal='0',marketvalue='0',marketvalue_sh='0',marketvalue_sz='0',pledgemarketvalue='0',stkmktplevalue='0',desirablebal='0',adjustamt='0',assetinamt='0',funddebtsbal='0',stkdebtsbal='0',funddebtsbal_je='0',stkdebtsbal_je='0',funddebtsmktval='0',funddebtsmktpleval='0',fundholdday='0',stkholdday='0',fundfeetotal='0',stkfeetotal='0',fundfee='0',stkfee='0',fundpunifee='0',stkpunifee='0',fundother='0',returnstkpunifee='0',funddebtsprofit='0',stkdebtsprofit='0',rzmramt='0',mqhkamt='0',rzpcamt='0',rztradefee='0',rqmcamt='0',rqtradefee='0',dbpmrmcamt='0',dbptradefee='0',marginavl='100000000',lastcloseamt='0',realcloseamt='0' where custid='%s';update applylist set ap_alllimitamt=100000000,ap_stklimitamt=100000000,ap_fundlimitamt='100000000' where custid='%s';update fundcreditasset set fundmarginfrz='0',funddebtsfrz='0',stkdebtsfrz='0',stkmarginfrz='0',alldebtsbal='100000000',funddebtsbal='100000000',stkdebtsbal='100000000' where fundid='%s';update stktrd set totalqty=totalqty+200000000,cirqty=cirqty+200000000 from run.dbo.stktrd where stkcode='%s'" % (
        custid, custid, fundid, stkcode)
        conDB.sql_dml(sql, 'RZRQ')

        if custid and market:
            sql = "select seat from secuid where custid='%s' and market='%s'" % (custid, market)
            tmpValue = conDB.sql_select(sql,'RZRQ')
            seat = tmpValue[0][0]
            # logger.info("seat=" + seat)

        sql = "insert into stkasset select a.serverid,a.custid,a.orgid,b.fundid,'0' as moneytype,a.market,a.secuid,'%s' as seat,'%s' AS stkcode,'%s' AS stklastbal,'%s' AS stkbal,'%s' AS stkavl,0,0,0,0,0,0,0,0,0,0,'%s' AS stkdiff,0,0,0,0,0,0,%s*1.00 as lastbuycost,%s*1.00 as lastprofitcost,%s*1.00 as buycost,%s*30.00 as profitcost,%s*30.00 as mktval,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0 from secuid a inner join fundinfo b on a.custid=b.custid  where b.custid='%s' AND a.market='%s' and b.creditflag='1' and b.creditstatus='0'" % (
        seat, stkcode, posi, posi, posi, posi, posi, posi, posi, posi, posi, custid, market)
        print(sql)
        conDB.sql_dml(sql,'RZRQ')

    def init_fund_sr(self,fund,custid,fundid,moneytype):
        """
        双融 资金初始化
        """
        sql = "delete from logasset where custid='%s';update fundasset set fundlastbal='%s',fundavl='%s', fundbal='%s', fundfrz='0', fundflag='1',creditbal='0',creditbuysale='0',creditavl='0',creditsale='0',marketvalue='0',fundbuysale='0' where fundid='%s' and moneytype='%s';update fundposition set totalamt = totalamt + 10000000000.00,avlamt =avlamt+10000000000.00,usedamt='0',usedamtreal='0',repayamtreal='0' where positionid=1000 and serverid=8 " % (
        custid, fund, fund, fund, fundid, moneytype)
        print(sql)
        conDB.sql_dml(sql,'RZRQ')

    def get_today_entrust_sr(self,custid,sno):
        """
        双融-当日委托
        :param custid:
        :param sno:
        :return:
        """
        sql = "select reporttime,opertime,stkcode,stkname,orderprice,orderqty,matchqty,ordersno from  orderrec where custid = %s and ordersno =%s" % (custid, sno)
        ret = conDB.sql_select(sql,'RZRQ')

        opertime = str(ret[0][1])
        reporttime = str(ret[0][0])
        if len(opertime) == 7:
            opertime = '0' + opertime[0:5]
        elif len(opertime) == 8:
            opertime = opertime[0:6]
        if len(reporttime) == 7:
            reporttime = '0' + reporttime[0:5]
        elif len(reporttime) == 8:
            reporttime = reporttime[0:6]

        resp = {}
        resp['委托编号'] = str(ret[0][7])
        resp['报盘时间'] = reporttime
        resp['委托时间'] = opertime
        resp['证券代码'] = ret[0][2].replace(' ', '')
        resp['证券名称'] = ret[0][3].replace(' ', '')
        resp['委托价格'] = str(ret[0][4])
        resp['委托数量'] = str(ret[0][5])
        resp['成交数量'] = str(ret[0][6])

        print('*** SQL当日委托 ***:', resp)
        return resp

    def get_today_match_sr(self, custid, sno):
        """
        双融 - DB 当日成交解析
        :param custid:
        :param sno:
        :return:
        """
        today = datetime.now().strftime('%Y%m%d')
        delsql ="delete from run..match where custid='%s' and ordersno!=%s" % (custid,sno)
        conDB.sql_dml(delsql,'RZRQ')
        sql = "select top 1 trddate,secuid,bsflag,ordersno,matchsno,orderid,market,stkcode,stkname,matchtime,matchcode,matchprice, matchqty, matchamt, matchtype,orderqty,orderprice from run..match where matchtype ='0' and ordersno=%s and trddate=%s" % (sno,today)
        ret = conDB.sql_select(sql, 'RZRQ')

        matchtime = str(ret[0][9])
        if len(matchtime) == 7:
            matchtime = '0' + matchtime[0:5]
        elif len(matchtime) == 8:
            matchtime = matchtime[0:6]

        resp = {}
        resp['证券代码'] = str(ret[0][7]).replace(' ', '')
        resp['证券名称'] = str(ret[0][8]).replace(' ', '')
        resp['委托编号'] = str(ret[0][3])
        resp['委托价格'] = str(ret[0][16])
        resp['委托数量'] = str(ret[0][15])
        resp['成交价格'] = str(ret[0][11])
        resp['成交数量'] = str(ret[0][12])
        resp['成交金额'] = str(ret[0][13])
        resp['成交时间'] = matchtime
        resp['股东代码'] = str(ret[0][1])
        resp['交易市场'] = str(ret[0][6])
        resp['成交编号'] = str(ret[0][10])

        print('*** SQL当日成交 ***:', resp)
        return resp

    def get_all_holding_sr(self, custid, stkcode ,moneytype):
        """
        双融 - 获取资金和股份
        :param custid:
        :param moneytype:
        :return:
        """
        sql = 'select fundbal,fundavl from fundasset where custid = %s and moneytype = %s' % (custid, moneytype)
        ret = conDB.sql_select(sql, 'RZRQ')
        print(sql)
        sql2 = 'select a.stkcode, b.stkname,a.stkavl,a.buycost from stkasset as a ,stktrd as b where a.stkcode=b.stkcode and  custid=%s and a.stkcode=%s' % (
            custid,stkcode)
        ret2 = conDB.sql_select(sql2, 'RZRQ')

        resp = {}
        resp['总资产'] = str(ret[0][0])
        resp['可用'] = str(ret[0][1])
        resp['证券代码'] = ret2[0][0].replace(' ', '')
        resp['证券名称'] = ret2[0][1].replace(' ', '')
        resp['持仓'] = str(ret2[0][2])
        resp['成本'] = str(ret2[0][3])
        print("*** SQL我的持仓 ***:", resp)
        return resp

    def init_repaysellbond(self,fundid,sno):
        """
        初始化融资负债表,时间为前7日
        :param fundid:
        :param sno:
        :return:
        """
        # 取前几天的日期，遇到节假日需要修改days值
        forwardDay = format((datetime.now() - timedelta(days=7)).strftime('%Y%m%d'))

        sql ="select top 1 sno from creditdebts where sysdate>='%s' ORDER BY sno DESC" % (forwardDay)
        print(sql)
        ret = conDB.sql_select(sql,'RZRQ')
        print(ret)
        snoF = ret[0][0]
        print("委托日期", snoF)
        if snoF == '':
            newsno = "1"
        else:
            newsno = int(snoF) + 1

        sql = "update creditdebts set sysdate='%s',sno='%s',orderdate='%s' where fundid='%s' and  ordersno='%s'" % (forwardDay, newsno, forwardDay, fundid, sno)
        print('初始化负债日期：', sql)
        conDB.sql_dml(sql,'RZRQ')

    def lanbu_SR(self, qty, fundid, stkcode):
        sql = "update stkasset set stklastbal = '%s', stkbal = '%s', stkavl ='%s' where fundid = '%s' and stkcode = '%s'" % (qty, qty, qty, fundid, stkcode)
        conDB.sql_dml(sql, 'RZRQ')

    def get_banktransfer_sr(self, custid, sno):
        """
        双融银证转账，当日转账信息查询
        :param custid:
        :param sno:
        :return:
        """
        operdate = datetime.now().strftime('%Y%m%d')
        sql = "select operdate,opertime,sno,custid,fundeffect from logbanktran where custid='%s' and operdate='%s' and sno='%s' " % (
            custid, operdate, sno)
        ret = conDB.sql_select(sql, 'RZRQ')
        # print(sql)
        opretime = str(ret[0][1])
        if len(opretime) == 7:
            opretime = '0' + opretime[0:5]
        elif len(opretime) == 8:
            opretime = opretime[0:6]

        resp = {}
        resp['转帐日期'] = ret[0][0]
        resp['转帐时间'] = opretime
        resp['流水号'] = ret[0][2]
        resp['客户代码'] = ret[0][3]
        resp['转帐金额'] = str(ret[0][4])

        return resp

    def init_newstk_sr(self,custquota,kccustquota,custid,custquotasz):
        """
        初始化 新股新债 数据
        :return:
        """
        # 额度初始化
        sql3 = "DELETE  from run..sgmktquota_sz;DELETE  from run..sgmktquota_sh;INSERT INTO run..sgmktquota_sh SELECT DISTINCT  a.serverid,a.custid,a.orgid,a.market, a.secuid, 0,20000,30000, convert(VARCHAR(8),getdate(),112),'' FROM run..secuid a WHERE a.status = '0' AND a.market IN ('1','3') AND a.orgid != '0000' ;INSERT INTO run..sgmktquota_sz SELECT DISTINCT  a.serverid,a.custid,a.orgid,a.market, a.secuid, 40000, convert(VARCHAR(8),getdate(),112),'' FROM run..secuid a WHERE a.status = '0' AND a.market IN ('0','2') AND a.orgid != '0000' ;"
        conDB.sql_dml(sql3,'RZRQ')

        # 新股新债初始化
        sql = "delete from run..stkissue; delete from run..stktrd where stkcode in ('787072','730929','001201','300972','733032','370791'); delete from run..stock where stkcode in ('787072','730929','001201','300972','733032','370791');delete from run..stkprice where stkcode in ('787072','730929','001201','300972','733032','370791')"
        conDB.sql_dml(sql,'RZRQ')

        sql2 = "INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (8, '1', '787072', 'kcbxg', '688072', '1', convert(VARCHAR(8),getdate(),112), 1, 500, 500, 10500);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, marketmaxqty, marketminqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, stopdate, stkextflag, feestktype, stkattr, noprofit, voterights, dtosbond)VALUES (8, '1', '787072', '688072', '787072', 'kcbxg', 'W', '7', '0', 'F', 0, 0, 0, 0, 1, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 500, 1, 1, 10500, 1, 0, 0, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 500, 0, 0, 0, 0, 0, '', '1', 20190611, '', '', '', '', '', '');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright)VALUES (8, '1', '787072', '787072', '688072', '787072', 'kcbxg', 'W', '0', 'XKJ', 'F', 'N', 'N');INSERT INTO dbo.stkprice (serverid, market, stkcode, closeprice, openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag, fairprice)VALUES (8, '1', '787072', 0, 0, 0, 9, 9, 0, 0, 0, '1', 0);INSERT INTO stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (8, '1', '730929', 'shxgtest', '600929', '1', convert(VARCHAR(8),getdate(),112), 3.33, 1000, 1, 10000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag)VALUES (8, '1', '730929', '600929', '730929', 'shxgtest', '0', '7', '0', 'F', 0, 0, 0, 0, 3.33, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 1000, 1, 1,10000, 1, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1000, 0, 0, 0, 0, 0, '', '1');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright)VALUES (8, '1', '730929', '730929', '600929', '730929', 'shxgtest', '0', '0', 'XKJ', 'F', 'N', 'N');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag) values( 8, '1', '730929', 0.000,0.000, 0.000, 9.000, 9.000, 0, 0.00, 0.00000000, '1');INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (8, '0', '001201', '东瑞股份', '001201', '1', convert(VARCHAR(8),getdate(),112), 1, 1000, 1, 20000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, marketmaxqty, marketminqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, stopdate, stkextflag, feestktype, stkattr, noprofit, voterights, dtosbond)VALUES (8, '0', '001201', '001201', '001201', '东瑞股份', '0', '7', '0', 'F', 0, 0, 0, 0, 1, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 1000, 1, 1,20000, 1, 0, 0, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1000, 0, 0, 0, 0, 0, '', '1', 20190611, '', '', '', '', '', '');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright)VALUES (8, '0', '001201', '001201', '001201', '001201', '东瑞股份', '0', '0', 'XKJ', 'F', 'N', 'N');INSERT INTO dbo.stkprice (serverid, market, stkcode, closeprice, openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag, fairprice)VALUES (8, '0', '001201', 0, 0, 0, 9, 9, 0, 0, 0, '1', 0);INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (8, '0', '300972', '万辰生物', '300972', '1', convert(VARCHAR(8),getdate(),112), 1, 1000, 1, 20000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, marketmaxqty, marketminqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, stopdate, stkextflag, feestktype, stkattr, noprofit, voterights, dtosbond)VALUES (8, '0', '300972', '300972', '300972', '万辰生物', '0', '7', '0', 'F', 0, 0, 0, 0, 1, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 1000, 1, 1, 20000, 1, 0, 0, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1000, 0, 0, 0, 0, 0, '', '1', 20190611, '', '', '', '', '', '');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright)VALUES (8, '0', '300972', '300972', '300972', '300972', '万辰生物', '0', '0', 'XKJ', 'F', 'N', 'N');INSERT INTO dbo.stkprice (serverid, market, stkcode, closeprice, openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag, fairprice)VALUES (8, '0', '300972', 0, 0, 0, 9, 9, 0, 0, 0, '1', 0);INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright)VALUES (8, '1', '733032', '733032', '600032', '733032', 'shxgtest', '8', '0', 'XKJ', 'F', 'N', 'N');INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (8, '1', '733032', 'shxgtest', '600032', '1', convert(VARCHAR(8),getdate(),112), 102.00, 1000, 1, 11000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, marketmaxqty, marketminqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, stopdate, stkextflag, feestktype, stkattr, noprofit, voterights, dtosbond)VALUES (8, '1', '733032', '600032', '733032', 'shxgtest', '8', '7', '0', 'F', 0, 0, 0, 0, 9, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 1000, 1, 1, 11000, 1, 0, 0, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1000, 0, 0, 0, 0, 0, '', '0', convert(VARCHAR(8),getdate(),112), '', '', '', '', '', '');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag) values( 8, '1', '733032', 0.000,0.000, 0.000, 102.00, 102.00, 0, 0.00, 0.00000000, '1');INSERT INTO dbo.stock (serverid, market, stkid, stkcode, linkstk, frzstk, stkname, stktype, moneytype, spellid, stkstatus, stklevel, stkright)VALUES (8, '0', '370791', '370791', '123113', '370791', '仙乐发债', '8', '0', 'XKJ', 'F', 'N', 'N');INSERT INTO dbo.stkissue (serverid, market, stkcode, stkname, linkstk, issuetype, issuedate, fixprice, buyunit, minqty, maxqty)VALUES (8, '0', '370791', '仙乐发债', '123113', '1', convert(VARCHAR(8),getdate(),112), 100, 1000, 1, 10000);INSERT INTO dbo.stktrd (serverid, market, stkcode, linkstk, frzstk, stkname, stktype, trdid, moneytype, stopflag, bondintr, intrdate, maxrisevalue, maxdownvalue, fixprice, limitpriceflag, defaultpricetype, maxriserate, maxdownrate, pt_ordertype, keepmode, ticketprice, mtkcalflag, bsflag, cancelflag, priceflag, stkoverdraw, fundrealback, stockrealback, reserveprop, settlefundays, settlestkdays, funduseflag, stkusedflag, priceunit, buyunit, saleunit, exchunit, maxqty, minqty, marketmaxqty, marketminqty, firstdate, upddate, minbuyqty, totalqty, cirqty, lastlimitday, limitday, quitdate, memotext, chkmktvalueflag, stopdate, stkextflag, feestktype, stkattr, noprofit, voterights, dtosbond)VALUES (8, '0', '370791', '123113', '370791', '仙乐发债', '8', '7', '0', 'F', 0, 0, 0, 0, 9, '0', '0', 0, 0, '0', '0', 1, '1', 'B', '0', '2', '0', '0', '0', '', 1, 1, '1', '1', 10, 1000, 1, 1, 10000, 1, 0, 0, convert(VARCHAR(8),getdate(),112), convert(VARCHAR(8),getdate(),112), 1000, 0, 0, 0, 0, 0, '', '0', convert(VARCHAR(8),getdate(),112), '', '', '', '', '', '');insert into run.dbo.stkprice( serverid, market, stkcode, closeprice,openprice, lastprice, highprice, lowprice, matchqty, matchamt, bondintr, mtkcalflag) values( 8, '0', '370791', 0.000,0.000, 0.000, 100, 100, 0, 0.00, 0.00000000, '1')"
        conDB.sql_dml(sql2, 'RZRQ')

       #　额度设置
        sql4 = "update sgmktquota_sh  set custquota='%s',kccustquota='%s' where custid='%s'; update sgmktquota_sz  set custquota='%s' where custid='%s' " % (custquota, kccustquota, custid, custquotasz, custid)
        conDB.sql_dml(sql4,'RZRQ')
    # def resp_report(self,market,stktype,orderstaus,custid,stkcode,secuid,price,qty,ordertype,sno):
    #
    #     resp = {}
    #     resp['市场'] = market
    #     resp['业务类型'] = stktype
    #     resp['成交策略'] = orderstaus
    #     resp['账号'] = custid
    #     resp['证券代码'] = stkcode
    #     resp['股东代码'] = secuid
    #     resp['价格'] = price
    #     resp['委托量'] = qty
    #     resp['委托方式'] = ordertype
    #     resp['委托号'] = sno
    #
    #     return resp

    def getMinBuyQty(self, stkcode, codetype):
        '''获得最小申购数量'''
        stkcode = str(stkcode)
        codetype = str(codetype)
        minValue=''
        def lofminunit():  # lof基金获取最小申赎单位
            sql = "select buyunit,minbuyqty from loftrd where stkcode='%s'" % stkcode
            ret = conDB.sql_select(sql,'JZJY')
            if ret != '0':
                minBuyQty = ret[0][0]
                buyUnit = ret[0][1]

            minValue = max(minBuyQty, buyUnit)
            minValue = float(minValue)
            return minValue
        def etfminunit():  # etf基金获取最小申赎单位
            sql = "select tradeunit from etfbaseinfo where ofcode='{}'".format(stkcode)
            ret = conDB.sql_select(sql,'JZJY')
            minValue = ret[0][0]
            minValue = float(minValue)
            # print(minValue)
            return minValue
        def segminunit():  # 最低分拆数量最小申赎单位
            sql = "select unitqty, minsegqty from loftrd where  stkcode='%s'" % stkcode
            ret = conDB.sql_select(sql,'JZJY')
            if ret != '0':
                segunitqty = ret[0][0]
                minSegqty = ret[0][1]
            else:
                raise Exception('未查出来单位-----')

            logger.info("minSegqty =" + minSegqty)
            logger.info("segunitqty =" + segunitqty)

            minValue = max(segunitqty, minSegqty)
            minValue = float(minValue)
            logger.info("minValue =" + minValue)

        if codetype != 'etf':
            codetype = 'lof'
            minValue=lofminunit()
        elif codetype =='etf':
            minValue=etfminunit()
        else:
            minValue=segminunit()
        # print(minValue)
        return int(minValue)

    def init_busi_etf_ss(self,custid,market,ofcode,markettype):
        """初始化ETF-申购 赎回"""
        bsflag = '0'
        # custid = str(gb.middleData['custid']).strip()
        # market = str(gb.middleData['market']).strip()
        # ofcode = str(gb.middleData['ETFcode']).strip()
        # orderqty = '1000000'
        stktype = ''
        # markettype = "上海_申购"
        if markettype == gb.etfSecuid['sh_sg'] or markettype == gb.etfSecuid[
            'sz_sg']:
            bsflag = '1'
        elif markettype == gb.etfSecuid['sh_sh'] or markettype == gb.etfSecuid[
            'sz_sh']:
            bsflag = '2'
        elif markettype == gb.etfSecuid['sh_kj_sg'] or markettype == gb.etfSecuid[
            'sz_kj_sg']:
            bsflag = '90'
        elif markettype == gb.etfSecuid['sh_kj_sh'] or markettype == gb.etfSecuid[
            'sz_kj_sh']:
            bsflag = '91'

        # 获取最小申赎数量
        orderqty = self.getMinBuyQty(ofcode,'etf')
        print('orderqty:',orderqty)
        # update tradingday in etfbaseinfo
        upSql = "update etfbaseinfo set tradingday=convert(varchar(10),getdate(),112) where etfcode1='%s'" % ofcode
        conDB.sql_dml(upSql,'JZJY')
        # get tradeunit and ecashcomponet value
        unitSql = "select tradeunit,ecashcomponet from etfbaseinfo where etfcode1='%s'" % ofcode
        ret = conDB.sql_select(unitSql,'JZJY')
        print(unitSql)
        tradeunit = ret[0][0]  # 申赎单位
        ecashcomponet = ret[0][1]
        if bsflag in ("1", "90"):
            if float(ecashcomponet) < 0:
                rtnEcashcomponet = 0
            else:
                rtnEcashcomponet = ecashcomponet
            # bsflag = "1"
        elif bsflag in ("2", "91"):
            if float(ecashcomponet) < 0:
                rtnEcashcomponet = abs(float(ecashcomponet)) * (int(orderqty) / int(tradeunit))
            else:
                rtnEcashcomponet = 0
            bsflag = "2"
        # 跨境无 --dl20220623
        if markettype.find("跨境") < -1:
            feesql = "select commissionrate from commissionmodel where bsflag='%s' and stktype = 'E' and  trdid = 'C' and market = '%s'" % (
                bsflag, market)
            ret = conDB.sql_select(feesql,'JZJY')
            commissionrate = ret[0][0]
            print('commissionrate:',commissionrate)
            rtnEFee = float(commissionrate) * int(orderqty)
        else:
            rtnEFee=orderqty
        # replaceflag is 0 or 1 -- add posi 跨境etf没有持仓
        if bsflag != "2":
            containMoneySql = "select stkcode as STKCODE,amount as AMOUNT from etfcomponentinfo where ofcode='%s' and replaceflag in ('0','1','3')" % ofcode
            containMoneyResult = conDB.sql_select(containMoneySql,'JZJY')
            if containMoneyResult is not None:
                # Clean the posi by custid
                sql = "delete from stkasset where custid='%s'" % custid
                conDB.sql_dml(sql,'JZJY')
                # Get seat
                if custid and market:
                    sql = "select seat from secuid where custid='%s' and market='%s'" % (custid, market)
                    tmpValue = conDB.sql_select(sql,'JZJY')
                    seat = tmpValue[0][0]
                    #logger.info("seat=" + seat)
                sqlRetList = containMoneyResult
                if sqlRetList != '0' and len(sqlRetList) > 0:  #  有需要补持仓的
                    for item in range(len(sqlRetList)):
                        stkcode = containMoneyResult[item][0]
                        amount = containMoneyResult[item][1]
                        #logger.info("Stkcode and amount: %s %s" % (stkcode, amount))
                        # Calculate value
                        posi = str(int(int(amount) * (int(orderqty) / int(tradeunit))))
                        #logger.info("Stkcode %s set posi %s" % (stkcode, posi))
                        # set posi
                        sql = "INSERT INTO stkasset (\
                            serverid,custid,orgid,fundid,moneytype,market,secuid,\
                            seat,stkcode,stklastbal,stkbal,stkavl,\
                            stkbuy,stksale,stkbuysale,stkuncomebuy,stkuncomesale,stkfrz,stkunfrz,stknightfrz,stktrdfrz,stktrdunfrz,\
                            stkdiff,stksalediff,stkremain,stkcorpremain,creditstkbal,creditstkbuysale,stkflag,\
                            lastbuycost,lastprofitcost,buycost,profitcost,mktval,\
                            stkavl_in,stkavl_out,stkbuysale2,stkdecimal,fortuneid,prodlabel,totalbuyqty,totalbuyamt,totalsaleqty,totalsaleamt\
                            )\
                            SELECT \
                            a.serverid,a.custid,a.orgid,b.fundid,'0' as moneytype,a.market,a.secuid,\
                            '%s','%s','%s','%s','%s',\
                            0,0,0,0,0,0,0,0,0,0,\
                            '%s',0,0,0,0,0,0,\
                            '%s','%s','%s','%s','%s',\
                            0,0,0,0.00,0,0,0,0,0,0\
                            from secuid a \
                            inner join fundinfo b on a.custid=b.custid \
                            where b.custid='%s' AND a.market='%s' " % (
                            seat, stkcode, posi, posi, posi, posi, posi, posi, posi, posi, posi, custid, market)
                        conDB.sql_dml(sql,'JZJY')
        tradeFee = int(orderqty) * 0.08
        sgList = [tradeFee]
        shList = [tradeFee]
        #logger.info("tradeFee: %s" % str(tradeFee))
        # replaceflag is 2/4/6
        onlyMoneySql = "select sum(replaceamt_sg) as SUM_REPLACEAMT_SG from etfcomponentinfo where ofcode='%s' and replaceflag in ('2','4','6')" % ofcode
        onlyMoneyResult = conDB.sql_select(onlyMoneySql,'JZJY')
        # calculate sg value
        if onlyMoneyResult[0][0] != '0' and onlyMoneyResult[0][0] is not None:
            sum_replaceamt_sg = onlyMoneyResult[0][0]
            #logger.info("Sum replaceamt_sg: %s" % sum_replaceamt_sg)
            # Calculate value
            if float(ecashcomponet) < 0:
                tmpValue = float(sum_replaceamt_sg) * (int(orderqty) / int(tradeunit))
            else:
                tmpValue = (float(sum_replaceamt_sg) + float(ecashcomponet)) * (int(orderqty) / int(tradeunit))

            # add to sgList
            sgList.append(tmpValue)

        # replaceflag is 5
        specMoneySql = "select sum(replaceamt_sg) as SUM_REPLACEAMT_SG from etfcomponentinfo where ofcode='%s' and replaceflag in ('5')" % ofcode
        specMoneyResult = conDB.sql_select(specMoneySql,'JZJY')
        # calculate sg value
        # if specMoneyResult[0][0] != '0' and specMoneyResult[0][0] !='None' :
        if specMoneyResult[0][0] is not None:
            rateSql = "select top 1 overpricerate as OVERPRICERATE from etfcomponentinfo where ofcode='%s' and replaceflag in ('5')" % ofcode
            ret = conDB.sql_select(rateSql,'JZJY')
            # overpricerate = ckDbResult(ret, 'OVERPRICERATE', NOP)
            if ret != '0':
                overpricerate = ret[0][0]
            else:
                overpricerate = '0'

            sum_replaceamt_sg = specMoneyResult[0][0]  # ymr 需测试-----
            #logger.info("Sum spec replaceamt_sg: %s" % sum_replaceamt_sg)
            #logger.info("Over price rate: %s" % overpricerate)
            # Calculate value
            if float(ecashcomponet) < 0:
                specValue = float(sum_replaceamt_sg) * (int(orderqty) / int(tradeunit)) * (1 + float(overpricerate))
            else:
                specValue = (float(sum_replaceamt_sg) + float(ecashcomponet)) * (int(orderqty) / int(tradeunit)) * (
                        1 + float(overpricerate))

            # add to sgList
            sgList.append(specValue)
        # calculate sh value
        if float(ecashcomponet) < 0:
            shValue = abs(float(ecashcomponet)) * (int(orderqty) / int(tradeunit))
        else:
            shValue = 0
        shList.append(shValue)

        sumamt_sg = sum(sgList)
        sumamt_sh = sum(shList)
        #logger.info("SG list: %s" % str(sgList))
        #logger.info("SH list: %s" % str(shList))

        return "RC=0,RspMsg=PASS;sumamt_sg=%s,ecashcomponet=%s,efee=%s,sumamt_sh=%s" % (
            str(sumamt_sg), str(rtnEcashcomponet), str(rtnEFee), str(sumamt_sh))

    def get_trdpwd(self, custid):
        """查找交易密码-JZJY"""
        sql = "select trdpwd from customer where custid = %s" %(custid)
        ret = conDB.sql_select(sql, 'JZJY')
        # print(sql)
        trdpwd = ret[0][0].replace(' ','')
        return trdpwd

    def get_trdpwd_sr(self,custid):
        """查找交易密码---RZRQ"""
        sql = "select trdpwd from customer where custid = %s" %(custid)
        ret = conDB.sql_select(sql, 'RZRQ')
        # print(sql)
        trdpwd = ret[0][0].replace(' ','')
        return trdpwd

    def init_openfundposi(self,custid,ofcode,ofavl,tacode):
        """初始化开放式基金持仓"""

        # 删除此账号代码的持仓
        sql = "delete from  ofasset where custid='%s' and ofcode='%s'" % (custid, str(ofcode))
        conDB.sql_dml(sql, 'JZJY')
        # 查找基金账号
        sql = "select taacc,transacc from oftaaccinfo where custid='%s' and tacode=%s " % (custid, str(tacode))
        ret = conDB.sql_select(sql, 'JZJY')

        taacc = ret[0][0]
        transacc = ret[0][1]
        # 插入数据
        sql = "INSERT INTO ofasset(serverid, custid, fundid, orgid, taacc, ofcode, transacc, tacode, oflastbal, ofbal, ofavl, oftrdfrz, oflongfrz, lastcost, currentcost, marketvalue, shareclass, buycost, totalprofit, ofnightfrz, undistincome, fortuneid) VALUES (5, %s, %s, '1653', '%s', '%s', '%s', %s, 5000.00, 5000.00, %s, .00, .00, 1.00, 1.00, 5000.80, '0', 5000.00, .00, .00, .00, 0)" % (
        custid, custid, taacc, ofcode, transacc, tacode, ofavl)
        print('初始化开放式基金持仓----：',sql)
        conDB.sql_dml(sql, 'JZJY')

    def get_today_entrust_gs(self,custid,sno):
        """
        DB当日委托解析
        :param custid:
        :param sno:
        :return:
        """
        sql = "select ordersno,reporttime, operdate ,opertime ,stkcode,stkname,orderprice,orderqty,matchqty from gdsypt_xq_orderrec where custid = %s and ordersno=%s" % (
        custid, sno)
        print(sql)
        ret = conDB.sql_select(sql,'JZJY')

        opertime = str(ret[0][3])
        reporttime = str(ret[0][1])
        if len(opertime) == 7:
            opertime ='0' + opertime[0:5]
        elif len(opertime) == 8:
            opertime = opertime[0:6]
        if len(reporttime) == 7:
            reporttime = '0' + reporttime[0:5]
        elif len(reporttime) == 8:
            reporttime = reporttime[0:6]

        resp = {}
        resp['委托编号'] = str(ret[0][0])
        resp['报盘时间'] = reporttime
        resp['委托日期'] = ret[0][2]
        resp['委托时间'] = opertime
        resp['证券代码'] = ret[0][4].replace(' ','')
        resp['证券名称'] = ret[0][5].replace(' ','')
        resp['委托价格'] = str(ret[0][6])
        resp['委托数量'] = str(ret[0][7])
        resp['成交数量'] = str(ret[0][8])

        print('*** SQL当日委托 ***:', resp)
        return resp

    def get_today_match_gs(self, custid, sno):
        """
        DB当日成交解析
        :param custid:
        :param sno:
        :return:
        """
        sql = "select stkcode,stkname,ordersno,orderprice,orderqty,matchprice, matchqty, matchamt,matchtime,secuid,market,matchcode from gdsypt_match where matchtype ='0' and custid=%s and ordersno =%s" % (custid,sno)
        ret = conDB.sql_select(sql, 'JZJY')
        matchtime = str(ret[0][8])
        if len(matchtime) == 7:
            matchtime = '0' + matchtime[0:5]
        elif len(matchtime) == 8:
            matchtime = matchtime[0:6]

        resp = {}
        resp['证券代码'] = str(ret[0][0]).replace(' ', '')
        resp['证券名称'] = str(ret[0][1]).replace(' ', '')
        resp['委托编号'] = str(ret[0][2])
        resp['委托价格'] = str(ret[0][3])
        resp['委托数量'] = str(ret[0][4])
        resp['成交价格'] = str(ret[0][5])
        resp['成交数量'] = str(ret[0][6])
        resp['成交金额'] = str(ret[0][7])
        resp['成交时间'] = matchtime
        resp['股东代码'] = str(ret[0][9])
        resp['交易市场'] = str(ret[0][10])
        resp['成交编号'] = str(ret[0][11])

        print('*** SQL当日成交 ***:', resp)
        return resp

    def get_today_entrust_gs_sz(self, custid, sno):
        """
        DB当日委托解析 -深圳债券固收
        :param custid:
        :param sno:
        :return:
        """
        sql = "select ordersno,reporttime, operdate ,opertime ,stkcode,stkname,orderprice,orderqty,matchqty from gdsypt_xs_orderrec where custid = %s and ordersno=%s" % (
            custid, sno)
        print(sql)
        ret = conDB.sql_select(sql, 'JZJY')

        opertime = str(ret[0][3])
        reporttime = str(ret[0][1])
        if len(opertime) == 7:
            opertime = '0' + opertime[0:5]
        elif len(opertime) == 8:
            opertime = opertime[0:6]
        if len(reporttime) == 7:
            reporttime = '0' + reporttime[0:5]
        elif len(reporttime) == 8:
            reporttime = reporttime[0:6]

        resp = {}
        resp['委托编号'] = str(ret[0][0])
        resp['报盘时间'] = reporttime
        resp['委托日期'] = ret[0][2]
        resp['委托时间'] = opertime
        resp['证券代码'] = ret[0][4].replace(' ', '')
        resp['证券名称'] = ret[0][5].replace(' ', '')
        resp['委托价格'] = str(ret[0][6])
        resp['委托数量'] = str(ret[0][7])
        resp['成交数量'] = str(ret[0][8])

        print('*** SQL当日委托 ***:', resp)
        return resp

    def select_bstype_new(self, bstype):
        """
        选择港股通公司行为申报业务类型：
        """
        # 定义全局变量
        self.app = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=20)
        self.win = self.app.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 选择报价方式
        if bstype !='公司收购':
            # 点击下拉菜单
            self.AutoMainWin.ComboBoxControl(Name='业务类型:').Click()
            if bstype == '公开招股':
                self.AutoMainWin.ListItemControl(Name='公开招股').Click()
            elif bstype == '供股行权':
                self.AutoMainWin.ListItemControl(Name='供股行权').Click()
            elif bstype == '红利选择权':
                self.AutoMainWin.ListItemControl(Name='红利选择权').Click()
            else:
                print("没有适配的业务类型")
        else:
            print("公司收购")

    def select_wttype_new(self, ordertype):
        """
        选择港股通公司行为申报类型：
        """
        # 定义全局变量
        self.app = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=20)
        self.win = self.app.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 选择报价方式
        if ordertype !='申报':
            # 点击下拉菜单
            self.AutoMainWin.ComboBoxControl(Name='申报类型:').Click()
            if ordertype == '撤销':
                self.AutoMainWin.ListItemControl(Name='撤销').Click()
            elif ordertype == '查询':
                self.AutoMainWin.ListItemControl(Name='查询').Click()
            else:
                print("没有适配的申报类型")
        else:
            print("申报")

if __name__ == '__main__':
    # ret=json.loads(DataPrepare().orderStrategy({'市场': '上海','成交策略': '已报','交易类型':'买入','证券类型':'股票','品种':'A股','委托方式':'限价委托','价格':'随机价','委托量':'100'}))
    test = DataPrepare()
    # ret = test.init_fund_sr('9900000','1816003369','3900130011','0')
    # test.init_fund('1000','1653002692','0')
    # ret=test.order_strategy({'成交策略':'部成','交易类型':'买券还款'})
    # test.init_repaysellbond('3900107618','291')
    test.select_moneytype('港币')
    # ret=test.get_banktransfer('1647043044','5000003')
    # ret = test.get_all_holding_sr('1624021695','0')
    # ret = test.init_JZJY('1', '已报', 'A股','')
    # ret = test.read_market({'市场': '深港通','':'','':''})
    # ret= test.get_fundid('1653002543')
    # ret =DataPrepare().init("1", "已成", '', "A股")
    # ret = test.get_securight('科创板','0')
    # test.init_setaccout('1653032985','0000055555','股转AB','1111','6')
    # ret=test.read_moneytype({'币种':'美元'})
    # ret= test.order_withdraw({'成交策略': '已成'})
    # test.select_ordertype('五档即成转限价', '3','','卖出')
    # ret=test.getMinBuyQty('510441','etf')
    # test.init_busi_etf_ss()
    # test.init_busi_etf_ss('1653002692','1','513600','上海_跨境ETF申购')
    # test.init_openfundposi('1653000348','002230','5050','3')
    # test.get_all_holding('1653100412','512560  ','0')
    # print(ret)
    # test.select_ordertype('五档即成剩撤','1')
    # test.select_ordertype('竞价限价盘','S')
    # test.read_moneytype({'币种': '港币'})
    # test.get_trdpwd('2118010988')
    # test.init_posi_sr('3900007899','2611020754','159813','10000','0')
    # test.select_ordertype_new('现价委托')
    # test.get_today_entrust('1653033783','532')
    # test.init_posi('0136929482', '1653022301', '1653022301', '832734', '100000', '1653', '6')
    # test.init_setaccount_sr('2314105217','0602638603','股转京','股转京','B')