#!/usr/bin/env python
# -*- coding: UTF-8 -*-
'''
@Project ：生成excel测试报告
'''

import os
import subprocess
import re
import datetime
import time
import openpyxl
from lxml import etree
from openpyxl.styles import Font
from config.configInfo import ROOT_DIR, TEST_CASE_PATH

from config.configInfo import XLSX_PATH
from database.DataPrepare import DataPrepare

DB = DataPrepare()
class Case:
    """
    初始化数据
    """
    name = ''
    result = ''
    fund_acc = ''
    duration = ''
    link = ''
    market = ''
    stktype = ''
    orderstatus = ''
    stkcode = ''
    secuid = ''
    price = ''
    qty = ''
    ordertype = ''
    sno = ''
    errorinfo = ''
    businessname = ''
    matchsno= ''


    def __init__(self, name, result, fund_acc, duration, market,stktype, orderstatus,stkcode,secuid,price,qty,ordertype,sno,errorinfo,businessname,matchsno,link=''):
        self.name = name
        self.result = result
        self.fund_acc = fund_acc
        self.duration = duration
        self.link = link
        self.market = market
        self.stktype = stktype
        self.orderstatus = orderstatus
        self.stkcode = stkcode
        self.secuid = secuid
        self.price = price
        self.qty = qty
        self.ordertype = ordertype
        self.sno = sno
        self.errorinfo = errorinfo
        self.businessname = businessname
        self.matchsno = matchsno

def convert(n):
    # return str(datetime.timedelta(seconds = n))
    return time.strftime("%H:%M:%S", time.gmtime(n))
def search_case_resut(case_list, result, tree, start_str):
    for item in tree.xpath("//*[@class='{} results-table-row']".format(result)):
        resultnew = result
        # print('原result---:', resultnew)
        errorinfo = ''
        for log in item.xpath(".//*[@class='log']/text()"):
            name_list = re.findall(r"用例名称：(.+?)>", log)
            # 数据未找到，NG
            # print("result:",name_list,result)
            if len(re.findall("数据异常：list index out of range", log)) > 0:
                if log.find("委托失败提示信息：") > 0:
                    errorinfo = "failed"
                    sno_list = re.findall(r"<委托失败提示信息： (.+?)>", log)
                else:
                    resultnew = "NG"
            else:
                resultnew = result
            # log以行循环txt值，判断是否有name，没有跳过
            if len(name_list) > 0:
                name = name_list[0].replace(' ', '')
                businessname_list = re.findall(r"业务类型：(.+?)>", log)
                fund_acc_list = re.findall(r"客户代码： (.+?)>", log)
                market_list = re.findall(r"市场：(.+?)>", log)
                stkcode_list = re.findall(r"证券代码：(.+?)>", log)
                stktype_list = re.findall(r"品种：(.+?)>", log)
                qty_list = re.findall(r"委托数量：(.+?)>", log)
                ordertype_list = re.findall(r"委托方式： (.+?)>", log)
                sno_list = re.findall(r"委托编号: (.+?)>", log)
                matchsno_list = re.findall(r"成交编号: (.+?)>", log)
                secuid_list = re.findall(r"股东代码：(.+?)>", log)
                orderstatus_list = re.findall(r"成交策略： (.+?)>", log)
                price_list = re.findall(r"价格：(.+?)>", log)
                # 判断是否有值
                if len(businessname_list) > 0:
                    businessname = businessname_list[0]
                else:
                    businessname = ''
                if len(fund_acc_list) > 0:
                    fund_acc = fund_acc_list[0]
                else:
                    fund_acc = ''
                if len(market_list) > 0:
                    market = market_list[0]
                else:
                    market = ''
                if len(stkcode_list) > 0:
                    stkcode = stkcode_list[0]
                else:
                    stkcode = ''
                if len(stktype_list) > 0:
                    stktype = stktype_list[0]
                else:
                    stktype = ''
                if len(qty_list) > 0:
                    qty = qty_list[0]
                else:
                    qty = ''
                if len(ordertype_list) > 0:
                    ordertype = ordertype_list[0]
                else:
                    ordertype = ''
                if len(sno_list) > 0:
                    sno = sno_list[0]
                else:
                    sno = ''
                if len(matchsno_list) > 0:
                    matchsno = matchsno_list[0]
                else:
                    matchsno = ''
                if len(secuid_list) > 0:
                    secuid = secuid_list[0]
                else:
                    secuid = ''
                if len(orderstatus_list) > 0:
                    orderstatus = orderstatus_list[0]
                else:
                    orderstatus = ''
                if len(price_list) > 0:
                    price = price_list[0]
                else:
                    price = ''
            #判断错误信息
            if result == 'failed' or result == 'Failed':
                if errorinfo == '':
                    if log.find("pywinauto.findwindows.ElementNotFoundError") > 0:
                        errorinfo = "ElementNotFoundError"
                        sno = ''
                    elif log.find("AssertionError: assert '' != ''") > 0:
                        errorinfo = "委托失败，未找到委托号"
                        sno = ''
                    elif len(re.findall(r"委托失败提示信息：(.+?)>", log)) > 0:
                        errorinfo = re.findall(r"委托失败提示信息：(.+?)>", log)[0]
                    elif len(re.findall(r"Find Control Timeout:(.+?)", log)) > 0:
                        errorinfo = "Find Control Timeout: 未找到控件"
                    elif len(re.findall(r"新股新债信息：(.+?)>", log)) > 0:
                        errorinfo_list = re.findall(r"新股新债信息：(.+?)>", log)
                        errorinfo = errorinfo_list[0]
                    # elif len(re.findall("UnboundLocalError", log)) > 0:
                    #      result = "NG"
                    # if len(re.findall("IndexError", log)) > 0:
                    #     result = "failed"
                    # elif log.find("UnboundLocalError: local variable 'custid' referenced before assignment") > 0:
                    #     errorinfo = "未找到合适的custid"
                    # elif log.find("UnboundLocalError: local variable 'stkcode' referenced before assignment") > 0:
                    # elif len(re.findall(r"NG(.+?)>", log))> 0:
                    #     result = "NG"
                    else:
                        errorinfo = ""
                else:
                    errorinfo = errorinfo
            else:
                errorinfo = ''
        # 表头数据统计
        # name = item.xpath('./tr[1]/td[2]/text()')[0]
        # result = item.xpath('./tr[1]/td[1]/text()')[0]
        duration = item.xpath('./tr[1]/td[3]/text()')[0]
        link = ''
        print(name,result)
        case_result = Case(name, resultnew, fund_acc, duration, market,stktype, orderstatus,stkcode,secuid,price,qty,ordertype,sno,errorinfo,businessname,matchsno,link)
        case_list.append(case_result)

def html_to_list(file_name, case_list, report_title):
    # 把html的用例结果转化为list
    start_str_list = ['test_']
    with open(r'..\report\report.html', 'r', encoding='utf-8') as f:
        # 读取文件内容
        content = f.read()
        # 转化为树
        tree = etree.HTML(content)
        # 获取用例类型 ['tdx_']
        for item in start_str_list:
            if tree.xpath("//*[contains(@class,'results-table-row')]//tr[1]/td[2]/text()")[0].find(item) != -1:
                start_str = item
                break
        report_title['title'] = 'Sheet1' + start_str[0:-1] + '测试报告'
        start_time = tree.xpath("//p[1]/text()[1]")[0]
        report_title['start_time'] = start_time[start_time.find('on') + 3: start_time.find(' by')]
        duration = tree.xpath("//p[2]/text()[1]")[0]
        seconds = duration[duration.find('in') + 3: duration.find(' seconds')]
        report_title['duration'] = convert(float(seconds))
        # 依次遍历成功的用例,按照"用例名":"pass"存入case_dic
        search_case_resut(case_list, 'passed', tree, start_str)
        search_case_resut(case_list, 'failed', tree, start_str)

def list_to_xlsx(case_list, report_title, xlsx_path):
    """
    遍历数据到excel
    """
    workbook = openpyxl.load_workbook(xlsx_path)
    sheet_name = 'Sheet'
    worksheet = workbook[sheet_name]
    worksheet.title = report_title['title']
    passed = Font('solid', color='0000ff')
    failed = Font('solid', color='ff0000')
    NG = Font('solid', color='ff8c00')
    black = Font('solid', color='000000')
    passed_count = 0
    NG_count = 0
    failed_count = 0
    pos = 7
    worksheet.cell(1, 1, report_title['title'])
    worksheet.cell(4, 2, report_title['start_time'])
    worksheet.cell(5, 2, report_title['duration'] + '(h:m:s)')
    for case in case_list:
        worksheet.cell(pos, 1, case.name)
        worksheet.cell(pos, 2, case.market)
        worksheet.cell(pos, 3, case.stktype)
        worksheet.cell(pos, 4, case.orderstatus)
        worksheet.cell(pos, 5, case.fund_acc)
        worksheet.cell(pos, 6, case.stkcode)
        worksheet.cell(pos, 7, case.secuid)
        worksheet.cell(pos, 8, case.price)
        worksheet.cell(pos, 9, case.qty)
        worksheet.cell(pos, 10, case.ordertype)
        worksheet.cell(pos, 11, case.sno)
        # print(case.result)
        worksheet.cell(pos, 12, case.duration + 's')

        if case.result == 'passed' or case.result == 'Passed':
            worksheet.cell(pos, 13, case.result).font = passed
            passed_count += 1
        elif case.result == 'NG':
            worksheet.cell(pos, 13, case.result).font = NG
            NG_count += 1
            # failed_count -= 1
        elif case.result == 'failed' or case.result == 'Failed':
            worksheet.cell(pos, 13, case.result).font = failed
            failed_count += 1
        worksheet.cell(pos, 14, case.link)
        worksheet.cell(pos, 15, case.errorinfo)
        pos += 1
    worksheet.cell(1, 14, passed_count + failed_count + NG_count).font = black
    worksheet.cell(2, 14, passed_count).font = passed
    worksheet.cell(3, 14, NG_count).font = NG
    worksheet.cell(4, 14, failed_count).font = failed
    worksheet.cell(5, 14, str(passed_count / (passed_count + failed_count + NG_count) * 100)[:5] + '%').font = black
    today = datetime.datetime.now().strftime('%Y%m%d%H%M')
    reportname = 'report_' + case.businessname + '_' + today + '.xlsx'
    workbook.save(filename=reportname)
    return reportname

def write_results(filepath, sheetname):
    """运行完成生成报告"""
    print('-------------------生成report-------------------')
    file_list = os.listdir(r'..\report')
    print(file_list)
    case_list = []
    report_title = {}
    for file in file_list:
        if 'report.html' in file:
            print('report.html')
            html_to_list(file, case_list, report_title)
    # 打开已存在的报告
    workbook = openpyxl.load_workbook(filepath)
    worksheet = workbook['{}'.format(sheetname)]

    fontpass = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False, color='0000ff')  # 蓝
    fontfailed = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False,  color='ff0000')  # 红
    fontNG = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False, color='ff8c00')  # 橙

    max_row = worksheet.max_row

    # 根据excel格式从第2行显示date
    for case in case_list:
        for pos in range(2, max_row + 1):
            if case.name == worksheet.cell(pos, 1).value:
                print(case.name)
                # 写入执行数据
                worksheet.cell(pos, 10, case.fund_acc)
                worksheet.cell(pos, 11, case.stkcode)
                worksheet.cell(pos, 12, case.sno)
                worksheet.cell(pos, 13, case.mathsno)
                if case.result == 'passed':
                    worksheet.cell(pos, 14, case.result).font = fontpass  # 写入成功执行结果
                elif case.result == 'failed':
                    worksheet.cell(pos, 14, case.result).font = fontfailed  # 写入失败执行结果
                elif case.result == 'NG':
                    worksheet.cell(pos, 14, case.result).font = fontNG  # 写入NG执行结果
                break

    workbook.save(filepath)
    print('-------------------完成report-------------------')

def write_run_results(filepath, sheetname, caseid, custid, stkcode,price, sno, matchsno, result, errorinfo, runtime):
    """边运行边生成报告"""
    print('-------------------写入report-------------------')
    # 打开已存在的报告
    workbook = openpyxl.load_workbook(filepath)
    worksheet = workbook['{}'.format(sheetname)]

    fontpass = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False, color='0000ff')  # 蓝
    fontfailed = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False,  color='ff0000')  # 红
    fontNG = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False, color='ff8c00')  # 橙

    max_row = worksheet.max_row
    # passed_count = worksheet.cell(2, 14).value
    # NG_count = worksheet.cell(3, 14).value
    # failed_count = worksheet.cell(4, 14).value

    # 根据excel格式从第2行显示date
    for pos in range(7, max_row + 1):
        # print(worksheet.cell(pos, 1).value, pos, max_row)
        if caseid == worksheet.cell(pos, 1).value:
            # 写入前清空数据
            worksheet.cell(pos, 13).value = None
            worksheet.cell(pos, 14).value = None
            worksheet.cell(pos, 15).value = None
            worksheet.cell(pos, 16).value = None
            worksheet.cell(pos, 17).value = None
            # 写入新数据
            worksheet.cell(pos, 13, custid)
            worksheet.cell(pos, 14, stkcode)
            worksheet.cell(pos, 15, price)
            worksheet.cell(pos, 16, sno)
            worksheet.cell(pos, 17, matchsno)
            if result == 'passed':
                worksheet.cell(pos, 18, result).font = fontpass  # 写入执行结果
            elif result == 'failed':
                worksheet.cell(pos, 18, result).font = fontfailed  # 写入执行结果
            elif result == 'NG':
                worksheet.cell(pos, 18, result).font = fontNG  # 写入执行结果
            worksheet.cell(pos, 19, errorinfo)
            worksheet.cell(pos, 20, runtime)

    workbook.save(filepath)
    print('-------------------完成report-------------------')

def write_run_checkstk_results(filepath, sheetname, caseid, stkcode, result, errorinfo, runtime):
    """边运行边生成报告"""
    print('-------------------写入report-------------------')
    # 打开已存在的报告
    workbook = openpyxl.load_workbook(filepath)
    worksheet = workbook['{}'.format(sheetname)]

    fontpass = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False, color='0000ff')  # 蓝
    fontfailed = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False,  color='ff0000')  # 红
    fontNG = Font(u'微软雅黑', size=11, bold=True, italic=False, strike=False, color='ff8c00')  # 橙

    max_row = worksheet.max_row
    # passed_count = worksheet.cell(2, 14).value
    # NG_count = worksheet.cell(3, 14).value
    # failed_count = worksheet.cell(4, 14).value

    # 根据excel格式从第2行显示date
    for pos in range(7, max_row + 1):
        # print(worksheet.cell(pos, 1).value, pos, max_row)
        if caseid == worksheet.cell(pos, 1).value:
            # 写入前清空数据
            worksheet.cell(pos, 7).value = None
            worksheet.cell(pos, 8).value = None
            worksheet.cell(pos, 9).value = None
            worksheet.cell(pos, 10).value = None
            # 写入新数据
            worksheet.cell(pos, 7, stkcode)
            worksheet.cell(pos, 8, result)
            worksheet.cell(pos, 9, errorinfo)
            worksheet.cell(pos, 10, runtime)
            if result == 'passed':
                worksheet.cell(pos, 8, result).font = fontpass  # 写入执行结果
            elif result == 'failed':
                worksheet.cell(pos, 8, result).font = fontfailed  # 写入执行结果
            elif result == 'NG':
                worksheet.cell(pos, 8, result).font = fontNG  # 写入执行结果
            worksheet.cell(pos, 9, errorinfo)
            worksheet.cell(pos, 10, runtime)

    workbook.save(filepath)
    print('-------------------完成report-------------------')


# 合报告代码-------start
def write_report(case_path, case_list):
    """
    获取excel report - 用例数据
    """
    # 打开已存在的报告
    workbook = openpyxl.load_workbook(case_path)
    worksheet = workbook['通达信V11.0tdx测试报告']
    max_row = worksheet.max_row
    passed_count = worksheet.cell(2, 14).value
    NG_count = worksheet.cell(3, 14).value
    failed_count = worksheet.cell(4, 14).value
    # print("passed_count:",passed_count)
    # print("failed_count:",failed_count)
    passed = Font('solid', color='0000ff')
    failed = Font('solid', color='ff0000')
    NG = Font('solid', color='ff8c00')
    black = Font('solid', color='000000')
    # max_cow = worksheet.max_column
    # 根据excel格式从第6行显示date
    for case in case_list:
        for pos in range(7,max_row+1):
            oldresult = worksheet.cell(pos,13).value
            # print('pos:',pos)
            # print('excelname:1111',worksheet.cell(pos, 1).value)
            # print('excelname:1111',case.name)
            if case.name == worksheet.cell(pos, 1).value:
                worksheet.cell(pos, 1, case.name)
                worksheet.cell(pos, 2, case.market)
                worksheet.cell(pos, 3, case.stktype)
                worksheet.cell(pos, 4, case.orderstatus)
                worksheet.cell(pos, 5, case.fund_acc)
                worksheet.cell(pos, 6, case.stkcode)
                worksheet.cell(pos, 7, case.secuid)
                worksheet.cell(pos, 8, case.price)
                worksheet.cell(pos, 9, case.qty)
                worksheet.cell(pos, 10, case.ordertype)
                worksheet.cell(pos, 11, case.sno)
                worksheet.cell(pos, 12, case.duration + 's')
                if case.result == 'passed' or case.result == 'Passed':
                    worksheet.cell(pos, 13, case.result).font = passed
                    passed_count += 1
                    if oldresult == 'NG':
                        NG_count -= 1
                    else:
                        failed_count -= 1
                elif case.result == 'NG':
                    worksheet.cell(pos, 13, case.result).font = NG
                    if oldresult == 'failed':
                        NG_count -= 1
                        failed_count += 1
                elif case.result == 'failed' or case.result == 'Failed':
                    worksheet.cell(pos, 13, case.result).font = failed
                    if oldresult == 'NG':
                        NG_count -= 1
                        failed_count += 1
                worksheet.cell(pos, 14, case.link)
                worksheet.cell(pos, 15, case.errorinfo)
                # worksheet.cell(1, 14, passed_count + failed_count + NG_count).font = black
                worksheet.cell(2, 14, passed_count).font = passed
                worksheet.cell(3, 14, NG_count).font = NG
                worksheet.cell(4, 14, failed_count).font = failed
                worksheet.cell(5, 14, str(passed_count / (passed_count + failed_count + NG_count) * 100)[:5] + '%').font = black
                break

    workbook.save(case_path)


if __name__ == '__main__':
    # file_list = os.listdir()
    # case_list = []
    # report_title = {}
    # for file in file_list:
    #     if 'report.html' in file:
    #         html_to_list(file, case_list, report_title)
    # # 第一次执行生成报告
    # list_to_xlsx(case_list, report_title, XLSX_PATH)
    # 重载-更新报告
    # casedate = os.path.join(ROOT_DIR, 'report', 'report_双融买卖_202207130939.xlsx')
    write_run_results(os.path.join(TEST_CASE_PATH, 'Tdx测试报告_202302171517.xlsx'), '普通买卖', '集中','165320221', '600000','1','2','','','')