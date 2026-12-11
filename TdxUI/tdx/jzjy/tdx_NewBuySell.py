# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2023/10/10
"""
tdx 新三板买卖测试
** 市场:沪深
** 成交策略:已报\已成\部成
** 品种: 新三板
"""

import time
import datetime
import os
import sys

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
file_sheet_name = '新三板'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestBuyJZ(DataPrepare, DBGetPrice, DBGetQty,UIFunction, KCXPService, DBGetStkcode):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_Buy_JZ(self, tdx_case_data):
        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_init(tdx_case_data)
        resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"],data["证券类型"], data["股转层级"])
        caseid = data["case_id"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        status = data["成交策略"]
        if resp['result'] == 'NG':
            write_run_results(file_name, file_sheet_name, caseid, '','', '', '', '', 'NG', '', runtime)
        else:
            market = resp['market']
            custid = resp['custid']
            stkcode = resp['stkcode']
            orgid = resp['orgid']
            secuid = resp['secuid']
            # if bstype.find('可转债') > -1:
            #     stkcode = self.get_newstkcodekzz()
            # 买入价格
            price = self.get_price(data["价格"], market, stkcode)
            # 初始化账号权限
            self.init_setaccout(custid, secuid, data["证券类型"], '', market)
            # 初始化资金
            self.init_fund('99000000', self.get_fundid(custid), 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '1000000', orgid, market)
            try:
                # 登录流程
                self.CZpassword(custid)
                self.tdx_login(custid)
                # 买卖
                res_ui = self.tdx_newbuysell(stkcode, ordertype, price, data["委托数量"], bstype)
                sno = res_ui[0].replace(' ','').replace('是: ','')
                maxqtyui = res_ui[1]
                assert sno != ''
                # 撤单
                if bstype.find('撤') > -1:
                    self.tdx_withdrawnew()
                    time.sleep(3)
                    if status == '已报':
                        status = '已撤'
                    elif status == '部成':
                        status = '部撤'
                    else:
                        pass
                # 当日委托
                self.tdx_neworder('委托')
                # sql -当日委托
                sqldata_entrust = self.get_today_entrust(custid, sno)
                print('sql当日委托:',sqldata_entrust)
                # ui -当日委托
                uidata_entrust = self.read_txt_entrustnew(sno,'')
                print('ui当日委托:', uidata_entrust)
                # 当日委托数据校验
                securitytype = self.get_transfertype(tdx_case_data["市场"], data["证券类型"], data["品种"])
                assert uidata_entrust['委托时间'] == sqldata_entrust['委托时间']
                assert uidata_entrust['委托编号'] == sqldata_entrust['委托编号']
                assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
                assert uidata_entrust['证券名称'] == sqldata_entrust['证券名称']
                assert uidata_entrust['委托价格'] == sqldata_entrust['委托价格']
                assert uidata_entrust['委托数量'] == sqldata_entrust['委托数量']
                #assert uidata_entrust['成交数量'] == sqldata_entrust['成交数量']
                assert uidata_entrust['股东代码'] == str(secuid)
                assert uidata_entrust['资金账户'] == str(custid)
                # assert uidata_entrust['交易市场'] == str(securitytype)
                if tdx_case_data["品种"] == "A股" or tdx_case_data["品种"] == "两网退市可转债":
                    assert uidata_entrust['交易市场'] == "股转A"
                else:
                    assert uidata_entrust['交易市场'] == "股转B"
                #assert uidata_entrust['状态说明'] == status

                matchsno = ''
                # 当日成交
                if status == "已成" or status == "部成":
                    self.tdx_neworder('成交')
                    # sql -当日成交
                    sqldata_match = self.get_today_match(custid, sno)
                    # ui - 当日成交
                    uidata_match = self.read_txt_matchnew(sno,'')
                    # 当日成交数据校验
                    assert uidata_match['证券代码'] == sqldata_match['证券代码']
                    assert uidata_match['证券名称'] == sqldata_match['证券名称']
                    assert uidata_match['委托编号'] == sqldata_match['委托编号']
                    assert uidata_match['委托价格'] == sqldata_match['委托价格']
                    assert uidata_match['委托数量'] == sqldata_match['委托数量']
                    assert uidata_match['成交价格'] == sqldata_match['成交价格']
                    assert uidata_match['成交数量'] == sqldata_match['成交数量']
                    assert uidata_match['成交金额'] == sqldata_match['成交金额']
                    assert uidata_match['成交时间'] == sqldata_match['成交时间']
                    assert uidata_match['股东代码'] == str(secuid)
                    #assert uidata_match['交易市场'] == str(securitytype)
                    if tdx_case_data["品种"] == "A股" or tdx_case_data["品种"] == "两网退市可转债":
                        assert uidata_entrust['交易市场'] == "股转A"
                    else:
                        assert uidata_entrust['交易市场'] == "股转B"
                    assert uidata_match['成交编号'] == sqldata_match['成交编号']
                # trdpwd = self.get_trdpwd(custid)
                # fundavlkcbp = self.KCBP_410502(custid, '0', '', orgid, trdpwd)
                # KCBP股份明细明细
                # res = self.KCBP_410503(market, custid, secuid, stkcode, '1', '1', '0', orgid, trdpwd)
                # stkavlkcbp = res[0]
                # costpricekcbp = res[1]
                # profitcostkcbp = res[2]
                # 我的持仓UI
                self.tdx_neworder('持仓')
                # sql-我的持仓
                sqldata_allholding = self.get_all_holding(custid, stkcode, data["币种"])
                # ui-我的持仓
                uidata_allholding = self.read_txt_allholdingnew(stkcode)
                print('sqldata_allholding:',sqldata_allholding, 'uidata_allholding:',uidata_allholding)
                # 我的持仓数据校验
                assert uidata_allholding['证券代码'] == sqldata_allholding['证券代码']
                assert uidata_allholding['证券名称'] == sqldata_allholding['证券名称']
                assert uidata_allholding['可用'] == sqldata_allholding['可用']
                assert uidata_allholding['余额'] == sqldata_allholding['总资产']
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, matchsno, result, '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
