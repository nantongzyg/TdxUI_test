# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/11/26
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

# 读取excel
case_data = get_case_data_ggtjz(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '港股通参数')

class TestGGTBuyAllJZ(UIFunction,DataPrepare, DBGetPrice, DBGetQty):

    # @pytest.mark.flaky(reruns=2, reruns_delay=2)
    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_GGTBuyAll_JZ(self, tdx_case_data):
        # excel数据解析
        data = self.read_excel_ggtinit(tdx_case_data)
        resp = self.init_GGTJZJY(data["市场"], data["成交策略"])
        market = resp['market']
        custid = resp['custid']
        stkcode = resp['stkcode']
        orgid = resp['orgid']
        secuid = resp['secuid']
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        status = data["成交策略"]
        # 买入价格
        price = self.get_close_price(stkcode)
        # 初始化账号权限
        self.init_setaccout(custid, secuid,'', '', market)
        # 初始化持仓
        if data["处理方式"] == "碎股卖出":
            self.init_posi(secuid, custid, custid, stkcode, '55', orgid, market)
        else:
            self.init_posi(secuid, custid, custid, stkcode, '1000000', orgid, market)
        # 登录流程
        self.tdx_login(custid)
        # 买卖
        sno = self.tdx_ggtbuysell(stkcode, ordertype, market, price, data["委托数量"], bstype, data["处理方式"])
        assert sno != ''
        # 撤单
        if bstype == '买入撤单' or bstype == '卖出撤单':
            self.tdx_withdraw('集中','')
            status = self.order_withdraw(tdx_case_data)
        # 当日委托
        self.tdx_ggttodayorder()
        # sql -当日委托
        sqldata_entrust = self.get_today_ggtentrust(custid, sno)
        # ui -当日委托
        uidata_entrust = self.read_txt_ggtentrust(sno)
        # 当日委托数据校验
        if status == "已报":
            status = "已受理"
        assert uidata_entrust['委托时间'] == sqldata_entrust['委托时间']
        assert uidata_entrust['委托编号'] == sqldata_entrust['委托编号']
        assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
        assert uidata_entrust['证券名称'] == sqldata_entrust['证券名称']
        assert uidata_entrust['委托价格'] == sqldata_entrust['委托价格']
        assert uidata_entrust['委托数量'] == sqldata_entrust['委托数量']
        assert uidata_entrust['成交数量'] == sqldata_entrust['成交数量']
        assert uidata_entrust['股东代码'] == str(secuid)
        assert uidata_entrust['交易市场'] == str(tdx_case_data["市场"])
        assert uidata_entrust['状态说明'] == status
        # 当日成交
        if status == "已成" or status == "部成":
            self.tdx_ggttodaymatch()
            # sql -当日成交
            sqldata_match = self.get_today_ggtmatch(sno,stkcode,ordertype)
            # ui - 当日成交
            uidata_match = self.read_txt_ggtmatch(sno)
            # 当日成交数据校验
            assert uidata_match['证券代码'] == sqldata_match['证券代码']
            assert uidata_match['证券名称'] == sqldata_match['证券名称']
            assert uidata_match['委托编号'] == sqldata_match['委托编号']
            assert uidata_match['申报合同序号'] == sqldata_match['申报合同序号']
            assert uidata_match['委托价格'] == sqldata_match['委托价格']
            assert uidata_match['委托数量'] == sqldata_match['委托数量']
            assert uidata_match['成交价格'] == sqldata_match['成交价格']
            assert uidata_match['成交数量'] == sqldata_match['成交数量']
            assert uidata_match['成交金额'] == sqldata_match['成交金额']
            assert uidata_match['成交时间'] == sqldata_match['成交时间']
            assert uidata_match['股东代码'] == str(secuid)
            assert uidata_match['交易市场'] == str(tdx_case_data["市场"])
            assert uidata_match['成交编号'] == sqldata_match['成交编号']
        # 我的持仓-港股通和普通成交的按钮位置一致
        self.tdx_allholding('')
        # sql-我的持仓
        sqldata_allholding = self.get_all_holding(custid, stkcode,'0')
        # ui-我的持仓
        uidata_allholding = self.read_txt_allholding(stkcode)
        # 我的持仓数据校验
        assert uidata_allholding['证券代码'] == sqldata_allholding['证券代码']
        assert uidata_allholding['证券名称'] == sqldata_allholding['证券名称']


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v", "tdx_GGTBuySellAllJZ.py"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
