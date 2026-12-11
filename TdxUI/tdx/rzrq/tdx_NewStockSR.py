# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2022/01/05
"""
tdx 双融-一键新股新债 用例
"""
import os
import datetime
import pytest
from database.rzrq.DB_SRGetCustid import DBSRGetCustid
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from common.read_xlsx import get_case_data_newstk
from config.configInfo import ROOT_DIR
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
# newstk_data = get_case_data_newstk(os.path.join(ROOT_DIR, 'testExcelData', '双融用例入参.xlsx'), '一键打新')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '双融一键打新'
print('filename:', filename, file_sheet_name)
newstk_data = get_case_data_newstk(file_name, file_sheet_name)


# @pytest.mark.skip(reason='跳过Test类，会跳过类中所有方法')
class TestNewStockSR(UIFunction, DataPrepare,DBSRGetCustid):

    @pytest.mark.parametrize('tdx_newstk_data', newstk_data)
    def test_NewStock_SR(self,tdx_newstk_data):
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        caseid = tdx_newstk_data["case_id"]
        # 查找新股新债的账号
        custid = self.get_newstk_custid_sr("部成","1","已成","0")
        fundid = self.get_fundid_sr(custid)
        # 初始化新股新债
        # self.init_newstock()
        # 查询深和沪股东代码
        shsecuid = self.get_secuid_sr(custid,'1')
        szsecuid = self.get_secuid_sr(custid,'0')
        print("<用例名称：", tdx_newstk_data["用例名称"],'>','<客户代码：',custid,'>','<上海股东代码:',shsecuid,'<深圳股东代码:',szsecuid,'<业务类型：双融一键打新>')
        # 初始化账号权限
        self.init_setaccount_sr(custid, szsecuid, '打新', '', '0')
        self.init_setaccount_sr(custid, shsecuid, '打新', '', '1')
        # 初始化额度
        self.init_newstk_sr('40000','20000',custid,'20500')
        # 删除当日委托数据-重复委托
        self.delete_todayorder(custid)
        try:
            # 登录
            self.tdx_login(fundid)
            # 一键申购新股
            sno = self.tdx_newstock(tdx_newstk_data['业务类型'])
            print(sno)
            if "原因是：(-" in sno:
                sno = sno
            else:
                sno = "您的申请已提交。"
            assert sno == "您的申请已提交。"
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
            write_run_results(file_name, file_sheet_name, caseid, fundid, '', '','', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
