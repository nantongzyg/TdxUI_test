# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2022/02/10
"""
tdx 集中-闪电买入卖出 用例
** 市场:上海\深圳
** 成交策略:已报\已成\部成
** 品种: A股
"""
import datetime
import os
import pytest
from decimal import Decimal
from common.read_xlsx import get_case_data_jzjy
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
# case_data = get_case_data_jzjy(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '闪电下单')

pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '闪电下单'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestFlashBuyJZ(DataPrepare, DBGetPrice, DBGetQty,UIFunction):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_FlashBuy_JZ(self, tdx_case_data):
        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_init(tdx_case_data)
        resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"],data["证券类型"], data["股转层级"])
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        status = data["成交策略"]
        stktype= data["证券类型"]
        securityType = data["品种"]
        caseid = data["case_id"]
        if stktype == '科创板':
            securityType = '科创板'
        elif stktype == '创业板':
            securityType = '创业板'
        else:
            securityType = securityType
        if resp['result'] == 'NG':
            write_run_results(file_name, file_sheet_name, caseid, '','', '', '', '', 'NG', '', runtime)
        else:
            market = resp['market']
            custid = resp['custid']
            stkcode = resp['stkcode']
            orgid = resp['orgid']
            secuid = resp['secuid']
            # 买入价格
            price = self.get_price(data["价格"], market, stkcode)
            # 初始化账号权限
            self.init_setaccout(custid, secuid, data["证券类型"], '', market)
            # 初始化资金
            self.init_fund('1000000', self.get_fundid(custid), 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
            try:
                # 登录流程
                self.CZpassword(custid)
                self.tdx_login(custid)
                # 买卖
                result = self.tdx_flashbuysell(stkcode, ordertype, market, price, data["委托数量"], bstype, data["证券类型"],'')
                sno = result[0]
                res_window = result[1]
                # 委托二次弹窗校验
                assert res_window['qty'] == data["委托数量"]
                assert res_window['stkcode'] == stkcode
                if ordertype.find('限价委托') > -1:
                    assert Decimal(res_window['price']) == Decimal(str(price))
                assert res_window['secuid'] == resp['secuid']
                if res_window == '':
                    assert sno != ''
                    result = 'passed'
                else:
                    errorinfo = res_window
                    result = 'failed'

                matchsno = ''
                result = 'passed'
                # print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, matchsno, result, '', runtime)

            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, '', '', '', result, errorinfo, runtime)

if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
