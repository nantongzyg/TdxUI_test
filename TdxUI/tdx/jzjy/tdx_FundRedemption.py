# -*- coding: utf-8 -*-
# @Author : dl-2021/12/09
"""
tdx 集中-场内基金 用例
上海/深圳
认购/申购/赎回
已成/部成/已报
"""
import datetime
import os
import pytest
from common.read_xlsx import get_case_data_fundjz
from database.jzjy.DB_GetCustid import DBGetCustid
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetStkcode import DBGetStkcode
from database.jzjy.DB_GetPrice import DBGetPrice
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# fundjz_data = get_case_data_fundjz(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '场内基金')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '场内基金'
print('filename:', filename, file_sheet_name)
fundjz_data = get_case_data_fundjz(file_name, file_sheet_name)

# @pytest.mark.skip(reason='跳过Test类，会跳过类中所有方法')
class TestFundJZ(UIFunction,DataPrepare,DBGetCustid,DBGetStkcode,DBGetPrice):

    @pytest.mark.parametrize('tdx_fund_data', fundjz_data)
    def test_Fund_JZ(self, tdx_fund_data):
        print('<业务类型：集中场内基金>','<用例名称：', tdx_fund_data["用例名称"],'>')
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        caseid = tdx_fund_data["case_id"]
        # 初始化查找数据
        if tdx_fund_data['市场'] == '上海':
           market = '1'
        else:
            market = '0'
        businesstype = tdx_fund_data['交易类型']
        withdraw = tdx_fund_data['业务类型']
        qty = tdx_fund_data['数量']
        orderstatus = '已报'
        custid = self.get_fundcustid(market,orderstatus)
        result=''
        try:
            if businesstype == "认购":
                stkcode = self.get_fundstkcode('认购', market, '分级母基金')
            elif businesstype == "申购":
                stkcode = self.get_fundstkcode('申购', market, 'LOF')
            elif businesstype == "赎回":
                stkcode = self.get_fundstkcode('赎回',market, '分级母基金')
        except Exception as e:
            result = 'NG'
        if result == 'NG':
            write_run_results(file_name, file_sheet_name, caseid, custid, '', '', '', '', result, '', runtime)
        else:
            # stkcode = '508000'
            secuid = self.get_db_secuid(custid, market)
            orgid = self.get_db_orgid(custid)
            print('<市场:',tdx_fund_data['市场'],'<客户代码:',custid,'><证券代码:',stkcode,'><品种：',businesstype,'><委托数量：',qty,'><委托方式： ',withdraw,'>')
            # 初始化账号权限
            self.init_setaccout(custid, secuid, '基金', '', market)
            # 初始客户风险等级
            self.set_risklevel(custid,'3','3')
            # 初始化资金
            self.init_fund('1000000', custid, 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
            try:
                # 登录
                self.CZpassword(custid)
                self.tdx_login(custid)
                # 场内基金
                sno = self.tdx_fundredemption(stkcode,qty,businesstype)
                assert sno != ''
                # 撤单
                if withdraw == '撤单':
                    self.tdx_withdraw('集中','')
                #     orderstatus = '已撤'
                # # 当日委托
                # self.tdx_todayorder('集中')
                # # sql -当日委托
                # sqldata_entrust = self.get_today_entrust(custid, sno)
                # # ui -当日委托
                # uidata_entrust = self.read_txt_entrust(sno)
                # # 当日委托数据校验
                # securitytype = tdx_fund_data["市场"] + 'A股'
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
                # assert uidata_entrust['状态说明'] == orderstatus
                matchsno = ''
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, '',sno, matchsno, result, '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode,'', '', '', result, errorinfo, runtime)

if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
