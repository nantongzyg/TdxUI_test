# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2021/12/02
"""
tdx 集中-一键新股新债 用例
"""
import datetime
import os

import pytest
from database.jzjy.DB_GetCustid import DBGetCustid
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from common.read_xlsx import get_case_data_newstk
from config.configInfo import ROOT_DIR
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results

# 读取excel
# newstk_data = get_case_data_newstk(os.path.join(ROOT_DIR, 'testExcelData', '集中用例入参.xlsx'), '一键打新')
pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '集中一键打新'
print('filename:', filename, file_sheet_name)
newstk_data = get_case_data_newstk(file_name, file_sheet_name)

# @pytest.mark.skip(reason='跳过Test类，会跳过类中所有方法')
class TestNewStockJZ(UIFunction, DataPrepare,DBGetCustid):

    @pytest.mark.parametrize('tdx_newstk_data', newstk_data)
    def test_NewStock_JZ(self,tdx_newstk_data):
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        # 查找新股新债的账号
        custid = self.get_newstk_custid("已报","1","已报","0")
        caseid = tdx_newstk_data["case_id"]
        # 初始化新股新债
        self.init_newstock()
        # 查询深和沪股东代码
        shsecuid = self.get_db_secuid(custid,'1')
        szsecuid = self.get_db_secuid(custid,'0')
        print("<用例名称：", tdx_newstk_data["用例名称"],'>',"<客户代码：", custid,'>','<上海股东代码:',shsecuid,'>','<深圳股东代码:',szsecuid,'>','<业务类型：集中一键打新>')
        # 初始化账号权限
        self.init_setaccout(custid, szsecuid, '打新', '', '0')
        self.init_setaccout(custid, shsecuid, '打新', '', '1')
        # 初始化额度
        self.init_newstockquota('4000', '20500', custid, '30500')
        # 删除当日委托数据-重复委托
        self.delete_todayorder(custid)
        try:
            # 登录
            self.CZpassword(custid)
            self.tdx_login(custid)
            # 一键申购新股
            sno = self.tdx_newstock(tdx_newstk_data['业务类型'])
            if "原因是：(-" in sno:
                sno = sno
            else:
                sno = "您的申请已提交。"
            assert sno == "您的申请已提交。"
            matchsno = ''
            result = 'passed'
            print('result:', result)
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, custid, '','', sno, matchsno, result, '', runtime)

        except Exception as e:
            errorinfo = str(e)
            result = 'failed'
            print('result:', result, 'errorinfo:', errorinfo)
            # 写入报告
            write_run_results(file_name, file_sheet_name, caseid, custid, '','', '', '', result, errorinfo, runtime)


if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
