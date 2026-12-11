# -*- coding: utf-8 -*-
# @Author : dl
# @Date :2024/1/15
"""
tdx 港股通投票和公司行为申报测试
** 市场:沪港通\深港通
** 品种: 股票
"""

import time
import datetime
import os
import sys

import pytest
from common.read_xlsx import get_case_data_ggtvotejz
from database.jzjy.DB_GetPrice import DBGetPrice
from database.jzjy.DB_GetQty import DBGetQty
from business.fun_UI_Public import UIFunction
from database.DataPrepare import DataPrepare
from database.jzjy.DB_GetStkcode import DBGetStkcode
from config.configInfo import ROOT_DIR
from business.service import KCXPService
from common.public_funciton import PublicFunc
from business.merge_report import write_run_results




pb = PublicFunc()
# 读取excel
filename = pb.json_load()
file_name = os.path.join(ROOT_DIR + '/report/', filename)
file_sheet_name = '港股通投票'
print('filename:', filename, file_sheet_name)
case_data = get_case_data_ggtvotejz(file_name, file_sheet_name)
# print('CASE:',case_data)

class TestGGTVoteJZ(DataPrepare, DBGetQty,UIFunction, KCXPService, DBGetStkcode):

    @pytest.mark.parametrize('tdx_case_data', case_data)
    def test_GGTVote_JZ(self, tdx_case_data):
        # 初始化投票和公司行为通知信息  集中交易节点5每天都会执行对应的定时任务
        # self.init_ggtvote()

        # excel数据解析-业务<集中买卖>
        runtime = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        data = self.read_excel_ggtvoteinit(tdx_case_data)
        resp = self.init_GGTVOTEJZJY(data["市场"],"已报", data["业务类型"], data["交易类型"], data["委托方式"])
        caseid = data["case_id"]
        trtype = data["业务类型"]
        bstype = data["交易类型"]
        ordertype = data["委托方式"]

        if resp['result'] == 'NG':
            write_run_results(file_name, file_sheet_name, caseid, '','', '', '', '', 'NG', '', runtime)
        else:
            market = resp['market']
            custid = resp['custid']
            stkcode = resp['stkcode']
            orgid = resp['orgid']
            secuid = resp['secuid']
            if trtype == '投票申报':
                noticeno = resp['noticeno']
                vid = resp['vid']
            else:
                gsxwcode = resp['gsxwcode']

            # 初始化账号权限
            self.init_setaccout(custid, secuid,'', '', market)
            # 初始化资金
            # self.init_fund('99000000', self.get_fundid(custid), 0)
            # 初始化持仓
            self.init_posi(secuid, custid, custid, stkcode, '1000000', orgid, market)
            try:
                # 登录流程
                self.tdx_login(custid)
                # 港股通投票和公司行为申报
                if trtype == '投票申报':
                    res_ui = self.tdx_ggtvote(market,stkcode, trtype, bstype, ordertype, data["委托数量"],noticeno,vid,'')
                    sno = res_ui[0].replace(' ', '').replace('是: ', '')
                elif trtype == '公司行为申报' and ordertype != '查询':
                    res_ui = self.tdx_ggtvote(market, stkcode, trtype, bstype, ordertype, data["委托数量"], '', '',
                                              gsxwcode)
                    sno = res_ui[0].replace(' ', '').replace('是: ', '')
                else:
                    res_ui = self.tdx_ggtvote(market, stkcode, trtype, bstype, ordertype, data["委托数量"], '', '',
                                              gsxwcode)


                if trtype == '公司行为申报' and ordertype == '查询':
                    print("公司行为申报查询没有当日委托，不需要做当日委托校验")
                    sno = ''
                else:
                    # maxqtyui = res_ui[1]
                    assert sno != ''
                    # # 当日委托
                    # self.tdx_ggtvoteorder(trtype)
                    # # sql -当日委托
                    # sqldata_entrust = self.get_today_ggtvoteentrust(custid, sno, trtype)
                    # print('sql当日委托:',sqldata_entrust)
                    # # ui -当日委托
                    # uidata_entrust = self.read_txt_ggtvoteentrustnew(sno,'',trtype)
                    # print('ui当日委托:', uidata_entrust)
                    # if trtype == '投票申报':
                    #     # 投票当日委托数据校验
                    #     assert uidata_entrust['申报日期'] == sqldata_entrust['委托日期']
                    #     assert uidata_entrust['委托编号'] == sqldata_entrust['委托编号']
                    #     assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
                    #     assert uidata_entrust['赞成票数'] == sqldata_entrust['赞成票数']
                    #     assert uidata_entrust['反对票数'] == sqldata_entrust['反对票数']
                    #     assert uidata_entrust['弃权票数'] == sqldata_entrust['弃权票数']
                    #     assert uidata_entrust['议案编号'] == sqldata_entrust['议案编号']
                    # else:
                    #     # 公司行为申报当日委托数据校验
                    #     assert uidata_entrust['申报日期'] == sqldata_entrust['委托日期']
                    #     assert uidata_entrust['申报序号'] == sqldata_entrust['委托编号']
                    #     assert uidata_entrust['证券代码'] == sqldata_entrust['证券代码']
                    #     assert uidata_entrust['申报数量'] == sqldata_entrust['申报数量']
                    #     assert uidata_entrust['公司行为代码'] == sqldata_entrust['公司行为代码']
                    #     assert uidata_entrust['委托编号'] == sqldata_entrust['申报序号']

                matchsno = ''
                result = 'passed'
                print('result:', result)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, "", sno, matchsno, result,
                                  '', runtime)
            except Exception as e:
                errorinfo = str(e)
                result = 'failed'
                print('result:', result, 'errorinfo:', errorinfo)
                # 写入报告
                write_run_results(file_name, file_sheet_name, caseid, custid, stkcode, "",'', '', result, errorinfo, runtime)

if __name__ == '__main__':
    starttime = datetime.datetime.now()
    pytest.main(["-v"])
    endtime = datetime.datetime.now()
    print("运行时间：" + str((endtime - starttime).seconds) + " 秒")
