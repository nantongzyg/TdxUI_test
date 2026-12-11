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
from datetime import datetime
import os
import time

import pytest
from common.read_xlsx import get_case_data_rzrq
from config.configInfo import ROOT_DIR
from database.rzrq.DB_SRGetPrice import DBSRGetPrice
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from business.service import KCXPService
# 读取excel
case_data = get_case_data_rzrq(os.path.join(ROOT_DIR, 'testExcelData', '双融用例入参.xlsx'), 'Sheet2')


class TestBuySR(UIFunction, DataPrepare, DBSRGetPrice, KCXPService):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_Buy_SR(self, tdx_case_data):
        timenow = datetime.now().strftime("%H%M")
        print('执行开始时间timenow:', timenow)
        if int(timenow) >= 0 and int(timenow) <= 50:
            for i in range(25):
                time.sleep(120)
                if int(timenow) >= 50:
                    break
        else:
            # excel数据解析-业务<双融买卖>
            data = self.read_excel_srinit(tdx_case_data)
            resp = self.init_RZRQ(data["市场"], data["成交策略"], data["品种"], data["业务类型"], data["证券类型"])
            market = resp['market']
            custid = resp['custid']
            fundid = resp['fundid']
            stkcode = resp['stkcode']
            stkname = resp['stkname']
            orgid = resp['orgid']
            secuid = resp['secuid']
            bstype = data["交易类型"]
            ordertype = data["委托方式"]
            busniesstype = data["业务类型"]
            qty = data["委托数量"]
            status = data["成交策略"]
            # 买入价格
            price = self.get_price_sr(data["价格"], market, stkcode)
            # 初始化账号权限
            self.init_setaccount_sr(custid, secuid, data["证券类型"], '',market)
            # 初始化资金
            self.init_fund_sr('1000000', custid, fundid, '0')
            # 初始化持仓
            self.init_posi_sr(fundid, custid, stkcode, '10000', market)
            # 登录流程
            self.tdx_login(fundid)
            # print(stkcode, ordertype, market, price, data["委托数量"], bstype, data["证券类型"],busniesstype)
            # 选择业务类型
            if bstype.find('直接还款') > -1 or bstype.find('直接还券') > -1:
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
                if bstype.find('担保品') > -1:
                    # KCBP最大交易数量
                    creditflag = self.creditflag_sr(tdx_case_data)
                    bsflag = self.get_bsflag(bstype, ordertype)
                    print('买卖类型：', bsflag, '信用交易类型：', creditflag)
                    # 查找交易密码
                    trdpwd = self.get_trdpwd_sr(custid)
                    maxqty = self.KCBP_R_410410(custid, market, secuid, fundid, stkcode, bsflag, price, '0', creditflag, '',
                                                orgid, trdpwd)
                    # ui委托
                    res_ui = self.tdx_coll_sr(stkcode,ordertype, market,price,qty,bstype,data["证券类型"], busniesstype)
                    sno = res_ui[0]
                    maxqtyui = res_ui[1]
                    orderinfoui = res_ui[2]
                    # 断言 校验
                    assert sno != ''
                    assert maxqtyui == maxqty
                    print("<UI最大可买卖:", maxqtyui, '--', 'KCBP最大可买卖:', maxqty, '>')
                elif bstype.find('卖券还款') > -1 or bstype.find('买券还券') > -1:
                    res_ui = self.tdx_buysell(stkcode, '限价委托', market, price, qty, bstype, data["证券类型"], busniesstype)
                    # print('111,',sno)
                    sno = res_ui[0]
                    # maxqtyui = res_ui[1]
                    time.sleep(0.5)
                    if busniesstype == '融券':
                        # 初始化数据(时间差若遇到节假日则要修改日期)
                        self.init_repaysellbond(fundid, sno)
                    if status == '部成':
                        qty = '200'
                    if bstype.find('撤单') > -1 and status == '已成':
                        qty = '200'
                    # KCBP最大交易数量
                    creditflag = self.creditflag_sr(tdx_case_data)
                    bsflag = self.get_bsflag(bstype, ordertype)
                    print('买卖类型：', bsflag, '信用交易类型：', creditflag)
                    # 查找交易密码
                    trdpwd = self.get_trdpwd_sr(custid)
                    maxqty = self.KCBP_R_410410(custid, market, secuid, fundid, stkcode, bsflag, price, '0', creditflag, '',
                                                orgid, trdpwd)
                    # UI 委托
                    res_ui = self.tdx_coll_sr(stkcode, ordertype, market, price, qty, bstype, data["证券类型"], busniesstype)
                    sno = res_ui[0]
                    maxqtyui = res_ui[1]
                    orderinfoui = res_ui[2]
                    # 断言 校验
                    assert sno != ''
                    assert maxqtyui == maxqty
                    print("<UI最大可买卖:", maxqtyui, '--', 'KCBP最大可买卖:', maxqty, '>')
                else:
                    # KCBP最大交易数量
                    creditflag = self.creditflag_sr(tdx_case_data)
                    bsflag = self.get_bsflag(bstype, ordertype)
                    print('买卖类型：', bsflag, '信用交易类型：', creditflag)
                    # 查找交易密码
                    trdpwd = self.get_trdpwd_sr(custid)
                    maxqty = self.KCBP_R_410410(custid, market, secuid, fundid, stkcode, bsflag, price, '0', creditflag, '',
                                                orgid, trdpwd)
                    # UI 委托
                    res_ui = self.tdx_buysell(stkcode, ordertype, market, price, qty, bstype, data["证券类型"],busniesstype)
                    sno = res_ui[0]
                    maxqtyui = res_ui[1]
                    orderinfoui = res_ui[2]
                    # 断言 校验-最大可买卖
                    assert sno != ''
                    assert maxqtyui == maxqty
                    print("<UI最大可买卖:", maxqtyui, '--', 'KCBP最大可买卖:', maxqty, '>')
                # 断言 校验-委托弹出框信息
                custid_orderui = orderinfoui['fundid']
                custid_orderui = orderinfoui['fundid']
                stkcode_orderui = orderinfoui['stkcode']
                stkname_orderui = orderinfoui['stkname']
                price_orderui = orderinfoui['price']
                qty_orderui = orderinfoui['qty']
                secuid_orderui = orderinfoui['secuid']
                assert str(custid_orderui) == str(fundid)
                assert stkcode_orderui == stkcode
                assert str(stkname_orderui) == str(stkname)
                assert str(secuid_orderui) == str(secuid)
                assert float(price_orderui) == float(price)
                assert qty_orderui == data["委托数量"]
                # 撤单
                if bstype.find('撤单') > -1:
                    self.tdx_withdraw('', bstype)
                status = self.order_withdraw(tdx_case_data)
                # 当日委托
                self.tdx_todayorder(busniesstype)
                # sql -当日委托
                sqldata_entrust = self.get_today_entrust_sr(custid, sno)
                # ui -当日委托
                uidata_entrust = self.read_txt_entrust(sno)
                # 当日委托数据校验
                securitytype = self.get_transfertype(tdx_case_data["市场"], data["证券类型"], data["品种"])
                assert uidata_entrust['委托时间'] == sqldata_entrust['委托时间']
                assert uidata_entrust['委托编号'] == sqldata_entrust['委托编号']
                assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
                assert uidata_entrust['证券名称'] == sqldata_entrust['证券名称']
                assert uidata_entrust['委托价格'] == sqldata_entrust['委托价格']
                assert uidata_entrust['委托数量'] == sqldata_entrust['委托数量']
                assert uidata_entrust['成交数量'] == sqldata_entrust['成交数量']
                assert uidata_entrust['股东代码'] == str(secuid)
                assert uidata_entrust['资金账户'] == str(fundid)
                assert uidata_entrust['交易市场'] == str(securitytype)
                assert uidata_entrust['状态说明'] == status
                # 当日成交
                if status == "已成" or status == "部成":
                    self.tdx_todaymatch(busniesstype)
                    # sql -当日成交
                    sqldata_match = self.get_today_match_sr(custid, sno)
                    # ui - 当日成交
                    uidata_match = self.read_txt_match_sr(sno)
                    # 当日成交数据校验
                    securitytype = self.get_transfertype(tdx_case_data["市场"], data["证券类型"], data["品种"])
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
                    assert uidata_match['交易市场'] == str(securitytype)
                    assert uidata_match['成交编号'] == sqldata_match['成交编号']
                # 我的持仓
                # KCBP资金查询
                fundavlkcbp = self.KCBP_R_410502(custid, fundid, '0', '', orgid, trdpwd)
                # KCBP股份明细明细
                res = self.KCBP_R_410503(custid, market, fundid, secuid, stkcode, '1', '1', '0', orgid, trdpwd)
                stkavlkcbp = res[0]
                costpricekcbp = res[1]
                profitcostkcbp = res[2]
                fundavlui = self.tdx_allholding(busniesstype)
                # sql-我的持仓
                sqldata_allholding = self.get_all_holding_sr(custid, stkcode,data["币种"])
                # ui-我的持仓
                uidata_allholding = self.read_txt_allholding(stkcode)
                # 我的持仓数据校验
                assert fundavlui == fundavlkcbp
                print("<UI资金可用余额:", fundavlui, '--', 'KCBP资金可用金额:', fundavlkcbp, '>')
                assert uidata_allholding['证券代码'] == sqldata_allholding['证券代码']
                assert uidata_allholding['证券名称'] == sqldata_allholding['证券名称']
                # assert uidata_allholding['可卖数量'] == stkavlkcbp
                # assert uidata_allholding['成本价'] == costpricekcbp
                # assert uidata_allholding['成本金额'] == profitcostkcbp



if __name__ == '__main__':
    starttime = datetime.now()
    pytest.main(["-v", "tdx_BuySellJZ.py", "tdx_BuySellAllJZ.py"])
    endtime = datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
