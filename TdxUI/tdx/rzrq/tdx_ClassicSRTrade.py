# -*- coding: utf-8 -*-
"""
tdx_ClassicSRTrade.py — 经典交易-双融买卖用例（参数化）
跑法：
    python tdx/rzrq/tdx_ClassicSRTrade.py
    或
    python -m pytest tdx/rzrq/tdx_ClassicSRTrade.py -s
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
file_sheet_name = '经典双融买卖'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_rzrq(file_name, file_sheet_name)

# 只跑指定 case_id（置空则跑全部）
RUN_CASE_ID = []
if RUN_CASE_ID:
    case_data = [c for c in case_data if str(c['case_id']) in RUN_CASE_ID]

class TestClassicSRTrade(DataPrepare, DBSRGetPrice, UIFunction):

    # 比较方式：str 精确比 / float 容差比 / int 数值比 / ordertype 按 SR_ORDERTYPE_MAP 映射列表比对
    EQ_STR, EQ_FLOAT, EQ_INT, EQ_ORDERTYPE = 'str', 'float', 'int', 'ordertype'

    _STD_CONFIRM = [
        ('操作类别', 'op', EQ_STR),
        ('股票代码', 'stkcode', EQ_STR),
        ('委托方式', 'ordertype', EQ_ORDERTYPE),
        ('委托价格', 'price', EQ_FLOAT),
        ('委托数量', 'qty', EQ_INT),
    ]

    # 操作类别弹框文案 = SR_MENU_MAP[(业务类型, 交易类型)]（如担保品买入/现金还款/现券还券）
    CONFIRM_FIELD_SPECS = {
        **dict.fromkeys(('买入', '卖出', '卖券还款', '买券还券'), _STD_CONFIRM),
        '直接还款': [('操作类别', 'op', EQ_STR), ('还款金额', 'qty', EQ_FLOAT)],
        '直接还券': [('操作类别', 'op', EQ_STR), ('股票代码', 'stkcode', EQ_STR),
                     ('委托数量', 'qty', EQ_INT)],
    }

    # 确认弹框有委托价格字段的委托方式（显式声明；其余市价类弹框无价格，跳过价格比对）
    _PRICE_ORDERTYPES = {'限价委托', '盘后定价'}

    @staticmethod
    def _num(s):
        """弹框金额/价格可能带千分位逗号，清洗为 float"""
        return float(str(s).replace(',', ''))

    def assert_confirm_info(self, caseid, confirm_info, bstype, busniesstype, stkcode='', ordertype='', price='', qty=''):
        """交易确认弹框内容与用例数据比对（下单成功前二次确认）"""
        spec = self.CONFIRM_FIELD_SPECS.get(bstype)
        assert spec, f"[{caseid}] 未定义交易类型[{bstype}]的确认弹框字段清单"
        assert confirm_info, f"[{caseid}] 未提取到交易确认弹框内容"
        # 市价类委托（非限价/盘后定价）的确认弹框没有委托价格字段，跳过该项比对
        if ordertype not in self._PRICE_ORDERTYPES:
            spec = [(f, k, m) for f, k, m in spec if k != 'price']
        # 操作类别弹框文案 = 左侧菜单名（担保品买入/融资买入/卖券还款/现金还款等）
        params = {'op': self.SR_MENU_MAP.get((busniesstype, bstype), bstype), 'stkcode': str(stkcode),
                  'ordertype': str(ordertype), 'price': str(price), 'qty': str(qty)}
        passed = []
        for field, key, mode in spec:
            # spec声明的字段必须提取到，缺了说明提取规则有问题，明确报错而不是跳过
            assert field in confirm_info, \
                f"[{caseid}] 确认弹框缺少字段[{field}] | 实际提取到={confirm_info}"
            actual, expected = confirm_info[field], params[key]
            if mode == self.EQ_FLOAT:
                assert abs(self._num(actual) - self._num(expected)) < 0.0001, \
                    f"[{caseid}] 确认弹框[{field}]不一致 | 用例={expected} | 弹框={actual}"
            elif mode == self.EQ_INT:
                assert int(self._num(actual)) == int(self._num(expected)), \
                    f"[{caseid}] 确认弹框[{field}]不一致 | 用例={expected} | 弹框={actual}"
            elif mode == self.EQ_ORDERTYPE:
                # 弹框显示下拉框选中的UI文案，excel值经SR_ORDERTYPE_MAP映射后存在多个等价写法
                ui_names = self.SR_ORDERTYPE_MAP.get(expected, [expected])
                assert actual in ui_names, \
                    f"[{caseid}] 确认弹框[{field}]不一致 | 用例={expected}(可选文案={ui_names}) | 弹框={actual}"
            else:
                assert actual == expected, \
                    f"[{caseid}] 确认弹框[{field}]不一致 | 用例={expected} | 弹框={actual}"
            passed.append(f"{field}={actual}")
        logger.info(f"[经典双融买卖] 交易确认弹框断言通过 | case_id={caseid} | {', '.join(passed)}")

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_classic_sr_trade(self, tdx_case_data):
        """经典交易-双融买卖-参数化用例"""
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_srinit(tdx_case_data)
        caseid = tdx_case_data['case_id']
        bstype = data["交易类型"]
        ordertype = data["委托方式"]
        busniesstype = data["业务类型"]
        securitytype = data["证券类型"]

        # 记录用例开始数据
        logger.info(f"[经典双融买卖] 用例开始 | case_id={caseid} | 业务类型={busniesstype} | 交易类型={bstype} | 委托方式={ordertype} | "
                     f"市场={data['市场']} | 品种={data['品种']} | 证券类型={data['证券类型']} | "
                     f"价格={data['价格']} | 委托数量={data['委托数量']} | 成交策略={data['成交策略']}")

        max_retries = 3
        market = custid = fundid = stkcode = secuid = price = ''
        for attempt in range(1, max_retries + 1):
            resp = self.init_RZRQ(data["市场"], data["成交策略"], data["品种"], data["业务类型"], data["证券类型"])
            if resp['result'] == 'NG':
                logger.info(f"[经典双融买卖] 初始化NG | case_id={caseid}")
                write_run_results(file_name, file_sheet_name, caseid, '', '', '', '', '', 'NG', '', runtime)
                return

            market = resp['market']
            custid = resp['custid']
            fundid = resp['fundid']
            stkcode = resp['stkcode']
            secuid = resp['secuid']
            # 买入价格
            price = self.get_price_sr(data["价格"], market, stkcode)
            # 价格无效，重新获取账号
            if str(price) in ('0.0', '0', '0.00', ''):
                logger.warning(f"[经典双融买卖] 价格无效(price={price})，重新获取账号 | case_id={caseid} | 第{attempt}次重试")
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
                    logger.warning(f"[经典双融买卖] 登录失败，尝试重新获取账号 | case_id={caseid} | "
                                   f"fundid={fundid} | 第{attempt}次重试 | error={error_msg}")
                    continue
                else:
                    # 最后一次重试也失败，或非登录失败异常，直接抛出
                    raise

        cur_page = ''
        try:
            # 经典双融下单/撤单（按交易类型分发）
            logger.info(f"[经典双融买卖] 开始交易 | case_id={caseid} | fundid={fundid} | stkcode={stkcode} | price={price}")
            qty = data["委托数量"]
            status = data["成交策略"]
            # 撤单用例去掉"撤单"后缀，先按基础交易类型下单，再单独走撤单方法
            base_bstype = bstype.replace('撤单', '')
            is_cancel = bstype.endswith('撤单')

            if base_bstype in ('买入', '卖出'):
                # 普通买入/卖出
                cur_page = self.SR_MENU_MAP.get((busniesstype, base_bstype), base_bstype)
                order = self.click_classic_sr_buysell(stkcode, ordertype, market, price, qty, base_bstype, securitytype, busniesstype)
                sno = order['sno']
                res_ui = order['resui']
                print(res_ui)
                logger.info(f"[经典双融买卖] 下单完成 | 页面：{cur_page} | sno={sno} | case_id={caseid}")
                self.assert_confirm_info(caseid, order['confirm_info'], base_bstype, busniesstype,
                                         stkcode, ordertype, price, qty)
            elif base_bstype in ('卖券还款', '买券还券', '直接还款', '直接还券'):
                # 还款/还券：需要先下一笔单创建负债
                # 融资/担保品通过买入创建负债，融券通过卖出创建负债
                debt_bstype = '卖出' if busniesstype == '融券' else '买入'
                cur_page = self.SR_MENU_MAP.get((busniesstype, debt_bstype), debt_bstype)
                order = self.click_classic_sr_buysell(stkcode, '限价委托', market, price, qty, debt_bstype, securitytype, busniesstype)
                sno = order['sno']
                res_ui = order['resui']
                logger.info(f"[经典双融买卖] 前置负债单下单完成 | 页面：{cur_page} | 前置单sno={sno} | case_id={caseid}")
                self.assert_confirm_info(caseid, order['confirm_info'], debt_bstype, busniesstype,
                                         stkcode, '限价委托', price, qty)
                # 融券业务需要初始化负债数据
                if busniesstype == '融券':
                    try:
                        self.init_repaysellbond(fundid, sno)
                    except IndexError:
                        logger.warning(f"[经典双融买卖] init_repaysellbond creditdebts无数据，跳过 | fundid={fundid} sno={sno}")
                # 根据成交策略调整数量
                if status == '部成':
                    qty = '200'
                if is_cancel and status == '已成':
                    qty = '200'
                # 执行还款/还券操作
                cur_page = self.SR_MENU_MAP.get((busniesstype, base_bstype), base_bstype)
                if base_bstype in ('卖券还款', '买券还券'):
                    order = self.click_classic_sr_buysell(stkcode, ordertype, market, price, qty, base_bstype, securitytype, busniesstype)
                else:
                    order = self.click_classic_sr_repay(stkcode, ordertype, market, price, qty, base_bstype, securitytype, busniesstype)
                sno = order['sno']
                res_ui = order['resui']
                logger.info(f"[经典双融买卖] 下单完成 | 页面：{cur_page} | sno={sno} | case_id={caseid}")
                self.assert_confirm_info(caseid, order['confirm_info'], base_bstype, busniesstype,
                                         stkcode, ordertype, price, qty)
            else:
                raise Exception(f"交易类型 {bstype} 不支持")

            if is_cancel:
                cur_page = '撤单'
                self.click_classic_sr_withdraw()
                logger.info(f"[经典双融买卖] 撤单成功 | case_id={caseid}")
            assert sno != ''
            # 委托二次弹窗校验
            print(res_ui['qty'], res_ui['stkcode'])
            assert res_ui['qty'] == qty
            assert res_ui['stkcode'] == stkcode
            if ordertype.find('限价委托') > -1:
                assert Decimal(res_ui['price']) == Decimal(price)
            matchsno = ''
            result = 'passed'
            logger.info(f"[经典双融买卖] 用例通过 | case_id={caseid} | sno={sno} | result={result}")
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, fundid, stkcode, price, sno, matchsno, result, '', runtime)
        except Exception as e:
            errorinfo = str(e)
            result = 'failed'
            logger.info(f"[经典双融买卖] 用例失败 | case_id={caseid} | 交易页面：{cur_page or '未进入交易页面'} | errorinfo={errorinfo}")
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, fundid, stkcode, price, '', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v", "-s", __file__])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
