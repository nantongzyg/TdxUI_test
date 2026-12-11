# -*- coding: utf-8 -*-
# @Author : dl
# @Date : 2021/12/20
"""
tdx 双融-担保品买入卖出 用例
** 市场:上海\深圳
** 成交策略:已报\已成\部成
** 品种: A股
"""
import datetime
import os
import time

import pytest
from decimal import Decimal
from common.read_xlsx import get_case_data_rzrq
from config.configInfo import ROOT_DIR
from database.rzrq.DB_SRGetPrice import DBSRGetPrice
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
# case_data = get_case_data_rzrq(os.path.join(ROOT_DIR, 'testExcelData', '双融用例入参.xlsx'), '买卖参数')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '双融买卖'
#file_sheet_name = 'Sheet1'
print('filename:', filename, file_sheet_name)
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
            flag = data["当日委托校验"]
            if resp['result'] == 'NG':
                write_run_results(file_name, file_sheet_name, caseid, '','', '', '', '', 'NG', '', runtime)
            else:
                market = resp['market']
                custid = resp['custid']
                fundid = resp['fundid']
                stkcode = resp['stkcode']
                secuid = resp['secuid']
                matchsno = ''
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
                    print(stkcode, ordertype, market, price, data["委托数量"], bstype, data["证券类型"], busniesstype)
                    # 选择业务类型
                    if bstype.find('担保品') > -1:
                        res_ui = self.tdx_coll_sr(stkcode, ordertype, market, price, qty, bstype, data["证券类型"], busniesstype)
                        sno = res_ui[0]
                        maxqtyui = res_ui[1]
                        assert sno != ''
                    elif bstype.find('卖券还款') > -1 or bstype.find('买券还券') > -1:
                        res_ui = self.tdx_buysell(stkcode, '限价委托', market, price, qty, bstype, data["证券类型"], busniesstype)
                        sno = res_ui[0]
                        maxqtyui = res_ui[1]
                        time.sleep(0.5)
                        if busniesstype == '融券':
                            # 初始化数据有个时间差若遇到节假日则要修改日期
                            self.init_repaysellbond(fundid, sno)
                        if status == '部成':
                            qty = '200'
                        if bstype.find('撤单') > -1 and status == '已成':
                            qty = '200'
                        if bstype == '卖券还款':
                            self.lanbu_SR(qty, fundid, stkcode)
                        res_ui = self.tdx_coll_sr(stkcode, ordertype, market, price, qty, bstype, data["证券类型"], busniesstype)
                        sno = res_ui[0]
                        maxqtyui = res_ui[1]
                        assert sno != ''
                    elif bstype.find('直接还款') > -1 or bstype.find('直接还券') > -1:
                        res_ui = self.tdx_buysell(stkcode, '限价委托', market, price, qty, bstype, data["证券类型"], busniesstype)
                        sno = res_ui[0]

                        maxqtyui = res_ui[1]
                        if busniesstype == '融券':
                            self.init_repaysellbond(fundid, sno)
                        if status == '部成':
                            qty = '200'
                        if bstype.find('撤单') > -1 and status == '已成':
                            qty = '200'
                        self.tdx_coll_sr(stkcode, ordertype, market, price, qty, bstype, data["证券类型"], busniesstype)
                    else:
                        res_ui = self.tdx_buysell(stkcode, ordertype, market, price, qty, bstype, data["证券类型"],busniesstype)
                        sno = res_ui[0]
                        maxqtyui = res_ui[1]
                        assert sno != ''
                    # 撤单
                    if bstype.find('撤单') > -1:
                        self.tdx_withdraw('',bstype)
                        status = self.order_withdraw(tdx_case_data)
                    # 委托二次弹窗校验
                    print(res_ui[2]['qty'], res_ui[2]['stkcode'])
                    assert res_ui[2]['qty'] == qty
                    assert res_ui[2]['stkcode'] == stkcode
                    if ordertype.find('限价委托') > -1:
                        assert Decimal(res_ui[2]['price']) == Decimal(price)
                    if flag.find('当日委托校验') > -1:
                        # 当日委托导出文件
                        self.tdx_todayorder(busniesstype)
                        # 读取txt
                        res_txt = self.get_today_entrust_from_txt(sno)
                        print(
                            f"委托编号:{res_txt['entrust_no']}, 证券代码:{res_txt['stk_code']}, 买卖标志:{res_txt['buy_sell_flag']}")
                        assert res_txt['stk_code'] == stkcode
                        if ordertype.find('限价委托') > -1:
                            assert Decimal(res_txt['price']) == Decimal(str(price))
                        assert res_txt['qty'] == qty
                        if matchsno == '':
                            matchsno = res_txt['buy_sell_flag']
                        else:
                            assert matchsno == res_txt['buy_sell_flag']


                    result = 'passed'
                    print('result:', result)
                    # 写入报告
                    write_run_results(file_name, file_sheet_name, caseid, fundid, stkcode, price, sno, matchsno, result, '', runtime)
                except Exception as e:
                    errorinfo = str(e)
                    result = 'failed'
                    print('result:', result, 'errorinfo:', errorinfo)
                    # 写入报告
                    write_run_results(file_name, file_sheet_name, caseid, fundid, stkcode, price,'', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    # pytest.main(["-v", "tdx_BuySellJZ.py", "tdx_BuySellAllJZ.py"])
    # endtime = datetime.datetime.now()
    # print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
