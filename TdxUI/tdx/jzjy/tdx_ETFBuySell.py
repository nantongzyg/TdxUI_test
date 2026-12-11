# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/12/15
"""
tdx 集中-ETF网下认购 用例
上海/深圳
现金认购/股票认购/申购/赎回
"""
import datetime
import os
import pytest
from common.read_xlsx import get_case_data_etfjz
from database.jzjy.DB_GetCustid import DBGetCustid
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetStkcode import DBGetStkcode
from database.jzjy.DB_GetPrice import DBGetPrice
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results


# etfjz_data = get_case_data_etfjz(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), 'Sheet5')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = 'ETF基金'
print('filename:', filename, file_sheet_name)
etfjz_data = get_case_data_etfjz(file_name, file_sheet_name)
# print('CASE:',case_data)


class TestETFbuysellJZ(UIFunction,DataPrepare,DBGetCustid,DBGetStkcode,DBGetPrice):

    @pytest.mark.parametrize('tdx_etf_data', etfjz_data)
    def test_ETFbuysell_JZ(self, tdx_etf_data):
        print('<业务类型：集中ETF买卖>','<caseid：', tdx_etf_data["case_id"],'>')
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        # 初始化查找数据
        if tdx_etf_data['市场'] == '上海':
           market = '1'
        else:
            market = '0'
        caseid = tdx_etf_data["case_id"]
        wxtype = tdx_etf_data['认购方式']
        qty = tdx_etf_data['数量']
        busniesstype = tdx_etf_data['业务类型']
        custid = self.get_custid(market,'部成')
        secuid = self.get_db_secuid(custid, market)
        orgid = self.get_db_orgid(custid)
        markettype= tdx_etf_data['市场']+'_'+wxtype
        print(markettype)
        # 初始化账号权限
        self.init_setaccout(custid, secuid, 'ETF', '', market)
        # 初始化资金
        self.init_fund('99000000', custid, 0)
        print('<客户代码：',custid,'>', '<股东代码：', secuid, '>')
        try:
            if wxtype == '申购':
                stkcode = self.get_etf_code(market,markettype)[0]
                print(custid,market,stkcode,markettype)
                self.init_busi_etf_ss(custid,market,stkcode,markettype)
                orderqty = self.getMinBuyQty(stkcode, 'etf')
                self.CZpassword(custid)
                self.tdx_login(custid)
                sno = self.tdx_ETFbuysell(stkcode, '', wxtype, orderqty)
            elif wxtype == "赎回":
                ret = self.get_etf_code(market, markettype)
                stkcode = ret[0]
                etfcode = ret[1]
                print('stkcode1',stkcode)
                self.init_busi_etf_ss(custid, market, stkcode ,markettype)
                orderqty = self.getMinBuyQty(stkcode, 'etf')
                print('etfstkcode2:', etfcode)
                self.init_posi(secuid, custid, custid, etfcode, orderqty, orgid, market)
                # print('etf ---qty:',orderqty)
                self.CZpassword(custid)
                self.tdx_login(custid)
                sno = self.tdx_ETFbuysell(stkcode, '', wxtype, str(orderqty))
            else:
                stkcodelist = self.get_wxstkcode(market,wxtype)
                print(stkcodelist)
                stkcode = stkcodelist[0]
                stkname = stkcodelist[1]
                etfcode = stkcodelist[2]
                # 初始化持仓
                self.init_posi(secuid, custid, custid, etfcode, '90000000', orgid, market)
                # 登录
                self.CZpassword(custid)
                self.tdx_login(custid)
                # ETF基金
                sno = self.tdx_ETFbuysell(stkcode, etfcode, wxtype, qty)
            print('<客户代码:', custid, '><证券代码:', stkcode, '><委托量：', qty, '>')
            # 撤单
            print(wxtype+busniesstype)
            if busniesstype == '撤单':
                self.tdx_withdraw(wxtype+busniesstype,'')
            assert sno != ''
            # 当日委托
            # self.tdx_todayorder('集中')
            # # sql -当日委托
            # sqldata_entrust = self.get_today_entrust(custid, sno)
            # # ui -当日委托
            # uidata_entrust = self.read_txt_entrust(sno)
            # # 当日委托数据校验
            # securitytype = self.get_transfertype(tdx_etf_data["市场"], '基金', 'A股')
            # assert uidata_entrust['委托时间'] == sqldata_entrust['委托时间']
            # assert uidata_entrust['委托编号'] == sqldata_entrust['委托编号']
            # assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
            # assert uidata_entrust['证券名称'] == sqldata_entrust['证券名称']
            # assert uidata_entrust['委托价格'] == sqldata_entrust['委托价格']
            # assert uidata_entrust['委托数量'] == sqldata_entrust['委托数量']
            # assert uidata_entrust['成交数量'] == sqldata_entrust['成交数量']
            # assert uidata_entrust['股东代码'] == str(secuid)
            # assert uidata_entrust['资金账户'] == str(custid)
            # assert uidata_entrust['交易市场'] == str(securitytype)
            matchsno = ''
            result = 'passed'
            print('result:', result)
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, custid, stkcode,'', sno, matchsno, result, '', runtime)

        except Exception as e:
            errorinfo = str(e)
            if errorinfo == 'list index out of range':
                result = 'NG'
            else:
                result = 'failed'
            print('result:', result, 'errorinfo:', errorinfo)
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, custid, '','', '', '', result, errorinfo, runtime)

if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
