# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/11/18
"""
tdx 集中-买入卖出 用例
** 市场:上海\深圳\股转\京
** 成交策略:已报\已成\部成
** 品种: A股\B股\京A
** 股转层级:基础层\创新层
"""
import datetime
import os
import sys
from decimal import Decimal
import pytest
from common.read_xlsx import get_case_data_jzjy
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from business.service import KCXPService
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results


# case_data = get_case_data_jzjy(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '普通买卖')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '普通买卖'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestBuyJZ(DataPrepare, DBGetPrice, DBGetQty,UIFunction, KCXPService):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_Count_Funcid(self, tdx_case_data):
        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_init(tdx_case_data)
        resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"], data["证券类型"], data["股转层级"])
        caseid = data["case_id"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        status = data["成交策略"]
        stktype = data["证券类型"]
        securityType = data["品种"]
        stkfc = data["股转层级"]
        matchsno = data["成交编号"]
        flag = data["当日委托校验"]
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
            self.init_fund('99000000', self.get_fundid(custid), 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
            try:
                # 登录流程
                self.CZpassword(custid)
                self.tdx_login(custid)
                # 买卖
                res_ui = self.tdx_buysell(stkcode, ordertype, market, price, data["委托数量"], bstype, data["证券类型"],'')
                sno = res_ui[0]
                maxqtyui = res_ui[1]
                res_window = res_ui[2]
                assert sno != ''
                # 撤单
                if bstype == '买入撤单' or bstype == '卖出撤单':
                    self.tdx_withdraw('集中','')
                    # status = self.order_withdraw(tdx_case_data)
                #委托二次弹窗校验
                assert res_window['qty'] == data["委托数量"]
                assert res_window['stkcode'] == stkcode
                assert res_window['bstype'] == bstype
                assert res_window['ordertype'] == ordertype
                if ordertype.find("限价委托") > -1:
                    assert res_window['price'] == str(price)
                else:
                    if market == '1': #沪市保护限价
                        assert res_window['proprice'] == res_ui[3]
                # # 当日委托接口数据校验
                res_entrust = self.todayentrust(custid, sno)
                assert res_entrust["data"][0]["stkcode"].strip() == stkcode
                assert res_entrust["data"][0]["orderqty"].strip() == data["委托数量"]
                if flag.find('当日委托校验') > -1:
                    # 当日委托导出文件
                    self.tdx_todayorder('集中')
                    #读取txt
                    res_txt = self.get_today_entrust_from_txt(sno)
                    print(f"委托编号:{res_txt['entrust_no']}, 证券代码:{res_txt['stk_code']}, 买卖标志:{res_txt['buy_sell_flag']}")
                    assert res_txt['stk_code'] == stkcode
                    if ordertype.find('限价委托') > -1:
                        assert Decimal(res_txt['price']) == Decimal(str(price))
                    assert res_txt['qty'] == data["委托数量"]
                    if matchsno == '':
                        matchsno = res_txt['buy_sell_flag']
                    else:
                        assert matchsno == res_txt['buy_sell_flag']

                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, matchsno, result, '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, '', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
