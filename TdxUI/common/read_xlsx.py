# -*- coding:utf-8 -*-
import datetime
import os

import openpyxl
import pandas as pd
from openpyxl.styles import Font
# from config.configInfo import XLSX_PATH
from config.configInfo import ROOT_DIR

def get_case_data_jzjy(case_path, sheet_name_):
    """
    获取excel 普通买卖 - 用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str}, keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print('1111',num_rows_columns)
    par_list = []

    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(i,row_value)
        par_dict = {}
        for j in range(len(row_value)):
            # if str(str(row_value[4])).isdigit():
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['成交策略'] = str(row_value[3])
            par_dict["交易类型"] = str(row_value[4])
            par_dict["证券类型"] = str(row_value[5])
            par_dict["品种"] = str(row_value[6])
            par_dict["委托方式"] = str(row_value[7])
            par_dict["价格"] = str(row_value[8])
            par_dict["委托数量"] = str(row_value[9])
            par_dict["币种"] = str(row_value[10])
            par_dict["股转层级"] = str(row_value[11])
            par_dict["成交编号"] = str(row_value[16])
            par_dict["执行结果"] = str(row_value[17])
            par_dict["当日委托校验"] = str(row_value[23])
        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('执行结果为：passed')

    return par_list

def get_case_data_ggtjz(case_path, sheet_name_):
    """
    获取excel 港股通-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['成交策略'] = str(row_value[3])
            par_dict["交易类型"] = str(row_value[4])
            par_dict["委托方式"] = str(row_value[5])
            par_dict["价格"] = str(row_value[6])
            par_dict["委托数量"] = str(row_value[7])
            par_dict["处理方式"] = str(row_value[8])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_case_data_ggtvotejz(case_path, sheet_name_):
    """
    获取excel 港股通投票申报和公司行为申报 - 用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str}, keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print('1111',num_rows_columns)
    par_list = []

    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(i,row_value)
        par_dict = {}
        for j in range(len(row_value)):
            # if str(str(row_value[4])).isdigit():
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['业务类型'] = str(row_value[3])
            par_dict["交易类型"] = str(row_value[4])
            par_dict["委托方式"] = str(row_value[5])
            par_dict["委托数量"] = str(row_value[6])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('执行结果为：passed')

    return par_list


def get_case_data_transferjz(case_path, sheet_name_):
    """
    获取excel 银证转账-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "业务类型"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['业务类型'] = str(row_value[2])
            par_dict['币种'] = str(row_value[3])
            par_dict["转账金额"] = str(row_value[4])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_case_data_reversejz(case_path, sheet_name_):
    """
    获取excel 国债逆回购-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['成交策略'] = str(row_value[3])
            par_dict["委托类型"] = str(row_value[4])
            par_dict["数量"] = str(row_value[5])
            par_dict["价格"] = str(row_value[6])
            par_dict["业务类型"] = str(row_value[7])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')
    return par_list

def get_case_data_fundjz(case_path, sheet_name_):
    """
    获取excel 场内基金-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5,num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['交易类型'] = str(row_value[3])
            par_dict["数量"] = str(row_value[4])
            par_dict['业务类型'] = str(row_value[5])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_case_data_etfjz(case_path, sheet_name_):
    """
    获取excel ETF网下认购-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5,num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['认购方式'] = str(row_value[3])
            par_dict["数量"] = str(row_value[4])
            par_dict['业务类型'] = str(row_value[5])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_case_data_rzrq(case_path, sheet_name_):
    """
    获取excel 双融担保品买卖 - 用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "业务类型"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            # if str(str(row_value[4])).isdigit():
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['业务类型'] = str(row_value[2])
            par_dict['市场'] = str(row_value[3])
            par_dict['成交策略'] = str(row_value[4])
            par_dict["交易类型"] = str(row_value[5])
            par_dict["证券类型"] = str(row_value[6])
            par_dict["品种"] = str(row_value[7])
            par_dict["委托方式"] = str(row_value[8])
            par_dict["价格"] = str(row_value[9])
            par_dict["委托数量"] = str(row_value[10])
            par_dict["币种"] = str(row_value[11])
            par_dict["成交编号"] = str(row_value[16])
            par_dict["执行结果"] = str(row_value[17])
            par_dict["当日委托校验"] = str(row_value[23])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_case_data_transfersr(case_path, sheet_name_):
    """
    获取excel 银证转账-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "业务类型"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['业务类型'] = str(row_value[2])
            par_dict['币种'] = str(row_value[3])
            par_dict["转账金额"] = str(row_value[4])
            par_dict["系统"] = str(row_value[5])

            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_case_data_newstk(case_path, sheet_name_):
    """
    获取excel 银证转账-用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str},  keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "业务类型"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print(num_rows_columns)
    par_list = []
    for i in range(5,num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(row_value)
        par_dict = {}
        for j in range(len(row_value)):
            par_dict['case_id'] = str(row_value[0])
            par_dict['用例名称'] = str(row_value[1])
            par_dict['业务类型'] = str(row_value[2])
            par_dict["执行结果"] = str(row_value[17])

        if len(par_dict) > 1:
            # print(par_dict['执行结果'])
            if par_dict['执行结果'] != 'passed':
                par_list.append(par_dict)
            else:
                print(par_dict['case_id'], '：passed')
        else:
            print('无入参用例！执行结果都为：passed')

    return par_list

def get_check_stktype(case_path, sheet_name_):
    """
    获取excel 普通买卖 - 用例数据
    """
    # 获取总行和总列数
    # converters解决excel文件中以0开头的数据缺失的问题，文件头里的股票代码要从excel复制粘贴
    df = pd.read_excel(case_path, sheet_name=sheet_name_, converters={u'委托数量': str}, keep_default_na=False)
    # 删除空得行
    # df = df[~(df['用例名称'].isnull())]
    # df = df.dropna(subset=["用例名称", "市场"])
    num_rows_columns = df.shape  # 同时获取行数和列数
    # print('1111',num_rows_columns)
    par_list = []

    for i in range(5, num_rows_columns[0]):
        row_value = df.loc[i].values
        # print(i,row_value)
        par_dict = {}
        for j in range(len(row_value)):
            # if str(str(row_value[4])).isdigit():
            par_dict['case_id'] = str(row_value[0])
            par_dict['业务'] = str(row_value[1])
            par_dict['市场'] = str(row_value[2])
            par_dict['业务类别'] = str(row_value[3])
            par_dict['证券类型'] = str(row_value[4])
            par_dict["品种"] = str(row_value[5])
            par_dict["执行结果"] = str(row_value[7])
        par_list.append(par_dict)
        # if len(par_dict) > 1:
        #     # print(par_dict['执行结果'])
        #     if par_dict['执行结果'] != 'passed':
        #         par_list.append(par_dict)
        #     else:
        #         print(par_dict['case_id'], '：passed')
        # else:
        #     print('执行结果为：passed')

    return par_list

def list_to_xlsx(case_list, casedate):
    """
    遍历数据到excel
    """
    workbook = openpyxl.load_workbook(casedate)
    sheet_name = '通达信V11.0tdx测试报告'
    worksheet = workbook[sheet_name]
    # worksheet.title = report_title['title']
    if worksheet.cell(row=1,column=1).value == '':
        worksheet.title = "通达信V11.0测试报告"
        passed = Font('solid', color='0000ff')
        failed = Font('solid', color='ff0000')
        NG = Font('solid', color='ff8c00')
        black = Font('solid', color='000000')
        passed_count = 0
        NG_count = 0
        failed_count = 0
        worksheet.cell(1, 1, worksheet.title)
    pos = 7
    # worksheet.cell(4, 2, report_title['start_time'])
    # worksheet.cell(5, 2, report_title['duration'] + '(h:m:s)')
    # for i in range(10000):
    for i in range(1,10000):
        a=worksheet.cell(row=pos, column=1).value
        print(a)
        if worksheet.cell(row=pos, column=1).value is None:
            worksheet.cell(pos, 1, case_list[0])
            worksheet.cell(pos, 2, case_list[1])
            worksheet.cell(pos, 3, case_list[2])
            worksheet.cell(pos, 4, case_list[3])
            worksheet.cell(pos, 5, case_list[4])
            worksheet.cell(pos, 6, case_list[5])
            worksheet.cell(pos, 7, case_list[6])
            worksheet.cell(pos, 8, case_list[7])
            worksheet.cell(pos, 9, case_list[8])
            worksheet.cell(pos, 10, case_list[9])
            worksheet.cell(pos, 11, case_list[10])
            # worksheet.cell(pos, 13, case_list[12])
            break
        else:
            pos += 1
    #     # print(case.result)
    #     worksheet.cell(pos, 12, case.duration + 's')
    #
    #     if case.result == 'passed' or case.result == 'Passed':
    #         worksheet.cell(pos, 13, case.result).font = passed
    #         passed_count += 1
    #     elif case.result == 'NG':
    #         worksheet.cell(pos, 13, case.result).font = NG
    #         NG_count += 1
    #         # failed_count -= 1
    #     elif case.result == 'failed' or case.result == 'Failed':
    #         worksheet.cell(pos, 13, case.result).font = failed
    #         failed_count += 1
    #     worksheet.cell(pos, 14, case.link)
    #     worksheet.cell(pos, 15, case.errorinfo)

    # worksheet.cell(1, 14, passed_count + failed_count + NG_count).font = black
    # worksheet.cell(2, 14, passed_count).font = passed
    # worksheet.cell(3, 14, NG_count).font = NG
    # worksheet.cell(4, 14, failed_count).font = failed
    # worksheet.cell(5, 14, str(passed_count / (passed_count + failed_count + NG_count) * 100)[:5] + '%').font = black
    # today = datetime.datetime.now().strftime('%Y%m%d%H%M')
    # reportname = 'report_' + '_' + today + '.xlsx'
    # if pos == 7:
    #     workbook.save(filename=reportname)
    #     return reportname
    # else:
    # casedate = os.path.join(ROOT_DIR, 'report', 'report_1.xlsx')
    workbook.save(casedate)


if __name__ == '__main__':
    # ret = get_case_data_rzrq(os.path.join(ROOT_DIR, 'testExcelData', '双融用例入参.xlsx'), '买卖参数')
    # ret=get_case_data_transferjz(os.path.join(ROOT_DIR, 'testExcelData', '用例入参.xlsx'), '验')
    # add_result_jzjy()
    ret =get_case_data_jzjy(os.path.join(ROOT_DIR, 'resource/testdata/', 'Tdx测试报告_202302171531.xlsx'), '普通买卖')
    print(ret)
    # casedate = os.path.join(ROOT_DIR, 'report', 'report_1.xlsx')
    # castlist= ('集中_上海_已成_买入_基金_黄金ETF_01', '上海', '基金', '限价委托', 1653035823, '518880', 'A101518803', 3.42, '200', '限价委托', '569')
    # list_to_xlsx(castlist, casedate)