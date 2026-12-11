#!user/bin/env python3
# -*- coding: gbk -*-
import datetime
import json
import sys
import threading
import time
import pytest
import openpyxl
import wx
import os
import signal
from openpyxl import load_workbook
from openpyxl.utils import get_column_letter
from copy import copy


class testFrame(wx.Frame):

    def __init__(self, parent=None, title="通达信自动化执行窗口", size=(670, 800)):
        wx.Frame.__init__(self, parent=parent, title=title, size=size)
        self.pnl = wx.Panel(self)
        self.SetBackgroundColour(wx.Colour('#FAF9F9'))
        self.tipJZ = wx.StaticText(self.pnl, label="新版本第一次运行前需点击初始化入参：", pos=(20, 20))
        initbtnjz = wx.Button(self.pnl, label="* 初始化对买对卖交易用例", pos=(125, 65))
        initbtnjzjh = wx.Button(self.pnl, label="* 初始化对买对卖交易用例简化版", pos=(125, 95))
        initbtnjz.Bind(wx.EVT_BUTTON, self.initcopyexcelJZ)
        initbtnjzjh.Bind(wx.EVT_BUTTON, self.initcopyexcelJZjh)
        self.filenameJZ = wx.StaticText(self.pnl, label=json_load()[0:26], pos=(265, 69))
        # 历史重载
        cz_jz = wx.ToggleButton(self.pnl, label="选择集中用例", pos=(480, 65))
        cz_jz.Bind(wx.EVT_TOGGLEBUTTON, self.add_history)
        self.line1 = wx.StaticText(self.pnl, label='', pos=(20, 120), size=(620, 1))
        # checkbox选择用例
        self.tree_case()
        self.line2 = wx.StaticText(self.pnl, label='', pos=(20, 620), size=(620, 1))
        # 备注
        self.txtTipText = wx.StaticText(self.pnl, label="注 意 : 每个版本只需要点一次“初始化用例”按钮即可，生成一个新的excel文件（执行时excel不可打开），"
                                                        "然后就\n\n可以操作执行各个业务文件路径：D:/TdxUI/report/Tdx期权测试报告_日期时间.xlsx \n\n 执行完后结果会写入这个文件中，作为测试报告",
                                        pos=(20, 640))
        # 样式style
        self.line1.SetBackgroundColour('#E1E2EC')
        self.line2.SetBackgroundColour('#E1E2EC')
        self.txtTipText.SetForegroundColour('#0000CC')
        initbtnjz.SetForegroundColour('red')
        initbtnjz.SetBackgroundColour('white')
        self.tipJZ.SetForegroundColour('red')

    def tree_case(self):
        '''
        树，执行用例
        '''
        # self.pnl = wx.Panel(self)
        promot = wx.StaticText(self.pnl, label='请勾选要执行的项目：', pos=(20, 140))
        # 树
        item_0 = 130
        item_1 = 60
        icheck_y = 180
        wx.StaticText(self.pnl, label='现货交易：', pos=(item_1, icheck_y))
        self.jz_check_buysell_both = wx.CheckBox(self.pnl, -1, '对买对卖', pos=(item_0, icheck_y + 30), size=(100, -1))
        self.jz_check_static_trade_step_size = wx.CheckBox(self.pnl, -1, '经典交易步长数量校验', pos=(item_0, icheck_y + 60), size=(-1, -1))
        self.jz_check_plane_trade_step_size = wx.CheckBox(self.pnl, -1, '平面交易步长数量校验', pos=(item_0, icheck_y + 90), size=(-1, -1))
        self.jz_check_flash_step_size = wx.CheckBox(self.pnl, -1, '闪电交易步长数量校验', pos=(item_0, icheck_y + 120),size=(-1, -1))
        self.sr_check_static_trade_step_size = wx.CheckBox(self.pnl, -1, '双融经典交易步长数量校验', pos=(item_0, icheck_y + 150),
                                                           size=(-1, -1))
        self.sr_check_plane_trade_step_size = wx.CheckBox(self.pnl, -1, '双融平面交易步长数量校验', pos=(item_0, icheck_y + 180),
                                                          size=(-1, -1))
        self.sr_check_flash_step_size = wx.CheckBox(self.pnl, -1, '双融闪电交易步长数量校验', pos=(item_0, icheck_y + 210),
                                                    size=(-1, -1))
        item_0 = 430
        item_1 = 350
        icheck_y2 = 180
        self.runbtn = wx.ToggleButton(self.pnl, label='执 行', pos=(400, 550), size=(80, 30))
        self.runbtn.Bind(wx.EVT_TOGGLEBUTTON, self.click_runbtn)
        self.stopbtn = wx.ToggleButton(self.pnl, label='停 止', pos=(500, 550), size=(80, 30))
        self.stopbtn.Bind(wx.EVT_TOGGLEBUTTON, self.stop)
        self.runbtn.SetForegroundColour('red')
        self.runbtn.SetBackgroundColour('white')
        self.stopbtn.SetForegroundColour('#0000CC')
        self.stopbtn.SetBackgroundColour('white')

    def click_runbtn(self, e):
        '''
          执行按钮开启进程
        :param e:
        :return:
        '''
        obj = e.GetEventObject()
        isPressed = obj.GetValue()
        if isPressed:
            t1 = threading.Thread(target=self.run_pytest)
            t1.start()
            print(t1)

    def run_pytest(self):
        '''
        执行pytest脚本路径
        :return:
        '''
        print('执行开始...')
        self.get_message('执行开始... 点击OK继续...')
        if self.jz_check_buysell_both.IsChecked():
            self.runBuySellStatic()
        if self.jz_check_static_trade_step_size.IsChecked():
            self.runBuySellStaticTradeStepSize()
        if self.jz_check_plane_trade_step_size.IsChecked():
            self.runBuySellPlaneTradeStepSize()
        if self.jz_check_flash_step_size.IsChecked():
            self.runBuySellFlashStepSize()
        if self.sr_check_static_trade_step_size.IsChecked():
            self.runBuySellSrStaticTradeStepSize()
        if self.sr_check_plane_trade_step_size.IsChecked():
            self.runBuySellSrPlaneTradeStepSize()
        if self.sr_check_flash_step_size.IsChecked():
            self.runBuySellSrFlashStepSize()

    def runCheckStkpye(self):
        os.chdir(ROOT_DIR + "/tdx/")
        pytest.main(["tdx_checkstktype.py", "-v", "-s"])

    def runBuySellStatic(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        pytest.main(["tdx_static_buy_sell.py", "-v", "-s"])

    def runBuySellStaticTradeStepSize(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        os.environ["STEP_SIZE"] = "经典交易步长数量"
        pytest.main(["tdx_buy_sell_step_size.py", "-v", "-s"])

    def runBuySellPlaneTradeStepSize(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        os.environ["STEP_SIZE"] = "平面交易步长数量"
        pytest.main(["tdx_buy_sell_step_size.py", "-v", "-s"])

    def runBuySellFlashStepSize(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        os.environ["STEP_SIZE"] = "闪电交易步长数量"
        pytest.main(["tdx_buy_sell_step_size.py", "-v", "-s"])

    def runBuySellSrStaticTradeStepSize(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        os.environ["STEP_SIZE"] = "双融经典交易步长数量"
        pytest.main(["tdx_buy_sell_sr_step_size.py", "-v", "-s"])

    def runBuySellSrPlaneTradeStepSize(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        os.environ["STEP_SIZE"] = "双融平面交易步长数量"
        pytest.main(["tdx_buy_sell_sr_step_size.py", "-v", "-s"])

    def runBuySellSrFlashStepSize(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        os.environ["STEP_SIZE"] = "双融闪电交易步长数量"
        pytest.main(["tdx_buy_sell_sr_step_size.py", "-v", "-s"])

    def add_history(self, e):
        '''
           选择历史报告jz
        :param e:
        :return:
        '''
        obj = e.GetEventObject()
        isPressed = obj.GetValue()

        if isPressed:
            dlg = wx.FileDialog(self, message="选择单个文件", defaultFile="", style=wx.FC_OPEN)
            if dlg.ShowModal() == wx.ID_OK:
                print(dlg.GetPath())
                excelname = dlg.GetPath()[16:60]
                print(excelname)
                self.filenameJZ.Label = excelname
                json_dump(excelname)
            dlg.Destroy()

    def initcopyexcelJZ(self, evt):
        '''复制期权用例模板'''
        self.filenameJZ.Hide()
        filename = copyexcelfile()
        json_dump(filename)
        self.txtnewJZ = wx.StaticText(self.pnl, label=filename, pos=(265, 69))
        print(filename)

    def initcopyexcelJZjh(self, evt):
        '''复制期权用例简版模板'''
        self.filenameJZ.Hide()
        filename = copyexcelfilejh()
        json_dump(filename)
        self.txtnewJZ = wx.StaticText(self.pnl, label=filename, pos=(265, 69))
        print(filename)

    def create_thread(self, target):
        '''线程'''
        thread = threading.Thread(target=target)
        thread.daemon = True
        thread.start()

    def get_message(self, msg):
        '''
            弹出提醒
        :param msg:
        :return:
        '''
        dlg = wx.MessageDialog(None, msg, '提示', wx.OK)
        dlg.ShowModal()
        dlg.Destroy()

    def stop(self, evt):
        sys.exit(0)


ROOT_DIR = 'D:/TdxUI/'
# JSON文件目录
JSON_PATH = os.path.join(ROOT_DIR, 'common/')
# 测试用例目录
TEST_CASE_PATH = os.path.join(ROOT_DIR + '/report/')


def copyexcelfile():
    filename = TEST_CASE_PATH + "Tdx经典现货对买对卖测试.xlsx"
    print("备份入参文件：", filename)
    todaytime = datetime.datetime.now().strftime('%Y%m%d%H%M')
    newxlsname = 'Tdx经典现货对买对卖测试报告' + '_' + todaytime + '.xlsx'
    wb = load_workbook(filename)
    wb2 = openpyxl.Workbook()

    sheetnames = wb.sheetnames
    for sheetname in sheetnames:
        print(sheetname)
        sheet = wb[sheetname]
        sheet2 = wb2.create_sheet(sheetname)
        # tab颜色
        sheet2.sheet_properties.tabColor = sheet.sheet_properties.tabColor

        # 开始处理合并单元格形式为“(<CellRange A1：A4>,)，替换掉(<CellRange 和 >,)' 找到合并单元格
        wm = list(sheet.merged_cells)
        if len(wm) > 0:
            for i in range(0, len(wm)):
                cell2 = str(wm[i]).replace('(<CellRange ', '').replace('>,)', '')
                sheet2.merge_cells(cell2)

        for i, row in enumerate(sheet.iter_rows()):
            sheet2.row_dimensions[i + 1].height = sheet.row_dimensions[i + 1].height
            for j, cell in enumerate(row):
                sheet2.column_dimensions[get_column_letter(j + 1)].width = sheet.column_dimensions[
                    get_column_letter(j + 1)].width
                sheet2.cell(row=i + 1, column=j + 1, value=cell.value)

                # 设置单元格格式
                source_cell = sheet.cell(i + 1, j + 1)
                target_cell = sheet2.cell(i + 1, j + 1)
                target_cell.fill = copy(source_cell.fill)
                if source_cell.has_style:
                    target_cell._style = copy(source_cell._style)
                    target_cell.font = copy(source_cell.font)
                    target_cell.border = copy(source_cell.border)
                    target_cell.fill = copy(source_cell.fill)
                    target_cell.number_format = copy(source_cell.number_format)
                    target_cell.protection = copy(source_cell.protection)
                    target_cell.alignment = copy(source_cell.alignment)

    if 'Sheet' in wb2.sheetnames:
        del wb2['Sheet']

    wb2.save(TEST_CASE_PATH + newxlsname)

    wb.close()
    wb2.close()
    return newxlsname


def copyexcelfilejh():
    filename = TEST_CASE_PATH + "Tdx经典现货简化测试.xlsx"
    print("备份入参文件：", filename)
    todaytime = datetime.datetime.now().strftime('%Y%m%d%H%M')
    newxlsname = 'Tdx经典现货简化测试报告' + '_' + todaytime + '.xlsx'
    wb = load_workbook(filename)
    wb2 = openpyxl.Workbook()

    sheetnames = wb.sheetnames
    for sheetname in sheetnames:
        print(sheetname)
        sheet = wb[sheetname]
        sheet2 = wb2.create_sheet(sheetname)
        # tab颜色
        sheet2.sheet_properties.tabColor = sheet.sheet_properties.tabColor
        # 开始处理合并单元格形式为“(<CellRange A1：A4>,)，替换掉(<CellRange 和 >,)' 找到合并单元格
        wm = list(sheet.merged_cells)
        if len(wm) > 0:
            for i in range(0, len(wm)):
                cell2 = str(wm[i]).replace('(<CellRange ', '').replace('>,)', '')
                sheet2.merge_cells(cell2)

        for i, row in enumerate(sheet.iter_rows()):
            sheet2.row_dimensions[i + 1].height = sheet.row_dimensions[i + 1].height
            for j, cell in enumerate(row):
                sheet2.column_dimensions[get_column_letter(j + 1)].width = sheet.column_dimensions[
                    get_column_letter(j + 1)].width
                sheet2.cell(row=i + 1, column=j + 1, value=cell.value)
                # 设置单元格格式
                source_cell = sheet.cell(i + 1, j + 1)
                target_cell = sheet2.cell(i + 1, j + 1)
                target_cell.fill = copy(source_cell.fill)
                if source_cell.has_style:
                    target_cell._style = copy(source_cell._style)
                    target_cell.font = copy(source_cell.font)
                    target_cell.border = copy(source_cell.border)
                    target_cell.fill = copy(source_cell.fill)
                    target_cell.number_format = copy(source_cell.number_format)
                    target_cell.protection = copy(source_cell.protection)
                    target_cell.alignment = copy(source_cell.alignment)

    if 'Sheet' in wb2.sheetnames:
        del wb2['Sheet']

    wb2.save(TEST_CASE_PATH + newxlsname)

    wb.close()
    wb2.close()
    return newxlsname


def json_dump(data):
    with open(JSON_PATH + "json_data.json", "w") as file_object:
        json.dump(data, file_object)


def json_dumpsr(data):
    # jsonFile = open("json_data.json", mode="r")
    with open(JSON_PATH + "json_datasr.json", "w") as file_object:
        json.dump(data, file_object)


def json_load():
    with open(JSON_PATH + "json_data.json") as file_object:
        data = json.load(file_object)
    return data


def json_loadsr():
    with open(JSON_PATH + "json_datasr.json") as file_object:
        data = json.load(file_object)
    return data


if __name__ == '__main__':
    app = wx.App()
    frame = testFrame(title="通达信自动化执行窗口")
    frame.Show()
    app.MainLoop()
    # json_dumpsr('11111')
