# -*- coding: utf-8 -*-


import datetime
import os
import time

import pytest
from common.read_xlsx import get_case_data_rzrq
from config.configInfo import ROOT_DIR
from database.rzrq.DB_SRGetPrice import DBSRGetPrice
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = os.environ.get("STEP_SIZE")
case_data = get_case_data_rzrq(file_name, file_sheet_name)


class TestBuySR(UIFunction, DataPrepare, DBSRGetPrice):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_Buy_SR(self, tdx_case_data):
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        caseid = tdx_case_data["case_id"]
        # excel数据解析-业务<双融买卖>
        timenow = datetime.datetime.now().strftime("%H%M")
        print('执行开始时间timenow:', timenow)
        if int(timenow) >= 0 and int(timenow) <= 50:
            for i in range(25):
                time.sleep(120)
                if int(timenow) >= 50:
                    break
        else:
            data = self.read_excel_srinit(tdx_case_data)
            resp = self.init_RZRQ(data["市场"], data["成交策略"], data["品种"], data["业务类型"], data["证券类型"])
            bstype = data["交易类型"]
            ordertype = data["委托方式"]
            busniesstype = data["业务类型"]
            qty = data["委托数量"]
            status = data["成交策略"]
            if resp['result'] == 'NG':
                write_run_results(file_name, file_sheet_name, caseid, '','', '', '', '', 'NG', '', runtime)
            else:
                market = resp['market']
                custid = resp['custid']
                fundid = resp['fundid']
                stkcode = resp['stkcode']
                secuid = resp['secuid']
                # 买入价格
                price = self.get_price_sr(data["价格"], market, stkcode)
                # 初始化账号权限
                self.init_setaccount_sr(custid, secuid, data["证券类型"], data["证券类型"], market)
                # 初始化资金
                self.init_fund_sr('1000000', custid, fundid, '0')
                # 初始化持仓
                self.init_posi_sr(fundid, custid, stkcode, '10000', market)
                try:
                    # 登录流程
                    self.tdx_login(fundid)
                    print(stkcode, ordertype, market, price, data["委托数量"], bstype, data["证券类型"],busniesstype)
                    # 选择业务类型
                    # 买卖
                    if file_sheet_name == '双融经典交易步长数量':
                        res_ui = self.tdx_buysell_sr_static_trade_step_size(stkcode, ordertype, market, price,
                                                                         data["委托数量"],
                                                                         bstype, data["证券类型"], busniesstype)
                    elif file_sheet_name == '双融平面交易步长数量':
                        res_ui = self.tdx_buysell_sr_plane_trade_step_size(stkcode, ordertype, market, price, data["委托数量"],
                                                                        bstype, data["证券类型"], busniesstype)
                    elif file_sheet_name == '双融闪电交易步长数量':
                        res_ui = self.tdx_buysell_sr_flash_step_size(stkcode, ordertype, market, price, data["委托数量"],
                                                                  bstype,
                                                                  data["证券类型"], busniesstype)
                    else:

                        res_ui = 0
                    result = 'passed' if res_ui == 1 else 'failed'
                    assert res_ui == 1, f"交易执行失败，当前 res_ui 的值为: {res_ui}"
                    # 写入报告
                    sno = matchsno = ''
                    write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, matchsno, result,
                                      '',
                                      runtime)
                except Exception as e:
                    errorinfo = str(e)
                    result = 'failed'
                    print('result:', result, 'errorinfo:', errorinfo)
                    # 写入报告
                    write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, '', '', result,
                                      errorinfo,
                                      runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
