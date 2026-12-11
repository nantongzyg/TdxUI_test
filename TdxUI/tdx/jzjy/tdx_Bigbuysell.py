# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2023/10/10
"""
tdx 大宗交易买卖测试
** 市场:沪深
** 成交策略:已报\已成\部成

"""

import time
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
file_sheet_name = '大宗交易'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestBuyJZ(DataPrepare, DBGetPrice, DBGetQty,UIFunction, KCXPService, DBGetStkcode):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_Buy_JZ(self, tdx_case_data):
        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_init(tdx_case_data)
        caseid = data["case_id"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        status = data["成交策略"]
        qty = data["委托数量"]
        moneytype = data["币种"]
        xstype = data["股转层级"]
        market = data["市场"]
        if bstype == '大宗卖出' and xstype.find('非受限') == -1:
            resp = self.init_JZJYDZlimit(data["市场"], data["成交策略"], data["品种"], data["证券类型"], data["股转层级"])
        else:
            resp = self.init_JZJYDZ(data["市场"], data["成交策略"], data["品种"], data["证券类型"], data["股转层级"])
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
            #重置B环境密码135246，保持一致
            self.XGpasswordB(custid)
            #修改密码为135246，否则大宗报错
            self.XGpassword(custid)
            # 初始化账号权限
            self.init_setaccout(custid, secuid, data["证券类型"], '', market)
            # 初始化资金
            if moneytype == '美元':
                self.init_fund('200000000', self.get_fundid(custid), 2)
            else:
                if float(price) > 300:
                    self.init_fund('200000000', self.get_fundid(custid), 0)
                else:
                    self.init_fund('99000000', self.get_fundid(custid), 0)
                if float(price) == 0:
                    price = 100
                if float(price) < 6:
                    qty = '2000000'

            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '2000000', orgid, market)


            try:
                # 登录流程

                self.tdx_loginB(custid)
                # 买卖
                res_ui = self.tdx_Classicbigbuysell(stkcode, ordertype, price, qty, bstype, market,xstype)
                sno = res_ui[0].replace(' ','').replace('是: ','')

                assert sno != '', res_ui[3]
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

                assert res_ui[2]['stkcode'] == stkcode
                assert Decimal(res_ui[2]['price']) == Decimal(price)
                assert res_ui[2]['qty'] == qty
                assert res_ui[2]['secuid'] == secuid

                #和柜台校验部分后期再做
                #重置回密码
                self.CZpassword(custid)
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                # 重置回密码
                self.CZpassword(custid)
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
