# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2022/01/04
"""
tdx 双融-银证转账 用例
账号：有人民币/港币/美元
业务类型：银行转证券/证券转银行
"""
import datetime
import os
import pytest
from common.read_xlsx import get_case_data_transfersr
from database.jzjy.DB_GetCustid import DBGetCustid
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from config.configInfo import ROOT_DIR
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# transferjsr_data = get_case_data_transfersr(os.path.join(ROOT_DIR, 'testExcelData', '双融用例入参.xlsx'), '银证转账')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '双融银证转账'
print('filename:', filename, file_sheet_name)
transferjsr_data = get_case_data_transfersr(file_name, file_sheet_name)


class TestBankTransSR( DataPrepare,DBGetCustid,UIFunction):

    @pytest.mark.parametrize('tdx_transfer_data', transferjsr_data)
    def test_BankTrans_SR(self, tdx_transfer_data):
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        caseid = tdx_transfer_data["case_id"]
        # 查找账号
        custid = '1647040284'
        fundid = self.get_fundid_sr(custid)
        try:
            # 登录
            self.tdx_login(fundid)
            # 银证转账
            sno = self.tdx_banktrsec(tdx_transfer_data['业务类型'],tdx_transfer_data['币种'],tdx_transfer_data['转账金额'],tdx_transfer_data['系统'])
            assert sno != ''
            print("<用例名称：", tdx_transfer_data["用例名称"],'><客户代码： ', custid, '><品种：', tdx_transfer_data['业务类型'], '><委托数量：', tdx_transfer_data['转账金额'], '>','><委托编号: ', sno , '>''<业务类型：双融银证转账>')
            # 当日转账
            self.tdx_trorder()
            # UI当日转账查询信息
            uidata_transfer = self.read_txt_todaytrans(sno)
            # SQL当日转账信息
            sqldata_transfer = self.get_banktransfer_sr(custid,sno)
            # 当日转账校验
            assert uidata_transfer['转帐日期'] == str(sqldata_transfer['转帐日期'])
            assert uidata_transfer['转帐时间'] == str(sqldata_transfer['转帐时间'])
            assert uidata_transfer['流水号'] == str(sqldata_transfer['流水号'])
            assert uidata_transfer['转帐金额'] == str(sqldata_transfer['转帐金额'])
            assert uidata_transfer['资金帐号'] == str(fundid)
            assert uidata_transfer['币种'] == str(tdx_transfer_data['币种'])
            assert uidata_transfer['业务名称'] == str(tdx_transfer_data['业务类型'])
            matchsno = ''
            result = 'passed'
            print('result:', result)
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, fundid, '','', sno, matchsno, result, '', runtime)
        except Exception as e:
            errorinfo = str(e)
            result = 'failed'
            print('result:', result, 'errorinfo:', errorinfo)
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, fundid, '','', '', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
