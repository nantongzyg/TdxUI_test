# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2023/03/30
"""
tdx 检查证券代码是否为NG
"""
import datetime
import os

from common.logger import logger
import pytest
from common.read_xlsx import get_check_stktype
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from report.merge_report import write_run_checkstk_results
from database.jzjy.DB_GetStkcode import DBGetStkcode
from database.rzrq.DB_SRGetStkcode import DBSRGetStkcode


# 读取excel
filename = '证券代码分类.xlsx'
file_name = os.path.join(ROOT_DIR + '/resource/testdata/', filename)
file_sheet_name = 'Sheet1'
print('filename:', filename, file_sheet_name)
case_data = get_check_stktype(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestBuyJZ(DataPrepare,DBGetStkcode,DBSRGetStkcode):

    @pytest.mark.parametrize('tdx_check_data', case_data)
    def test_Buy_JZ(self, tdx_check_data):
        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        caseid = tdx_check_data["case_id"]
        busniesstype = tdx_check_data["业务"]
        market = tdx_check_data["市场"]
        type = tdx_check_data["业务类别"]
        stktype = tdx_check_data["证券类型"]
        securityType = tdx_check_data["品种"]
        if stktype == '科创板':
            securityType = '科创板'
        elif stktype == '创业板':
            securityType = '创业板'
        else:
            securityType = securityType
        markettype = market + '_' + 1653035963
        if market == '上海':
            market ='1'
        elif market == '京':
            market = 'B'
        else:
            market = '0'
        try:
            if busniesstype == '集中':
                if stktype == '申购':
                    stkcode = self.get_etf_code(market, markettype)[0]
                elif stktype == "赎回":
                    ret = self.get_etf_code(market, markettype)
                    stkcode = ret[0]
                    etfcode = ret[1]
                elif stktype in ('认购'):
                    stkcodelist = self.get_wxstkcode(market, stktype)
                    print(stkcodelist)
                    stkcode = stkcodelist[0]
                    stkname = stkcodelist[1]
                    etfcode = stkcodelist[2]
                elif market in ('股转'):
                    if securityType == 'A股' or securityType == 'B股':
                        stkfc = '0'
                    # elif securityType == '京A' or stkfc == '基础层' or stkfc == '' or stkfc == '创新层':
                    #     stkfc = '2'
                    else:
                        stkfc = '1'
                    stkcode = self.get_gzstkcode(market, stkfc)
                    # 非股转市场
                else:
                    if securityType == '黄金ETF' or securityType == '单市场股票ETF' or securityType == '债券ETF' or securityType == '货币ETF' or securityType == '财务分级LOF母基金' or securityType == 'LOF' or securityType == '基础设施基金':
                        stkcode = self.get_fundstkcode('', market, securityType)
                    elif securityType == '国债' or securityType == '可交换债' or securityType == '可转换债' or securityType == '企业债' or securityType == '公司债':
                        stkcode = self.get_bondstkcode(market, securityType)
                    else:
                        stkcode = self.get_stkcode('', market, securityType)
                        # print(stkcode)
            else:
                # 双融
                stkcode = self.get_stkcode_sr(type, market, securityType)
            result = 'passed'
            write_run_checkstk_results(file_name, file_sheet_name, caseid,stkcode, result, '',runtime)
        except Exception as e:
            logger.info("数据异常：" + str(e))
            result = 'NG'
            write_run_checkstk_results(file_name, file_sheet_name, caseid, '', result, '', runtime)

if __name__ == '__main__':
    TestBuyJZ().test_Buy_JZ()
