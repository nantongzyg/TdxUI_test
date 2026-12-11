# -*- coding: utf-8 -*-
"""
tdx_ClassicTrade.py — 经典交易用例（参数化）
跑法：
    python tdx/jzjy/tdx_ClassicTrade.py
    或
    python -m pytest tdx/jzjy/tdx_ClassicTrade.py -s
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))
from decimal import Decimal
import pytest
from common.read_xlsx import get_case_data_jzjy
from common.logger import logger
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from business.service import KCXPService
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
pb = PublicFunc()
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '经典普通买卖'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_jzjy(file_name, file_sheet_name)

class TestClassicTrade(DataPrepare, DBGetPrice, DBGetQty, UIFunction, KCXPService):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_classic_trade(self, tdx_case_data):
        """经典交易-参数化用例"""
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_init(tdx_case_data)
        caseid = data["case_id"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]

        # 记录用例开始数据
        logger.info(f"[经典普通买卖] 用例开始 | case_id={caseid} | 交易类型={bstype} | 委托方式={ordertype} | "
                     f"市场={data['市场']} | 品种={data['品种']} | 证券类型={data['证券类型']} | "
                     f"价格={data['价格']} | 委托数量={data['委托数量']} | 成交策略={data['成交策略']}")

        max_retries = 3
        market = custid = stkcode = orgid = secuid = price = ''
        for attempt in range(1, max_retries + 1):
            resp = self.init_JZJY(data["市场"], data["成交策略"], data["品种"], data["证券类型"], data["股转层级"])
            if resp['result'] == 'NG':
                logger.info(f"[经典普通买卖] 初始化NG | case_id={caseid}")
                write_run_results(file_name, file_sheet_name, caseid, '', '', '', '', '', 'NG', '', runtime)
                return

            market = resp['market']
            custid = resp['custid']
            stkcode = resp['stkcode']
            orgid = resp['orgid']
            secuid = resp['secuid']
            # 买入价格
            price = self.get_price(data["价格"], market, stkcode)
            # 价格无效，重新获取账号
            if str(price) in ('0.0', '0', '0.00', ''):
                logger.warning(f"[经典普通买卖] 价格无效(price={price})，重新获取账号 | case_id={caseid} | 第{attempt}次重试")
                continue
            # 初始化账号权限
            self.init_setaccout(custid, secuid, data["证券类型"], '', market)
            # 初始化资金
            self.init_fund('99000000', self.get_fundid(custid), 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '1000000', orgid, market)

            try:
                # 登录流程
                self.CZpassword(custid)
                self.tdx_login(custid)
                self._login_userId = custid
                # 登录成功，跳出重试循环
                break
            except Exception as e:
                error_msg = str(e)
                if '登录失败' in error_msg and attempt < max_retries:
                    logger.warning(f"[经典普通买卖] 登录失败，尝试重新获取账号 | case_id={caseid} | "
                                   f"custid={custid} | 第{attempt}次重试 | error={error_msg}")
                    continue
                else:
                    # 最后一次重试也失败，或非登录失败异常，直接抛出
                    raise

        try:
            # 经典交易下单/撤单
            logger.info(f"[经典普通买卖] 开始交易 | case_id={caseid} | custid={custid} | stkcode={stkcode} | price={price}")
            if bstype == '买入':
                if ordertype == '限价委托':
                    res_ui = self.click_classic_buysell(stkcode, price, data["委托数量"], '买入',market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                elif ordertype == '盘后定价':
                    res_ui = self.click_after_hours(stkcode, price, data["委托数量"], '买入', market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                else:
                    res_ui = self.click_market_buysell(stkcode, price, data["委托数量"], '买入', ordertype, market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
            elif bstype == '卖出':
                if ordertype == '限价委托':
                    res_ui = self.click_classic_buysell(stkcode, price, data["委托数量"], '卖出',market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                elif ordertype == '盘后定价':
                    res_ui = self.click_after_hours(stkcode, price, data["委托数量"], '卖出', market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                else:
                    res_ui = self.click_market_buysell(stkcode, price, data["委托数量"], '卖出', ordertype, market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
            elif bstype == '买入撤单':
                if ordertype == '限价委托':
                    res_ui = self.click_classic_buysell(stkcode, price, data["委托数量"], '买入',market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                    self.click_classic_cancel()
                elif ordertype == '盘后定价':
                    res_ui = self.click_after_hours(stkcode, price, data["委托数量"], '买入', market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                    self.tdx_aftmktentrustcancel(stkcode, bstype, market)
                else:
                    res_ui = self.click_market_buysell(stkcode, price, data["委托数量"], '买入', ordertype, market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                    self.click_classic_cancel()
            elif bstype == '卖出撤单':
                if ordertype == '限价委托':
                    res_ui = self.click_classic_buysell(stkcode, price, data["委托数量"], '卖出',market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                    self.click_classic_cancel()
                elif ordertype == '盘后定价':
                    res_ui = self.click_after_hours(stkcode, price, data["委托数量"], '卖出', market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                    self.tdx_aftmktentrustcancel(stkcode, bstype, market)
                else:
                    res_ui = self.click_market_buysell(stkcode, price, data["委托数量"], '卖出', ordertype, market)
                    sno = res_ui[0]
                    res_window = res_ui[1]
                    self.click_classic_cancel()
            else:
                raise Exception(f"交易类型 {bstype} 不支持")
            assert sno != ''
            assert res_window['qty'] == data["委托数量"]
            assert res_window['stkcode'] == stkcode
            if ordertype.find('限价委托') > -1:
                assert Decimal(res_window['price']) == Decimal(str(price))
            assert res_window['secuid'] == resp['secuid']
            matchsno = ''
            result = 'passed'
            logger.info(f"[经典普通买卖] 用例通过 | case_id={caseid} | sno={sno} | result={result}")
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, matchsno, result, '', runtime)
        except Exception as e:
            errorinfo = str(e)
            result = 'failed'
            logger.info(f"[经典普通买卖] 用例失败 | case_id={caseid} | result={result} | errorinfo={errorinfo}")
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v", "-s", __file__])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
