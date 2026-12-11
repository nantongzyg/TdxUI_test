# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2023/10/26
"""
tdx 上海/深圳债券固收买卖测试
** 市场:沪/深
** 成交策略:已报\已成\部成
** 品种: A股
"""
import datetime
import os
import sys
import time

import pytest
from common.read_xlsx import get_case_data_jzjy
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from database.jzjy.DB_GetStkcode import DBGetStkcode
from config.configInfo import ROOT_DIR
from business.service import KCXPService
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results



# case_data = get_case_data_jzjy(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '普通买卖')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '债券固收'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestBondBSJZ(DataPrepare, DBGetPrice, DBGetQty,UIFunction, KCXPService, DBGetStkcode):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_BondBuySell_JZ(self, tdx_case_data):
        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_init(tdx_case_data)
        resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"],data["证券类型"], data["股转层级"])
        caseid = data["case_id"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        status = data["成交策略"]
        jstype = data["股转层级"]
        market = data["市场"]
        if resp['result'] == 'NG':
            write_run_results(file_name, file_sheet_name, caseid, '','', '', '', '', 'NG', '', runtime)
        else:
            market = resp['market']
            custid = resp['custid']
            stkcode = resp['stkcode']
            orgid = resp['orgid']
            secuid = resp['secuid']
            if bstype.find('询价报价') > -1:
                custid = '1653048477'
                stkcode = '019626'
            if bstype.find('询价成交') > -1:
                custid = '1653048477'
                stkcode = '018012'
            if bstype.find('点击成交') > -1:
                custid = '1653048477'
                stkcode = '019626'
            if jstype.find('资产支持证券') > -1:
                custid = '1653016504'
                stkcode = '501000'
            print(custid)
            # 买入价格
            price = self.get_price(data["价格"], market, stkcode)
            print('价格获取成功')
            # 初始化账号权限
            self.init_setaccout(custid, secuid, data["证券类型"], '', market)
            print('初始化账号权限成功')
            # 初始化资金
            self.init_fund('99000000', self.get_fundid(custid), 0)
            print('初始化资金成功')
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
            print('初始化持仓成功')
            try:
                # 登录流程
                self.CZpassword(custid)
                self.tdx_login(custid)
                res_ui = ''
                sno = ''
                # 买卖
                if market == '1':
                    res_ui = self.tdx_gs_sh(stkcode, price, data["委托数量"], bstype, 'i020055806', jstype)
                    sno = res_ui[0]
                    maxqtyui = res_ui[1]
                elif market == '0':
                    sno = self.tdx_gs_sz(stkcode, price, data["委托数量"], bstype, 'i020055806', jstype)
                    #market = '深圳债券'
                    # self.tdx_login('1653032985')
                    # res_ui = self.tdx_gs_sz(stkcode, price, data["委托数量"], '确认')
                else:
                    print('无此市场')
                assert sno != ''
                # 撤单
                if bstype.find('撤') > -1:
                    self.tdx_withdrawnew_gs(bstype, market)
                    time.sleep(3)
                    if status == '已报':
                        status = '已撤'
                    elif status == '部成':
                        status = '部撤'
                    else:
                        pass
                # # 当日委托
                # self.tdx_neworder_gs('委托', status, bstype)
                # # sql -当日委托
                # # ui -当日委托
                # if market.find('深圳') > -1:
                #     sqldata_entrust = self.get_today_entrust_gs_sz(custid, sno)
                #     print('sql当日委托:', sqldata_entrust)
                #     uidata_entrust = self.read_txt_gs_order_sz(sno)
                # else:
                #     sqldata_entrust = self.get_today_entrust_gs(custid, sno)
                #     print('sql当日委托:', sqldata_entrust)
                #     uidata_entrust = self.read_txt_gs_order(sno)
                # print('ui当日委托:', uidata_entrust)
                # # 当日委托数据校
                # assert uidata_entrust['委托时间'] == sqldata_entrust['委托时间']
                # assert uidata_entrust['委托编号'] == sqldata_entrust['委托编号']
                # assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
                # assert uidata_entrust['委托价格'] == sqldata_entrust['委托价格']
                # assert uidata_entrust['委托数量'] == sqldata_entrust['委托数量']
                # if bstype.find('协商成交') > -1 and market == '1':
                #     assert uidata_entrust['证券名称'] == sqldata_entrust['证券名称']
                #     assert uidata_entrust['对方交易员代码'] == 'Z05101'
                #     assert uidata_entrust['约定序号'] == '123'
                # matchsno = ''
                # # 当日成交-部成无成交
                # # if status == "已成":
                # #     self.tdx_neworder_gs('成交','','')
                # #     # sql -当日成交
                # #     sqldata_match = self.get_today_match_gs(custid, sno)
                # #     # ui - 当日成交
                # #     uidata_match = self.read_txt_gs_match(sno)
                # #     # 当日成交数据校验
                # #     assert uidata_match['证券代码'] == sqldata_match['证券代码']
                # #     assert uidata_match['证券名称'] == sqldata_match['证券名称']
                # #     assert uidata_match['委托编号'] == sqldata_match['委托编号']
                # #     assert uidata_match['委托价格'] == sqldata_match['委托价格']
                # #     assert uidata_match['委托数量'] == sqldata_match['委托数量']
                # #     assert uidata_match['成交价格'] == sqldata_match['成交价格']
                # #     assert uidata_match['成交数量'] == sqldata_match['成交数量']
                # #     assert uidata_match['成交金额'] == sqldata_match['成交金额']
                # #     assert uidata_match['成交时间'] == sqldata_match['成交时间']
                # #     assert uidata_match['成交编号'] == sqldata_match['成交编号']
                # # # KCBP资金查询123123
                # # trdpwd = self.get_trdpwd(custid)
                # # fundavlkcbp = self.KCBP_410502(custid, '0', '', orgid, trdpwd)
                # # KCBP股份明细明细
                # # res = self.KCBP_410503(market, custid, secuid, stkcode, '1', '1', '0', orgid, trdpwd)
                # # stkavlkcbp = res[0]
                # # costpricekcbp = res[1]
                # # profitcostkcbp = res[2]
                # # 我的持仓UI
                # self.tdx_neworder('持仓')
                # # # sql-我的持仓
                # sqldata_allholding = self.get_all_holding(custid, stkcode, data["币种"])
                # # # ui-我的持仓
                # uidata_allholding = self.read_txt_allholdingnew(stkcode)
                # print('sqldata_allholding:',sqldata_allholding, 'uidata_allholding:',uidata_allholding)
                # # # 我的持仓数据校验
                # if bstype.find('协商成交') > -1:
                #     assert uidata_allholding['证券名称'] == sqldata_allholding['证券名称']
                # assert uidata_allholding['证券代码'] == sqldata_allholding['证券代码']
                # assert uidata_allholding['可用'] == sqldata_allholding['可用']
                # assert uidata_allholding['余额'] == sqldata_allholding['总资产']
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["tdx_BondBuySell.py", "-v", "-s"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
