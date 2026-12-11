# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/11/25
"""
tdx 集中-港股通买入卖出 用例
** 市场:沪港通\深港通
** 成交策略:已报\已成\部成
** 品种: 股票
** 类型：整手卖出\零股卖出
"""
import datetime
import os
import pytest
from common.read_xlsx import get_case_data_ggtjz
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
# case_data = get_case_data_ggtjz(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '港股通参数')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '港股通参数'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_ggtjz(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestGGTBuyJZ(UIFunction,DataPrepare, DBGetPrice, DBGetQty):

    # @pytest.mark.flaky(reruns=2, reruns_delay=2)
    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_GGTBuy_JZ(self, tdx_case_data):
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        # excel数据解析
        data = self.read_excel_ggtinit(tdx_case_data)
        resp = self.init_GGTJZJY(data["市场"], data["成交策略"])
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
            # 买入价格
            price = self.get_close_price(stkcode)
            # 初始化账号权限
            self.init_setaccout(custid, secuid,'', '', market)
            # 初始化持仓
            if data["处理方式"] == "碎股卖出":
                self.init_posi(secuid, custid, custid, stkcode, '55', orgid, market)
            else:
                self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
            try:
                # 登录流程
                self.CZpassword(custid)
                self.tdx_login(custid)
                # 港股通委托
                sno = self.tdx_ggtbuysell(stkcode, ordertype, market, price, data["委托数量"], bstype, data["处理方式"])
                assert sno != ''
                # 撤单
                if bstype == '买入撤单' or bstype == '卖出撤单':
                    self.tdx_withdraw('港股通','')
                    status = self.order_withdraw(tdx_case_data)
                # 当日委托
                # self.tdx_ggttodayorder()
                # # sql -当日委托
                # sqldata_entrust = self.get_today_ggtentrust(custid, sno)
                # # ui -当日委托
                # uidata_entrust = self.read_txt_ggtentrust(sno)
                # 当日委托数据校验
                # if status == "已报":
                #     status = "已受理"
                # assert uidata_entrust['状态说明'] == status
                matchsno = ''
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, matchsno, result, '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price ,'', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v", "tdx_GGTBuySellJZ.py"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
