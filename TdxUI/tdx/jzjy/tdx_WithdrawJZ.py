# -*- coding: utf-8 -*-
# @Author : dl
"""
tdx 集中- 撤单 用例
** 市场:上海\深圳\股转\京
** 成交策略:已报\部成
** 品种: A股\B股\京A
** 股转层级:基础层\创新层
"""
import datetime
import os
import pytest
from common.read_xlsx import get_case_data_jzjy
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare

# 读取excel
case_data = get_case_data_jzjy(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), 'Sheet2')

class TestBuyJZ(UIFunction, DataPrepare, DBGetPrice, DBGetQty):

    # @pytest.mark.flaky(reruns=2, reruns_delay=2)
    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_Buy_JZ(self, tdx_case_data):
        # excel数据解析
        data = self.read_excel_init(tdx_case_data)
        resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"], data["股转层级"])
        market = resp['market']
        custid = resp['custid']
        stkcode = resp['stkcode']
        orgid = resp['orgid']
        secuid = resp['secuid']
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        print("<撤单:撤单>")
        # 买入价格
        price = self.get_price(data["价格"], market, stkcode)
        # 初始化账号权限
        self.init_setaccout(custid, secuid, data, '', market)
        # 初始化资金
        self.init_fund('1000000', self.get_fundid(custid), 0)
        # 初始化持仓
        self.init_posi(secuid, custid, custid, stkcode, '100000', orgid, market)
        # 登录流程
        self.CZpassword(custid)
        self.tdx_login(custid)
        # 买卖
        sno = self.tdx_buysell(stkcode, ordertype, market, price, data["委托数量"], bstype, data["证券类型"])
        assert sno != ''
        #撤单
        self.tdx_withdraw('集中','')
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
        assert uidata_entrust['交易市场'] == securitytype
        assert uidata_entrust['状态说明'] == str(self.order_withdraw(tdx_case_data))


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v", "tdx_BuySellJZ.py", "tdx_BuySellAllJZ.py"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
