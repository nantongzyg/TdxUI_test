# -*- coding: utf-8 -*-
# @Author : dl
# @Date : 2026/09/15
"""
tdx_FlashBuySellSR.py — 双融闪电下单用例（参数化）
业务类型x交易类型（用例模板-双融闪电下单sheet实际存在的组合）：
    担保品-买入/卖出、融资-买入/卖券还款、融券-卖出/买券还券
委托方式：限价委托 / 盘后定价 / 市价（五档即成剩撤、五档即成转限价、即时成交剩撤、对方最优价格、本方最优价格）
跑法：
    python tdx/rzrq/tdx_FlashBuySellSR.py
    或
    python -m pytest tdx/rzrq/tdx_FlashBuySellSR.py -s
"""
import datetime
import os
import sys

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

import pytest
from decimal import Decimal
from common.read_xlsx import get_case_data_rzrq
from common.logger import logger
from database.rzrq.DB_SRGetPrice import DBSRGetPrice
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
pb = PublicFunc()
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '双融闪电下单'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_rzrq(file_name, file_sheet_name)

# 只跑指定 case_id（置空则跑全部）
RUN_CASE_ID = []
if RUN_CASE_ID:
    case_data = [c for c in case_data if str(c['case_id']) in RUN_CASE_ID]


class TestFlashBuySR(UIFunction, DataPrepare, DBSRGetPrice):

    # (业务类型, 交易类型) -> 确认弹框"操作类别"文案（闪电按业务带前缀）
    FLASH_OP_MAP = {
        ('担保品', '买入'): '闪电买入',
        ('担保品', '卖出'): '闪电卖出',
        ('融资', '买入'): '闪电融资买入',
        ('融券', '卖出'): '闪电融券卖出',
        ('融资', '卖券还款'): '闪电卖券还款',
        ('融券', '买券还券'): '闪电买券还券',
    }

    def _assert_flash_confirm_info(self, confirm_info, caseid, stkcode, ordertype, price, qty, expected_op):
        """交易确认弹框内容断言（对照经典交易assert_confirm_info机制）：
        弹框提取字段与用例数据比对——操作类别/股票代码必须一致；数量/价格/委托方式按字段有无校验"""
        if not confirm_info:
            raise Exception(f"[{caseid}] 交易确认弹框内容未提取到（弹框布局可能与解析规则不符），无法断言")
        errors = []
        # 操作类别（必须一致，如 闪电融资买入/闪电卖券还款）
        actual_op = confirm_info.get('操作类别', '')
        if actual_op != expected_op:
            errors.append(f"操作类别 弹框={actual_op} 用例={expected_op}")
        # 股票代码（必须一致）
        actual_code = confirm_info.get('股票代码', '')
        if actual_code != stkcode:
            errors.append(f"股票代码 弹框={actual_code} 用例={stkcode}")
        # 委托数量（整数比对，弹框已只取数字）
        if '委托数量' in confirm_info:
            try:
                if int(float(confirm_info['委托数量'])) != int(float(str(qty).replace(',', ''))):
                    errors.append(f"委托数量 弹框={confirm_info['委托数量']} 用例={qty}")
            except ValueError:
                errors.append(f"委托数量 弹框={confirm_info['委托数量']} 用例={qty}（非数值）")
        # 委托价格（限价委托才有价格，浮点容差比对）
        if '委托价格' in confirm_info:
            try:
                if abs(float(confirm_info['委托价格']) - float(price)) > 0.0001:
                    errors.append(f"委托价格 弹框={confirm_info['委托价格']} 用例={price}")
            except ValueError:
                errors.append(f"委托价格 弹框={confirm_info['委托价格']} 用例={price}（非数值）")
        # 委托方式（弹框为UI文案，excel值经SR_ORDERTYPE_MAP映射后多选一）
        if '委托方式' in confirm_info:
            ui_names = self.SR_ORDERTYPE_MAP.get(ordertype, [ordertype])
            if confirm_info['委托方式'] not in ui_names and confirm_info['委托方式'] != ordertype:
                errors.append(f"委托方式 弹框={confirm_info['委托方式']} 用例={ordertype}")
        if errors:
            raise Exception(f"[{caseid}] 交易确认弹框断言失败: " + "; ".join(errors))
        logger.info(f"[双融闪电下单] 交易确认弹框断言通过 | case_id={caseid} | {confirm_info}")

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_FlashBuy_SR(self, tdx_case_data):
        """双融闪电下单-参数化用例"""
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_srinit(tdx_case_data)
        caseid = tdx_case_data["case_id"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        busniesstype = data["业务类型"]
        securitytype = data["证券类型"]
        qty = data["委托数量"]

        # 记录用例开始数据
        logger.info(f"[双融闪电下单] 用例开始 | case_id={caseid} | 业务类型={busniesstype} | 交易类型={bstype} | "
                    f"委托方式={ordertype} | 市场={data['市场']} | 品种={data['品种']} | 证券类型={securitytype} | "
                    f"价格={data['价格']} | 委托数量={qty} | 成交策略={data['成交策略']}")

        max_retries = 3
        market = custid = fundid = stkcode = secuid = price = ''
        for attempt in range(1, max_retries + 1):
            resp = self.init_RZRQ(data["市场"], data["成交策略"], data["品种"], busniesstype, securitytype)
            if resp['result'] == 'NG':
                logger.info(f"[双融闪电下单] 初始化NG | case_id={caseid}")
                write_run_results(file_name, file_sheet_name, caseid, '', '', '', '', '', 'NG', '', runtime)
                return

            market = resp['market']
            custid = resp['custid']
            fundid = resp['fundid']
            stkcode = resp['stkcode']
            secuid = resp['secuid']
            # 委托价格
            price = self.get_price_sr(data["价格"], market, stkcode)
            # 价格无效，重新获取账号
            if str(price) in ('0.0', '0', '0.00', ''):
                logger.warning(f"[双融闪电下单] 价格无效(price={price})，重新获取账号 | case_id={caseid} | 第{attempt}次重试")
                continue
            # 初始化账号权限
            self.init_setaccount_sr(custid, secuid, securitytype, securitytype, market)
            # 初始化资金
            self.init_fund_sr('1000000', custid, fundid, '0')
            # 初始化持仓
            self.init_posi_sr(fundid, custid, stkcode, '10000', market)

            try:
                # 登录流程
                self.tdx_login(fundid)
                self._login_userId = fundid
                # 登录成功，跳出重试循环
                break
            except Exception as e:
                error_msg = str(e)
                if '登录失败' in error_msg and attempt < max_retries:
                    logger.warning(f"[双融闪电下单] 登录失败，尝试重新获取账号 | case_id={caseid} | "
                                   f"fundid={fundid} | 第{attempt}次重试 | error={error_msg}")
                    continue
                else:
                    # 最后一次重试也失败，或非登录失败异常，直接抛出
                    raise

        try:
            # 双融闪电下单（委托方式作为入参，由tdx_flashbuysell_sr内部选择报价方式）
            logger.info(f"[双融闪电下单] 开始交易 | case_id={caseid} | fundid={fundid} | stkcode={stkcode} | price={price}")
            if bstype in ('买入', '卖出'):
                # 担保品/融资/融券买卖：直接闪电下单（无前置）
                res_ui = self.tdx_flashbuysell_sr(stkcode, ordertype, market, price, qty, bstype,
                                                  securitytype, busniesstype)
                sno = res_ui[0]
                # 交易确认弹框内容断言
                expected_op = self.FLASH_OP_MAP.get((busniesstype, bstype), bstype)
                self._assert_flash_confirm_info(res_ui[1], caseid, stkcode, ordertype, price, qty, expected_op)
            elif bstype == '卖券还款':
                # 融资卖券还款：前置闪电买入（限价委托）创建融资负债，再闪电卖券还款
                debt = self.tdx_flashbuysell_sr(stkcode, '限价委托', market, price, qty, '买入',
                                                securitytype, busniesstype)
                debt_sno = debt[0]
                assert debt_sno != '', "前置负债单(买入)未下发成功"
                logger.info(f"[双融闪电下单] 前置负债单完成 | case_id={caseid} | 买入 | sno={debt_sno}")
                # 前置单交易确认弹框断言
                self._assert_flash_confirm_info(debt[1], caseid, stkcode, '限价委托', price, qty, '闪电融资买入')
                res_ui = self.tdx_flashbuysell_sr(stkcode, ordertype, market, price, qty, bstype,
                                                  securitytype, busniesstype)
                sno = res_ui[0]
                # 主单交易确认弹框断言
                self._assert_flash_confirm_info(res_ui[1], caseid, stkcode, ordertype, price, qty, '闪电卖券还款')
            elif bstype == '买券还券':
                # 融券买券还券：前置闪电卖出（限价委托）创建融券负债，初始化负债数据，再闪电买券还券
                debt = self.tdx_flashbuysell_sr(stkcode, '限价委托', market, price, qty, '卖出',
                                                securitytype, busniesstype)
                debt_sno = debt[0]
                assert debt_sno != '', "前置负债单(卖出)未下发成功"
                logger.info(f"[双融闪电下单] 前置负债单完成 | case_id={caseid} | 卖出 | sno={debt_sno}")
                # 前置单交易确认弹框断言
                self._assert_flash_confirm_info(debt[1], caseid, stkcode, '限价委托', price, qty, '闪电融券卖出')
                # 初始化融券负债数据（前置单成交后调用，存在时间差）
                self.init_repaysellbond(fundid, debt_sno)
                res_ui = self.tdx_flashbuysell_sr(stkcode, ordertype, market, price, qty, bstype,
                                                  securitytype, busniesstype)
                sno = res_ui[0]
                # 主单交易确认弹框断言
                self._assert_flash_confirm_info(res_ui[1], caseid, stkcode, ordertype, price, qty, '闪电买券还券')
            else:
                raise Exception(f"交易类型 {bstype} 不支持")
            logger.info(f"[双融闪电下单] 下单完成 | sno={sno} | case_id={caseid}")
            assert sno != ''
            # 委托二次弹窗校验
            print(res_ui[2]['qty'], res_ui[2]['stkcode'])
            assert res_ui[2]['qty'] == qty
            assert res_ui[2]['stkcode'] == stkcode
            if ordertype.find('限价委托') > -1:
                assert Decimal(res_ui[2]['price']) == Decimal(price)
            matchsno = ''
            result = 'passed'
            logger.info(f"[双融闪电下单] 用例通过 | case_id={caseid} | sno={sno} | result={result}")
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, fundid, stkcode, price, sno, matchsno,
                              result, '', runtime)
        except Exception as e:
            errorinfo = str(e)
            result = 'failed'
            logger.info(f"[双融闪电下单] 用例失败 | case_id={caseid} | 交易类型={bstype} | errorinfo={errorinfo}")
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, fundid, stkcode, price, '', '',
                              result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v", "-s", __file__])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
