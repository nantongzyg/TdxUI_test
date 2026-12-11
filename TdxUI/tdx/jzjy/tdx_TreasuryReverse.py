# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/12/16
"""
tdx 集中-国债逆回购 用例
上海/深圳
已成/部成/已报
"""
import datetime
import os
import pytest

from common import logger
from common.read_xlsx import get_case_data_reversejz
from database.jzjy.DB_GetCustid import DBGetCustid
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from database.jzjy.DB_GetStkcode import DBGetStkcode
from database.jzjy.DB_GetPrice import DBGetPrice
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# reversejz_data = get_case_data_reversejz(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '国债逆回购')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '国债逆回购'
print('filename:', filename, file_sheet_name)
reversejz_data = get_case_data_reversejz(file_name, file_sheet_name)

class TestReverseJZ(UIFunction,DataPrepare,DBGetCustid,DBGetStkcode,DBGetPrice):

    @pytest.mark.parametrize('tdx_reverse_data', reversejz_data)
    def test_Reverse_JZ(self, tdx_reverse_data):
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        caseid = tdx_reverse_data["case_id"]
        # 初始化查找数据
        if tdx_reverse_data['市场'] == '上海':
           market = '1'
        else:
            market = '0'
        orderstatus = tdx_reverse_data['成交策略']
        ordertype = tdx_reverse_data['委托类型']
        qty = tdx_reverse_data['数量']
        custid = self.get_custid(market,orderstatus)
        secuid = self.get_db_secuid(custid, market)
        try:
            stkcode = self.get_bondstkcode(market, '逆回购债券')
            price = round(self.get_price(tdx_reverse_data["价格"], market, stkcode), 3)
            print('<用例名称：', tdx_reverse_data["用例名称"],'<客户代码:',custid,'><证券代码:',stkcode,'><成交策略:',orderstatus,'><委托类型:',ordertype,'><委托量：',qty,'>','<业务类型：集中国债逆回购>')
            # 初始化账号权限
            self.init_setaccout(custid, secuid, '债券', '', market)
            # 初始化资金
            self.init_fund('1000000', custid, 0)
            try:
                # 登录
                self.CZpassword(custid)
                self.tdx_login(custid)
                # 国债逆回购
                sno = self.tdx_reverse(stkcode,ordertype,market,price,qty)
                assert sno != ''
                # 撤单
                if tdx_reverse_data['业务类型'] == '撤单':
                    self.tdx_withdraw('集中','')
                    if orderstatus== '已报':
                        orderstatus='已撤'
                    elif orderstatus == '部成':
                        orderstatus ='部撤'
                # 当日委托-逆回购
                self.tdx_reverseorder()
                # sql -当日委托
                sqldata_entrust = self.get_today_entrust(custid, sno)
                # ui -当日委托
                uidata_entrust = self.read_txt_entrust_nhg(sno)
                # 当日委托数据校验
                securitytype = self.get_transfertype(tdx_reverse_data["市场"], '债券', 'A股')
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
                assert uidata_entrust['状态说明'] == str(orderstatus)
                matchsno = ''
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode,price, sno, matchsno, result, '', runtime)

            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, price, sno, '', result, errorinfo, runtime)
        except Exception as e:
            logger.info("数据异常：" + str(e))
            result = 'NG'
            write_run_results(file_name, file_sheet_name, caseid, custid, '', '', '', '', result, '', runtime)

if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
