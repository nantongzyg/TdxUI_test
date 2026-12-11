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
        # self.SetBackgroundColour(wx.Colour('#FFFFFF'))
        # 上部分UI
        # self.txtText = wx.StaticText(self.pnl, label="点击按钮查看代码是否NG：", pos=(20, 20))
        # initstktype = wx.Button(self.pnl, label="*代码类型测试*", pos=(245, 15))
        # initstktype.Bind(wx.EVT_BUTTON, self.runCheckStkpye)
        # self.filenameJZ = wx.StaticText(self.pnl, label="证券代码分类.xlsx", pos=(385, 20))
        self.tipJZ = wx.StaticText(self.pnl,  label="新版本第一次运行前需点击初始化入参：", pos=(20, 20))
        initbtnjz = wx.Button(self.pnl,  label="* 初始化集中用例", pos=(125, 65))
        initbtnjzjh = wx.Button(self.pnl, label="* 初始化集中用例简化版", pos=(125, 95))
        initbtnjz.Bind(wx.EVT_BUTTON, self.initcopyexcelJZ)
        initbtnjzjh.Bind(wx.EVT_BUTTON, self.initcopyexcelJZjh)
        self.filenameJZ = wx.StaticText(self.pnl,  label=json_load()[0:26], pos=(265, 69))
        # initbtnsr = wx.Button(self.pnl, label="* 初始化双融用例", pos=(125, 96))
        # initbtnsr.Bind(wx.EVT_BUTTON, self.initcopyexcelSR)
        # self.filenameSR = wx.StaticText(self.pnl, label=json_loadsr()[0:26], pos=(265, 100))
        # 历史重载
        cz_jz = wx.ToggleButton(self.pnl, label="选择集中用例", pos=(480, 65))
        cz_jz.Bind(wx.EVT_TOGGLEBUTTON, self.add_history)
        # cz_sr = wx.ToggleButton(self.pnl, label="选择双融用例", pos=(510, 96))
        # cz_sr.Bind(wx.EVT_TOGGLEBUTTON, self.add_historysr)
        self.line1 = wx.StaticText(self.pnl, label='', pos=(20, 120), size=(620, 1))
        # checkbox选择用例
        self.tree_case()
        self.line2 = wx.StaticText(self.pnl, label='', pos=(20, 620), size=(620, 1))
        # 查看报告
        # self.text_report = wx.StaticText(self.pnl, label='*重载历史用例', pos=(20, 450))
        # self.report = wx.TextCtrl(self.pnl, pos=(20, 490), size=(450, 28))


        # 备注
        self.txtTipText = wx.StaticText(self.pnl, label="注 意 : 每个版本只需要点一次“初始化用例”按钮即可，生成一个新的excel文件（执行时excel不可打开），"
       "然后就\n\n可以操作执行各个业务文件路径：D:/TdxUI/report/Tdx测试报告_日期时间.xlsx \n\n 执行完后结果会写入这个文件中，作为测试报告", pos=(20, 640))

        # 样式style
        self.line1.SetBackgroundColour('#E1E2EC')
        self.line2.SetBackgroundColour('#E1E2EC')
        self.txtTipText.SetForegroundColour('#0000CC')
        # self.txtTipText.SetBackgroundColour('#F9F993')
        initbtnjz.SetForegroundColour('red')
        initbtnjz.SetBackgroundColour('white')
        # initbtnsr.SetForegroundColour('red')
        # initbtnsr.SetBackgroundColour('white')
        self.tipJZ.SetForegroundColour('red')


    def tree_case(self):
        '''
        树，执行用例
        '''
        # self.pnl = wx.Panel(self)
        promot = wx.StaticText(self.pnl, label='请勾选要执行的项目：', pos=(20, 140))
        #树
        item_0 = 130
        item_1 = 60
        icheck_y = 180
        wx.StaticText(self.pnl, label='集中交易：', pos=(item_1, icheck_y))
        self.jz_check_buysell = wx.CheckBox(self.pnl, -1, '普通买卖', pos=(item_0, icheck_y), size=(100, -1))
        self.jz_check_ggtbuysell = wx.CheckBox(self.pnl, -1, '港股通买卖', pos=(item_0, icheck_y + 30), size=(100, -1))
        self.jz_check_banktr = wx.CheckBox(self.pnl, -1, '银证转账', pos=(item_0, icheck_y + 60), size=(100, -1))
        self.jz_check_fundre = wx.CheckBox(self.pnl, -1, '场内基金', pos=(item_0, icheck_y + 90), size=(100, -1))
        self.jz_check_etfre = wx.CheckBox(self.pnl, -1, 'ETF申赎', pos=(item_0, icheck_y + 120), size=(100, -1))
        self.jz_check_flashbuysell = wx.CheckBox(self.pnl, -1, '闪电下单', pos=(item_0, icheck_y + 150), size=(100, -1))
        self.jz_check_newstock = wx.CheckBox(self.pnl, -1, '一键打新', pos=(item_0, icheck_y + 180), size=(100, -1))
        self.jz_check_treasury = wx.CheckBox(self.pnl, -1, '国债逆回购', pos=(item_0, icheck_y + 210), size=(100, -1))
        self.jz_check_newbuysell = wx.CheckBox(self.pnl, -1, '新三板', pos=(item_0, icheck_y + 240), size=(100, -1))
        self.jz_check_bjsbuysell = wx.CheckBox(self.pnl, -1, '北交所', pos=(item_0, icheck_y + 270), size=(100, -1))
        self.jz_check_ggtvote = wx.CheckBox(self.pnl, -1, '港股通投票', pos=(item_0, icheck_y + 300), size=(100, -1))
        self.jz_check_aftmkt = wx.CheckBox(self.pnl, -1, '盘后委托', pos=(item_0, icheck_y + 330), size=(100, -1))
        self.jz_check_bondbuysell = wx.CheckBox(self.pnl, -1, '沪/深债券固收', pos=(item_0, icheck_y + 360), size=(100, -1))
        self.jz_check_bigbuysell = wx.CheckBox(self.pnl, -1, '大宗交易', pos=(item_0, icheck_y + 390), size=(100, -1))
        self.jz_check_todayentrust = wx.CheckBox(self.pnl, -1, '当日委托', pos=(item_0, icheck_y + 420), size=(100, -1))
        #self.jz_check_buysell02 = wx.CheckBox(self.pnl, -1, '普通买卖02', pos=(item_0, icheck_y + 360), size=(100, -1))
        # self.jz_check_zdy = wx.CheckBox(self.pnl, -1, '自定义', pos=(item_0, icheck_y + 160), size=(160, -1))
        item_0 = 430
        item_1 = 350
        icheck_y2 = 180
        wx.StaticText(self.pnl, label='融资融券：', pos=(item_1, icheck_y2))

        self.sr_check_buysellsr = wx.CheckBox(self.pnl, -1, '买卖业务', pos=(item_0, icheck_y2), size=(100, -1))
        self.sr_check_nestocksr = wx.CheckBox(self.pnl, -1, '一键打新', pos=(item_0, icheck_y2 + 30), size=(100, -1))
        self.sr_check_banktrsr = wx.CheckBox(self.pnl, -1, '银证转账', pos=(item_0, icheck_y2 + 60), size=(100, -1))
        #self.sr_check_buysellsr02 = wx.CheckBox(self.pnl, -1, '买卖业务02', pos=(item_0, icheck_y2 + 90), size=(100, -1))
        #self.sr_check_bjsbuysell = wx.CheckBox(self.pnl, -1, '北交所', pos=(item_0, icheck_y2 + 90), size=(100, -1))
        self.sr_check_classicsr = wx.CheckBox(self.pnl, -1, '经典交易', pos=(item_0, icheck_y2 + 90), size=(100, -1))
        self.sr_check_flashsr = wx.CheckBox(self.pnl, -1, '闪电下单', pos=(item_0, icheck_y2 + 120), size=(100, -1))
        #经典交易选择
        wx.StaticText(self.pnl, label='经典交易：', pos=(item_1, icheck_y2 + 210))
        self.jz_check_classicbuysellJZ = wx.CheckBox(self.pnl, -1, '经典买卖业务', pos=(item_0, icheck_y2+210), size=(100, -1))
        self.jz_check_funcidJZ = wx.CheckBox(self.pnl, -1, '登录功能号', pos=(item_0, icheck_y2 + 240), size=(100, -1))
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
        if self.jz_check_buysell.IsChecked():
            self.runBuySellJZ()
        if self.jz_check_banktr.IsChecked():
            self.runBankTransferSec()
        if self.jz_check_fundre.IsChecked():
            self.runFundRedemption()
        if self.jz_check_etfre.IsChecked():
            self.runETFBuySell()
        if self.jz_check_treasury.IsChecked():
            self.runTreasuryReverse()
        if self.jz_check_ggtbuysell.IsChecked():
            self.runGGTBuySellJZ()
        if self.jz_check_newstock.IsChecked():
            self.runNewStock()
        if self.jz_check_newbuysell.IsChecked():
            self.runNewBuySell()
        if self.jz_check_bondbuysell.IsChecked():
            self.runBondBuySell()
        if self.jz_check_bjsbuysell.IsChecked():
            self.runBJSBuySell()
        if self.jz_check_ggtvote.IsChecked():
            self.runGGTVote()
        if self.jz_check_flashbuysell.IsChecked():
            self.runFlashBuySellJZ()
        if self.jz_check_aftmkt.IsChecked():
            self.runAftMktBuySell()
        if self.sr_check_buysellsr.IsChecked():
            self.runBuySellSR()
        if self.sr_check_banktrsr.IsChecked():
            self.runBankTransferSecSR()
        if self.sr_check_flashsr.IsChecked():
            self.runFlashSR()
        if self.sr_check_classicsr.IsChecked():
            self.runClassicSR()
        if self.sr_check_nestocksr.IsChecked():
            self.runNewStockSR()
        # if self.sr_check_bjsbuysell.IsChecked():
        #      self.runBJSBuySellSR()
        if self.jz_check_classicbuysellJZ.IsChecked():
            self.runClassicBuySellJZ()
        if self.jz_check_bigbuysell.IsChecked():
            self.runBigbuysell()
        if self.jz_check_todayentrust.IsChecked():
            self.runTodayentrust()
        if self.jz_check_funcidJZ.IsChecked():
            self.runcountfuncid()

    # def runCheckStkpye(self,evt):
    #     os.chdir(ROOT_DIR)
    #     os.system("pytest tdx_checkstktype.py")

    def runCheckStkpye(self):
        os.chdir(ROOT_DIR + "/tdx/")
        #os.system("pytest tdx_checkstktype.py")
        pytest.main(["tdx_checkstktype.py", "-v", "-s"])

    def runBigbuysell(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_BuySellJZ.py")
        pytest.main(["tdx_Bigbuysell.py", "-v", "-s"])

    def runBuySellJZ(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_BuySellJZ.py")
        pytest.main(["tdx_BuySellJZ.py", "-v", "-s"])

    def runClassicBuySellJZ(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_BuySellJZ.py")
        pytest.main(["tdx_ClassicTrade.py", "-v", "-s"])



    def runGGTBuySellJZ(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_GGTBuySellJZ.py")
        pytest.main(["tdx_GGTBuySellJZ.py", "-v", "-s"])

    def runFundRedemption(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_FundRedemption.py")
        pytest.main(["tdx_FundRedemption.py", "-v", "-s"])

    def runETFBuySell(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_ETFBuySell.py")
        pytest.main(["tdx_ETFBuySell.py", "-v", "-s"])

    def runFlashBuySellJZ(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_FlashBuySellJZ.py")
        pytest.main(["tdx_FlashBuySellJZ.py", "-v", "-s"])

    def runNewStock(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_NewStock.py")
        pytest.main(["tdx_NewStock.py", "-v", "-s"])

    def runTreasuryReverse(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_TreasuryReverse.py")
        pytest.main(["tdx_TreasuryReverse.py", "-v", "-s"])

    def runBankTransferSec(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_BankTransferSec.py")
        pytest.main(["tdx_BankTransferSec.py", "-v", "-s"])

    def runNewBuySell(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_NewBuySell.py")
        pytest.main(["tdx_NewBuySell.py", "-v", "-s"])

    def runBondBuySell(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_BondBuySell.py")
        pytest.main(["tdx_BondBuySell.py", "-v", "-s"])


    def runBJSBuySell(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_BJSBuySell.py")
        pytest.main(["tdx_BJSBuySell.py", "-v", "-s"])

    def runGGTVote(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_GGTVote.py")
        pytest.main(["tdx_GGTVote.py", "-v", "-s"])

    def runAftMktBuySell(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        #os.system("pytest tdx_AftMktBuySell.py")
        pytest.main(["tdx_AftMktBuySell.py", "-v", "-s"])

    def runTodayentrust(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        # os.system("pytest tdx_BankTransferSecSR.py")
        pytest.main(["tdx_TodayEntrust.py", "-v", "-s"])

    def runBuySellSR(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        #os.system("pytest tdx_BuySellSR.py")
        pytest.main(["tdx_BuySellSR.py", "-v", "-s"])



    def runNewStockSR(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        #os.system("pytest tdx_NewStockSR.py")
        pytest.main(["tdx_NewStockSR.py", "-v", "-s"])

    def runBankTransferSecSR(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        #os.system("pytest tdx_BankTransferSecSR.py")
        pytest.main(["tdx_BankTransferSecSR.py", "-v", "-s"])

    def runClassicSR(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        #os.system("pytest tdx_BankTransferSecSR.py")
        pytest.main(["tdx_ClassicSRTrade.py", "-v", "-s"])

    def runFlashSR(self):
        os.chdir(ROOT_DIR + "/tdx/rzrq/")
        #os.system("pytest tdx_BankTransferSecSR.py")
        pytest.main(["tdx_FlashBuySellSR.py", "-v", "-s"])

    def runcountfuncid(self):
        os.chdir(ROOT_DIR + "/tdx/jzjy/")
        pytest.main(["tdx_count_funcid.py", "-v", "-s"])



    # def runBJSBuySellSR(self):
    #     os.chdir(ROOT_DIR + "/tdx/rzrq/")
    #     #os.system("pytest tdx_BJSBuySellSR.py")
    #     pytest.main(["tdx_BJSBuySellSR.py", "-v", "-s"])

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
        '''复制集中用例模板'''
        self.filenameJZ.Hide()
        filename = copyexcelfile()
        json_dump(filename)
        self.txtnewJZ = wx.StaticText(self.pnl, label=filename, pos=(265, 69))
        print(filename)

    def initcopyexcelJZjh(self, evt):
        '''复制集中用例简版模板'''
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

    def stop(self,evt):
        # self._stop_event = threading.Event()
        # os.system("D:\GD\gd\dist\gd_runcasetool\gd_runcasetool.exe")
        sys.exit(0)



# 项目根目录
# ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# print(ROOT_DIR)
ROOT_DIR = 'D:/TdxUI/'
#JSON文件目录
JSON_PATH = os.path.join(ROOT_DIR, 'common/')
# 测试用例目录
TEST_CASE_PATH = os.path.join(ROOT_DIR + '/report/')

def copyexcelfile():

    filename = TEST_CASE_PATH + "Tdx用例模板.xlsx"
    print("备份入参文件：",filename)
    todaytime = datetime.datetime.now().strftime('%Y%m%d%H%M')
    newxlsname = 'Tdx测试报告' + '_' + todaytime + '.xlsx'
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
            sheet2.row_dimensions[i+1].height = sheet.row_dimensions[i+1].height
            for j, cell in enumerate(row):
                sheet2.column_dimensions[get_column_letter(j+1)].width = sheet.column_dimensions[get_column_letter(j+1)].width
                sheet2.cell(row=i + 1, column=j + 1, value=cell.value)

                # 设置单元格格式
                source_cell = sheet.cell(i+1, j+1)
                target_cell = sheet2.cell(i+1, j+1)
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

    filename = TEST_CASE_PATH + "Tdx用例模板简化.xlsx"
    print("备份入参文件：",filename)
    todaytime = datetime.datetime.now().strftime('%Y%m%d%H%M')
    newxlsname = 'Tdx测试报告' + '_' + todaytime + '.xlsx'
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
            sheet2.row_dimensions[i+1].height = sheet.row_dimensions[i+1].height
            for j, cell in enumerate(row):
                sheet2.column_dimensions[get_column_letter(j+1)].width = sheet.column_dimensions[get_column_letter(j+1)].width
                sheet2.cell(row=i + 1, column=j + 1, value=cell.value)

                # 设置单元格格式
                source_cell = sheet.cell(i+1, j+1)
                target_cell = sheet2.cell(i+1, j+1)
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
    # jsonFile = open("json_data.json", mode="r")
    with open(JSON_PATH + "json_data.json", "w") as file_object:
        json.dump(data, file_object)
    # jsonFile.close()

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
