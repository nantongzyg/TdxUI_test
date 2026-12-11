# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/11/20
"""
tdx 买入测试
"""
import datetime
from datetime import datetime
import os
import time

import pytest

from common.public_funciton import PublicFunc
from common.read_xlsx import get_case_data_jzjy
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from business.service import KCXPService

# 读取excel
#case_data = get_case_data_jzjy(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '普通买卖')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '普通买卖'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestBuyAllJZ( DataPrepare, DBGetPrice, DBGetQty,UIFunction,KCXPService):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_BuyAll_JZ(self, tdx_case_data):
        # excel数据解析
        timenow = datetime.now().strftime("%H%M")
        print('执行开始时间timenow:', timenow)
        if int(timenow) >= 0 and int(timenow) <= 50:
            for i in range(25):
                time.sleep(120)
                if int(timenow) >= 50:
                    break
        else:
            data = self.read_excel_init(tdx_case_data)
            resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"],data["证券类型"], data["股转层级"])
            market = resp['market']
            custid = resp['custid']
            stkcode = resp['stkcode']
            stkname = resp['stkname']
            orgid = resp['orgid']
            secuid = resp['secuid']
            bstype = data["交易类型"]
            stktype = data["证券类型"]
            ordertype = data["委托方式"]
            status = data["成交策略"]
            # print(resp)
            # 买入价格
            price = self.get_price(data["价格"], market, stkcode)
            # 初始化账号权限
            self.init_setaccout(custid, secuid, data["证券类型"], '', market)
            # 初始化资金
            self.init_fund('500000', self.get_fundid(custid), 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
            # KCBP最大交易数量
            bsflag = self.get_bsflag(bstype, ordertype)
            print('买卖类型：', bsflag)
            # 查找交易密码
            trdpwd = self.get_trdpwd(custid)
            maxqty = self.KCBP_410410(market, secuid,custid,stkcode, bsflag, price,orgid, trdpwd)
            # 登录流程
            self.tdx_login(custid)
            # 买入
            res_ui = self.tdx_buysell(stkcode, ordertype, market, price, data["委托数量"], bstype, data["品种"],'')
            sno = res_ui[0]
            maxqtyui = res_ui[1]
            orderinfoui = res_ui[2]
            # print('1111',orderinfoui)
            custid_orderui = orderinfoui['fundid']
            stkcode_orderui = orderinfoui['stkcode']
            price_orderui = orderinfoui['price']
            qty_orderui = orderinfoui['qty']
            secuid_orderui = orderinfoui['secuid']
            # 断言 校验-委托弹出框信息-最大可买卖
            assert sno != ''
            assert maxqtyui == maxqty
            if stktype != '基金':
                stkname_orderui = orderinfoui['stkname']
                assert str(stkname_orderui) == str(stkname)
            assert str(custid_orderui) == str(custid)
            assert stkcode_orderui == stkcode
            assert str(secuid_orderui) == str(secuid)
            assert float(price_orderui) == float(price)
            assert qty_orderui == data["委托数量"]
            print("<UI最大可买卖:",maxqtyui,'--','KCBP最大可买卖:', maxqty,'>')
            # 撤单
            if bstype == '买入撤单' or bstype == '卖出撤单':
                self.tdx_withdraw('集中','')
            status = self.order_withdraw(tdx_case_data)
            # 当日委托
            self.tdx_todayorder('集中')
            # sql -当日委托
            sqldata_entrust = self.get_today_entrust(custid, sno)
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
            assert uidata_entrust['资金账户'] == str(custid)
            assert uidata_entrust['交易市场'] == str(securitytype)
            assert uidata_entrust['状态说明'] == status
            # 当日成交
            if status == "已成" or status == "部成":
                self.tdx_todaymatch('')
                # sql -当日成交
                sqldata_match = self.get_today_match(custid, sno)
                # ui - 当日成交
                uidata_match = self.read_txt_match(sno)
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
                assert uidata_match['交易市场'] == str(securitytype)
                assert uidata_match['成交编号'] == sqldata_match['成交编号']
            # 我的持仓
            # KCBP资金查询
            fundavlkcbp = self.KCBP_410502(custid, '0', '', orgid, trdpwd)
            # KCBP股份明细明细
            res = self.KCBP_410503(market, custid, secuid, stkcode, '1', '1', '0', orgid, trdpwd)
            stkavlkcbp = res[0]
            costpricekcbp = res[1]
            profitcostkcbp = res[2]
            # 我的持仓UI
            fundavlui = self.tdx_neworder('持仓')
            # sql-我的持仓
            sqldata_allholding = self.get_all_holding(custid, stkcode, data["币种"])
            # ui-我的持仓
            uidata_allholding = self.read_txt_allholdingnew(stkcode)
            # 我的持仓数据校验
            assert fundavlui == fundavlkcbp
            print("<UI资金可用余额:", fundavlui,'--', 'KCBP资金可用金额:', fundavlkcbp,'>')
            assert uidata_allholding['证券代码'] == sqldata_allholding['证券代码']
            assert uidata_allholding['证券名称'] == sqldata_allholding['证券名称']
            # assert uidata_allholding['可卖数量'] == stkqtykcbp
            # assert uidata_allholding['成本价'] == costpricekcbp
            # assert uidata_allholding['成本金额'] == profitcostkcbp
            # assert uidata_allholding['买入冻结'] == sqldata_allholding['买入冻结']
            # assert uidata_allholding['卖出冻结'] == sqldata_allholding['卖出冻结']
            # assert uidata_allholding['在途买入'] == sqldata_allholding['在途买入']
            # assert uidata_allholding['在途卖出'] == sqldata_allholding['在途卖出']
            # assert uidata_allholding['股东代码'] == str(secuid)
            # assert uidata_allholding['交易市场'] == str(securitytype)


if __name__ == '__main__':
    starttime = datetime.now()
    pytest.main(["-v", "tdx_BuySellAllJZ.py"])
    endtime = datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
