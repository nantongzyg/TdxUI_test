# -*- coding: utf-8 -*-
# @Author : dl
"""
tdx 集中交易 UI 函数
"""
from __future__ import unicode_literals
from common.logger import logger
import re
import os
import io
import time
import pytesseract
from PIL import ImageGrab
from PIL import Image
import ddddocr
import datetime
import pandas as pd
import pyautogui
import threading
import pywinauto
import random
from pywinauto import mouse
from pywinauto import keyboard
import uiautomation as uiauto
import autoit
from common.public_funciton import PublicFunc
from config import dateDcit
from config.dateDcit import tdx
from database.DataPrepare import DataPrepare
from config.configInfo import EXPORT_PATH, ROOT_DIR
from config.dateDcit import rules
from config.dateDcit import Automation_rule
from config.dateDcit import Automation_rule_sr
from config.configInfo import EXPORT_PATH, ROOT_DIR

pubfun = PublicFunc()
dataprepare = DataPrepare()


def find_all_buttons(control, name):
    """递归查找所有匹配的按钮"""
    results = []
    for child in control.GetChildren():
        if child.ControlTypeName == 'ButtonControl' and child.Name == name:
            results.append(child)
        results.extend(find_all_buttons(child, name))
    return results


class UIFunction:

    def clear_and_move_to_start(self):
        """清空输入框内容，并将光标移动到最左侧"""

        pywinauto.keyboard.send_keys('^a')
        time.sleep(0.05)
        pywinauto.keyboard.send_keys('{BS}')
        time.sleep(0.05)
        pywinauto.keyboard.send_keys('{HOME}')
        time.sleep(0.05)

    def connecttdx(self):
        """
        连接tdx
        :return:
        """
        pubfun.kill_application('wps.exe')
        pubfun.kill_application('notepad.exe')
        pubfun.kill_application(tdx)
        pubfun.run_application(dateDcit.tdx_path)
        time.sleep(3)
        # 定义全局变量= (title=u"微信", class_name="WeChatMainWndForPC")
        self.tdxlogin = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='#32770',
                                                                     timeout=15)
        self.winlogin = self.tdxlogin.window(title_re='申万宏源金融终端V')
        # self.winlogin = pywinauto.Application(backend='uia').connect(title=u"申万宏源金融终端V12.01", class_name="#32770")
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        self.winautologin = uiauto.PaneControl(searchDepth=1, RegexName='申万宏源金融终端')

    def tdx_login(self, userId):
        """
        登录
        """
        self.back_to_desk()
        self.connecttdx()
        # 登录
        try:
            ret = self.tdx_inputinfo(userId)
            print('ret =', ret)
            # 若登录失败重新登录2次(防止少数一位数失败)
            for j in range(1):
                if ret == 0:
                    # 主页面
                    time.sleep(0.5)
                    self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V',
                                                                            class_name='TdxW_MainFrame_Class',
                                                                            timeout=200)
                    self.win = self.tdx.window(title_re='申万宏源金融终端V')
                    time.sleep(1)
                    for i in range(2):
                        if self.AutoMainWin.PaneControl(ClassName='#32770').Exists(2):
                            # if self.AutoMainWin.PaneControl(Name='提示').Exists(3):
                            # self.AutoMainWin.ButtonControl(Name='确认').Click()
                            if self.AutoMainWin.ButtonControl(Name="确定").Exists(3):
                                self.AutoMainWin.ButtonControl(Name="确定").Click()
                            if self.AutoMainWin.ButtonControl(Name="确认").Exists(1):
                                self.AutoMainWin.ButtonControl(Name="确认").Click()
                            if self.AutoMainWin.PaneControl(AutomationId='463504080').Exists(1):
                                close = self.win.child_window(class_name='Chrome_RenderWidgetHostHWND',
                                                              found_index=0).rectangle()
                                mouse.click(button='left', coords=(close.left + 790, close.top - 20))
                            # 窗口最大化
                            if self.AutoMainWin.PaneControl(AutomationId='3001').Exists(1):
                                self.AutoMainWin.PaneControl(AutomationId="3001").Click()
                            if self.AutoMainWin.ButtonControl(Name='最小化').Exists(1):
                                self.AutoMainWin.ButtonControl(Name='最小化').Click()
                            if self.AutoMainWin.ButtonControl(Name="关闭").Exists(1):
                                self.AutoMainWin.ButtonControl(Name="关闭").Click()
                        else:
                            time.sleep(0.5)

                        print("******登录成功********")
                    break

                else:
                    self.connecttdx()
                    ret = self.tdx_inputinfo(userId)
        except:
            raise Exception('登录失败！')

    def tdx_loginB(self, userId):
        """
        登录
        """
        self.back_to_desk()
        self.connecttdx()
        # 登录
        try:
            ret = self.tdx_inputinfoB(userId)
            print('ret =', ret)
            # 若登录失败重新登录2次(防止少数一位数失败)
            for j in range(1):
                if ret == 0:
                    # 主页面
                    time.sleep(0.5)
                    self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V',
                                                                            class_name='TdxW_MainFrame_Class',
                                                                            timeout=200)
                    self.win = self.tdx.window(title_re='申万宏源金融终端V')
                    time.sleep(1)
                    for i in range(2):
                        if self.AutoMainWin.PaneControl(ClassName='#32770').Exists(2):
                            # if self.AutoMainWin.PaneControl(Name='提示').Exists(3):
                            # self.AutoMainWin.ButtonControl(Name='确认').Click()
                            if self.AutoMainWin.ButtonControl(Name="确定").Exists(3):
                                self.AutoMainWin.ButtonControl(Name="确定").Click()
                            if self.AutoMainWin.ButtonControl(Name="确认").Exists(1):
                                self.AutoMainWin.ButtonControl(Name="确认").Click()
                            if self.AutoMainWin.PaneControl(AutomationId='463504080').Exists(1):
                                close = self.win.child_window(class_name='Chrome_RenderWidgetHostHWND',
                                                              found_index=0).rectangle()
                                mouse.click(button='left', coords=(close.left + 790, close.top - 20))
                            # 窗口最大化
                            if self.AutoMainWin.PaneControl(AutomationId='3001').Exists(1):
                                self.AutoMainWin.PaneControl(AutomationId="3001").Click()
                            if self.AutoMainWin.ButtonControl(Name='最小化').Exists(1):
                                self.AutoMainWin.ButtonControl(Name='最小化').Click()
                            if self.AutoMainWin.ButtonControl(Name="关闭").Exists(1):
                                self.AutoMainWin.ButtonControl(Name="关闭").Click()
                        else:
                            time.sleep(0.5)
                        print("******登录成功********")
                    break

                else:
                    self.connecttdx()
                    ret = self.tdx_inputinfoB(userId)
        except:
            raise Exception('登录失败！')

    def back_to_desk(self):
        pyautogui.FAILSAFE = False
        time.sleep(0.5)
        pyautogui.keyDown('winleft')
        pyautogui.press('d')
        pyautogui.keyUp('winleft')
        time.sleep(1)

    def tdx_inputinfo(self, userId):
        """
        登录页操作
        """
        # 输入用户名
        time.sleep(1)
        inputuser = self.winlogin.child_window(class_name='SafeEdit', found_index=0).rectangle()
        mouse.double_click(button='left', coords=(inputuser.left + 10, inputuser.top + 5))
        pywinauto.keyboard.send_keys('{BS}')
        time.sleep(1.5)
        pyautogui.typewrite(str(userId))
        time.sleep(0.5)
        # 输入密码
        # inputpwd = self.winlogin.child_window(class_name='SafeEdit', found_index=1).rectangle()
        # mouse.double_click(button='left', coords=(inputpwd.left + 10, inputpwd.top + 5))
        pywinauto.keyboard.send_keys('{TAB}')
        pywinauto.keyboard.send_keys('{BS}')
        time.sleep(1.5)
        pyautogui.typewrite("123123")
        time.sleep(0.5)
        # 登录按钮
        uiauto.SendKeys("{Enter}")
        # 判断弹框，存在关闭
        time.sleep(0.5)
        if self.winautologin.ButtonControl(Name='确定').Exists(2):
            time.sleep(0.5)
            self.winautologin.ButtonControl(Name='确定').Click()
            return -1
        # elif pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\yzm.png", confidence='0.9'):
        #     return -1
        else:
            # logger.info("登录成功")
            return 0

    def tdx_inputinfoB(self, userId):
        """
        登录页操作
        """
        # 输入用户名
        time.sleep(1)
        inputuser = self.winlogin.child_window(class_name='SafeEdit', found_index=0).rectangle()
        mouse.double_click(button='left', coords=(inputuser.left + 10, inputuser.top + 5))
        pywinauto.keyboard.send_keys('{BS}')
        time.sleep(1.5)
        pyautogui.typewrite(str(userId))
        time.sleep(0.5)
        # 输入密码
        # inputpwd = self.winlogin.child_window(class_name='SafeEdit', found_index=1).rectangle()
        # mouse.double_click(button='left', coords=(inputpwd.left + 10, inputpwd.top + 5))
        pywinauto.keyboard.send_keys('{TAB}')
        pywinauto.keyboard.send_keys('{BS}')
        time.sleep(1.5)
        pyautogui.typewrite("135246")
        print('mima135246')
        time.sleep(0.5)
        # 登录按钮
        uiauto.SendKeys("{Enter}")
        # 判断弹框，存在关闭
        time.sleep(0.5)
        if self.winautologin.ButtonControl(Name='确定').Exists(2):
            time.sleep(0.5)
            self.winautologin.ButtonControl(Name='确定').Click()
            return -1
        # elif pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\yzm.png", confidence='0.9'):
        #     return -1
        else:
            # logger.info("登录成功")
            return 0

    def tdx_buysell(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        买入
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 点击交易tap
        for i in range(3):
            # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
            jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png")
            pyautogui.click(jytap)
            if self.AutoMainWin.ButtonControl(AutomationId='9019').Exists(1):
                break
        time.sleep(0.5)
        if busniesstype == '担保品':
            # coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
            # pyautogui.click(coll)
            # time.sleep(0.5)
            if bstype == "卖出" or bstype == "卖出撤单":
                monstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
                mouse.click(button='left', coords=(monstypetap.left + 180, monstypetap.top + 10))
        elif busniesstype == '融资':
            # righttap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\right.png", confidence=0.8)
            # pyautogui.click(righttap)
            # time.sleep(0.5)
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\rz.png", confidence=0.8)
            pyautogui.click(coll)
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1120, bstypetap.top - 20))
            # print('----图像识别路径层级-若找不到需调整层级---')
            # coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rz.png")
            # pyautogui.click(coll)
        elif busniesstype == '融券':
            # righttap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\right.png", confidence=0.8)
            # pyautogui.click(righttap)
            # time.sleep(0.5)
            # pyautogui.click(righttap)
            # time.sleep(0.5)
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\rq.png", confidence=0.8)
            pyautogui.click(coll)
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1190, bstypetap.top - 20))
            # coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rq.png")
            # pyautogui.click(coll)
        else:
            # 选择买卖tap-集中
            if bstype == "卖出" or bstype == "卖出撤单":
                bstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
                mouse.click(button='left', coords=(bstypetap.left + 200, bstypetap.top + 5))
        # 输入证券代码
        # inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
        # mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
        time.sleep(1)
        stkcodepos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputstkcode.png",
                                                    confidence='0.8')
        pyautogui.leftClick(stkcodepos)
        pywinauto.keyboard.send_keys('{DEL}')
        time.sleep(0.5)
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(0.5)
        # 京A风险提示弹出框确认按钮
        if self.AutoMainWin.ButtonControl(Name='确 定').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确 定').Click()
        time.sleep(0.5)
        # 选择报价方式AfxWnd42
        dataprepare.select_ordertype(ordertype, market, securityType, bstype)
        # 输入限价委托价格
        if ordertype == "限价委托":
            pywinauto.keyboard.send_keys('{DEL}')
            pyautogui.typewrite(str(price))
        # elif market == '1 'securityType == "科创板" or securityType == "股转京":
        elif market == '1' or securityType == "股转京":
            inputprice = self.win.child_window(class_name='Edit', found_index=3).rectangle()
            mouse.double_click(button='left', coords=(inputprice.right - 15, inputprice.top + 5))
            pywinauto.keyboard.send_keys('{DEL}')
            pyautogui.typewrite(str(price))
        elif ordertype == "盘后定价":
            pywinauto.keyboard.send_keys('{DEL}' * 10)
            pyautogui.typewrite(str(price))
        else:
            print("深圳市价委托不需要输入价格！")
        time.sleep(0.5)
        # 输入数量
        qtypos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputqty.png", confidence=0.99)
        pyautogui.doubleClick(qtypos[0] + 50, qtypos[1])
        time.sleep(0.5)
        pywinauto.keyboard.send_keys('{DEL}')
        pyautogui.typewrite(str(qty))
        time.sleep(1)
        # 获取最大可买/可卖
        maxqtyui = ''
        # maxqtyui = pubfun.get_num_value(self.AutoMainWin.TextControl(AutomationId='9052').Name)
        # print("UI最大可买卖值:",maxqtyui)
        protectprice = self.AutoMainWin.EditControl(AutomationId='40961').GetWindowText()
        print('protectprice:', protectprice)
        # 单击买入按钮
        self.AutoMainWin.ButtonControl(AutomationId='9019').Click()
        # 基金新增弹框确认
        if self.AutoMainWin.PaneControl(Name='提示').Exists(3):
            self.AutoMainWin.ButtonControl(Name='是').Click()
        time.sleep(1)
        # 委托弹出框信息
        resui = self.get_uiorderinfo()
        # print("UI委托信息:", resui)
        # 弹出框确认按钮
        if self.AutoMainWin.ButtonControl(AutomationId='9032').Exists(1):
            self.AutoMainWin.ButtonControl(AutomationId="9032").Click()
        time.sleep(0.5)
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno, maxqtyui, resui, protectprice

    def tdx_buysell_plane_trade_step_size(self, stkcode, ordertype, market, price, qty, bstype, securityType,
                                          busniesstype):

        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists():
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 点击平面交易按钮
        if self.AutoMainWin.PaneControl(AutomationId='1005').Exists():
            self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        if bstype == '买入':
            pyautogui.click(x=20, y=100)
        elif bstype == '卖出':
            pyautogui.click(x=200, y=100)
        elif bstype == '盘后买入' or bstype == "盘后卖出":
            for i in range(0, 6):
                pyautogui.click(x=1420, y=50)
                time.sleep(0.5)
                if i == 5:
                    pyautogui.click(x=1320, y=50)
            self.AutoMainWin.PaneControl(AutomationId='5209').Click()
        step_check = 0
        # 输入证券代码
        time.sleep(1)
        pyautogui.click(x=150, y=150)
        uiauto.SendKeys(stkcode)
        uiauto.SendKeys('{ENTER}')
        # 处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 再次处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 处理多市场代码
        if market == '0':
            if uiauto.ButtonControl(AutomationId='9039').Exists(1):
                uiauto.ButtonControl(AutomationId='9039').Click()
        elif market == '1':
            if uiauto.ButtonControl(AutomationId='9327').Exists(1):
                uiauto.ButtonControl(AutomationId='9327').Click()
        # 减号点击
        more_button = uiauto.ButtonControl(AutomationId="9011")
        less_button = uiauto.ButtonControl(AutomationId="9009")
        more_button.Click()
        more_button.Click()
        v1 = self.get_edit_value_safe()
        if v1 == rules[securityType][1]:
            # 点击第三次
            more_button.Click()
            time.sleep(0.5)
            v2 = self.get_edit_value_safe()
            # 核心数学判断
            if (v2 - v1) == rules[securityType][2]:
                step_check = 1
            else:
                print("步长校验失败")
                return step_check
        else:
            return step_check
        # 点击步长向下件
        less_button.Click()
        v3 = self.get_edit_value_safe()
        if v3 == rules[securityType][1]:
            # 点击，拿第二次
            less_button.Click()
            time.sleep(0.5)
            v4 = self.get_edit_value_safe()
            # 核心数学判断
            if (v3 - v4) == rules[securityType][2]:
                print("校验成功")
                step_check = 1
                return step_check
            else:
                print("校验失败")
                step_check = 0
                return step_check
        else:
            return step_check

    def tdx_buysell_flash_step_size(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        闪电下单买入卖出步长校验
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        errorinfo = ''
        # 点击面板
        self.AutoMainWin.PaneControl(AutomationId='59648').Click()
        # 输入证券代码
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(2)
        uiauto.SendKeys("{Enter}")
        time.sleep(2)
        # 点击闪电买入卖出按钮
        pricepos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sell5.png", confidence='0.8')
        pyautogui.leftClick(pricepos[0], pricepos[1] - 30)
        time.sleep(1)
        if bstype == "买入":
            buytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashbuy1.png", confidence='0.8')
            pyautogui.click(buytap)
        elif bstype == "卖出":
            buytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashsell1.png", confidence='0.8')
            pyautogui.click(buytap)
        else:
            print("交易类型不正确！")
        time.sleep(0.5)
        # 判断步长
        step_check = 0
        # 处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 再次处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 处理多市场代码
        if market == '0':
            if uiauto.ButtonControl(AutomationId='991').Exists(1):
                uiauto.ButtonControl(AutomationId='991').Click()
        elif market == '1':
            if uiauto.ButtonControl(AutomationId='992').Exists(1):
                uiauto.ButtonControl(AutomationId='992').Click()
        # 点击步长向上件获取值
        more_button = uiauto.ButtonControl(AutomationId="MoreButton", foundIndex=2)
        less_button = uiauto.ButtonControl(AutomationId="LessButton", foundIndex=2)
        more_button.Click()
        more_button.Click()
        v1 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
        if v1 == rules[securityType][1]:
            # 点击第三次
            more_button.Click()
            time.sleep(0.5)
            v2 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
            # 核心数学判断
            if (v2 - v1) == rules[securityType][2]:
                step_check = 1
            else:
                print("步长校验失败")
                return step_check
        else:
            return step_check
        # 点击步长向下件
        less_button.Click()
        v3 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
        if v3 == rules[securityType][1]:
            # 点击，拿第二次
            less_button.Click()
            time.sleep(0.5)
            v4 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
            # 核心数学判断
            if (v3 - v4) == rules[securityType][2]:
                print("校验成功")
                step_check = 1
                return step_check
            else:
                print("校验失败")
                step_check = 0
                return step_check
        else:
            return step_check

    def tdx_buysell_sr_static_trade_step_size(self, stkcode, ordertype, market, price, qty, bstype, securityType,
                                              busniesstype):
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists():
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 点击金典交易
        if self.AutoMainWin.PaneControl(AutomationId='3016').Exists():
            self.AutoMainWin.PaneControl(AutomationId='3016').Click()
        # 将窗口放到最大
        if self.AutoMainWin.ButtonControl(Name='最大化').Exists(1):
            self.AutoMainWin.ButtonControl(Name='最大化').Click()
        # 点击担保品、融资、融券
        if busniesstype == '担保品':
            if '买入' in bstype:
                self.AutoMainWin.TreeItemControl(Name='担保品买入').Click()
            elif '卖出' in bstype:
                self.AutoMainWin.TreeItemControl(Name='担保品卖出').Click()
            elif '划转' in bstype:
                self.AutoMainWin.TreeItemControl(Name='担保品划转').Click()
        elif busniesstype == '融资':
            if '买入' in bstype:
                self.AutoMainWin.TreeItemControl(Name='融资买入').Click()
            elif '卖券还款' in bstype:
                self.AutoMainWin.TreeItemControl(Name='卖券还款').Click()
        elif busniesstype == '融券':
            if '卖出' in bstype:
                self.AutoMainWin.TreeItemControl(Name='融券卖出').Click()
            elif '买券还券' in bstype:
                self.AutoMainWin.TreeItemControl(Name='买券还券').Click()
            elif '现券还券' in bstype:
                self.AutoMainWin.TreeItemControl(Name='现券还券').Click()
        elif busniesstype == '信用组合卖出':
            self.AutoMainWin.TreeItemControl(Name='信用组合卖出').Click()
        elif busniesstype == '信用组合买入':
            self.AutoMainWin.TreeItemControl(Name='信用组合买入').Click()
        elif busniesstype == '信用双向自由委托':
            self.AutoMainWin.TreeItemControl(Name='信用双向自由委托').Click()
        else:
            return "业务不满足条件"

        target_pane = self.AutoMainWin.PaneControl(AutomationId='59649')
        step_check = 0
        # 输入证券代码
        target_edit = target_pane.EditControl(AutomationId=Automation_rule[busniesstype][0])
        if target_edit.Exists(1):
            self.clear_and_move_to_start()
            target_edit.SendKeys(stkcode)

        # 处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 再次处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 处理多市场代码
        if market == '0':  # 深圳
            if uiauto.ButtonControl(AutomationId='123').Exists(1):
                uiauto.ButtonControl(AutomationId='123').Click()
        elif market == '1':  # 上海
            if uiauto.ButtonControl(AutomationId='124').Exists(1):
                uiauto.ButtonControl(AutomationId='124').Click()
        # 点击步长向上件获取值
        if '划转' in bstype:
            more_button = uiauto.ButtonControl(AutomationId="MoreButton")
            less_button = uiauto.ButtonControl(AutomationId="LessButton")
        else:
            more_button = uiauto.ButtonControl(AutomationId="MoreButton", foundIndex=2)
            less_button = uiauto.ButtonControl(AutomationId="LessButton", foundIndex=2)
        more_button.Click()
        more_button.Click()
        v1 = int(uiauto.EditControl(AutomationId=Automation_rule[busniesstype][1]).GetValuePattern().Value)
        if v1 == rules[securityType][1]:
            # 点击第三次
            more_button.Click()
            time.sleep(0.5)
            v2 = int(uiauto.EditControl(AutomationId=Automation_rule[busniesstype][1]).GetValuePattern().Value)
            # 核心数学判断
            if (v2 - v1) == rules[securityType][2]:
                step_check = 1
            else:
                print("步长校验失败")
                return step_check
        else:
            return step_check
        # 点击步长向下件
        less_button.Click()
        v3 = int(uiauto.EditControl(AutomationId=Automation_rule[busniesstype][1]).GetValuePattern().Value)
        if v3 == rules[securityType][1]:
            # 点击，拿第二次
            less_button.Click()
            time.sleep(0.5)
            v4 = int(uiauto.EditControl(AutomationId=Automation_rule[busniesstype][1]).GetValuePattern().Value)
            # 核心数学判断
            if (v3 - v4) == rules[securityType][2]:
                print("校验成功")
                step_check = 1
                return step_check
            else:
                print("校验失败")
                step_check = 0
                return step_check
        else:
            return step_check

    def tdx_buysell_sr_plane_trade_step_size(self, stkcode, ordertype, market, price, qty, bstype, securityType,
                                             busniesstype):
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists():
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 点击金典交易
        if self.AutoMainWin.PaneControl(AutomationId='1005').Exists():
            self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        # 点击担保品、融资、融券
        if busniesstype == '担保品':
            pyautogui.click(x=1120, y=50)
            if '买入' in bstype:
                pyautogui.click(x=20, y=100)
            elif '卖出' in bstype:
                pyautogui.click(x=200, y=100)
        elif busniesstype == '融资':
            pyautogui.click(x=1220, y=50)
            if '买入' in bstype:
                pyautogui.click(x=20, y=100)
            elif '卖券还款' in bstype:
                pyautogui.click(x=200, y=100)
        elif busniesstype == '融券':
            pyautogui.click(x=1320, y=50)
            if '卖出' in bstype:
                pyautogui.click(x=20, y=100)
            elif '买券还券' in bstype:
                pyautogui.click(x=200, y=100)
            elif '现券还券' in bstype:
                pyautogui.click(x=200, y=100)
                time.sleep(1)
                pyautogui.click(x=200, y=150)
        step_check = 0
        # 输入证券代码
        time.sleep(1)
        pyautogui.click(x=150, y=150)
        uiauto.SendKeys(stkcode)
        uiauto.SendKeys('{ENTER}')
        # 处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 再次处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 处理多市场代码
        if market == '0':
            if uiauto.ButtonControl(AutomationId='9039').Exists(1):
                uiauto.ButtonControl(AutomationId='9039').Click()
        elif market == '1':
            if uiauto.ButtonControl(AutomationId='9327').Exists(1):
                uiauto.ButtonControl(AutomationId='9327').Click()
        # 减号点击
        more_button = uiauto.ButtonControl(AutomationId="9011")
        less_button = uiauto.ButtonControl(AutomationId="9009")
        more_button.Click()
        more_button.Click()
        v1 = self.get_edit_value_safe()
        if v1 == rules[securityType][1]:
            # 点击第三次
            more_button.Click()
            time.sleep(0.5)
            v2 = self.get_edit_value_safe()
            # 核心数学判断
            if (v2 - v1) == rules[securityType][2]:
                step_check = 1
            else:
                print("步长校验失败")
                return step_check
        else:
            return step_check
        # 点击步长向下件
        less_button.Click()
        v3 = self.get_edit_value_safe()
        if v3 == rules[securityType][1]:
            # 点击，拿第二次
            less_button.Click()
            time.sleep(0.5)
            v4 = self.get_edit_value_safe()
            # 核心数学判断
            if (v3 - v4) == rules[securityType][2]:
                print("校验成功")
                step_check = 1
                return step_check
            else:
                print("校验失败")
                step_check = 0
                return step_check
        else:
            return step_check

    def tdx_buysell_sr_flash_step_size(self, stkcode, ordertype, market, price, qty, bstype, securityType,
                                       busniesstype):
        """
        闪电下单买入卖出步长校验
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 点击面板
        self.AutoMainWin.PaneControl(AutomationId='59648').Click()
        # 输入证券代码
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(1)
        # btn_map = {
        #     '担保品': {
        #         '买入': '买入',
        #         '卖出': '卖出',
        #     },
        #     '融资': {
        #         '买入': '融买',
        #         '卖券还款': '卖还',
        #     },
        #     '融券': {
        #         '卖出': '融卖',
        #         '买券还券': '买还',
        #     },
        # }
        #
        # btn_ctrl = self.AutoMainWin.ButtonControl(Name=btn_map[busniesstype][bstype])
        # if btn_ctrl.Exists(3):
        #     btn_ctrl.Click()
        #     time.sleep(0.5)
        # else:
        #
        #     print('未获取到闪电买卖按钮')
        btn_map = {
            ('担保品', '买入'): ('5091', 0, None),
            ('担保品', '卖出'): ('5111', 1, None),
            ('融资', '买入'): ('5191', 2, None),
            ('融券', '卖出'): ('5204', 3, None),
            ('融资', '卖券还款'): ('5251', 4, 1),
            ('融券', '买券还券'): ('5230', 4, 0),
        }
        btn_cfg = btn_map.get((busniesstype, bstype))
        if not btn_cfg:
            raise Exception(f"业务类型[{busniesstype}]+交易类型[{bstype}]无对应下单按钮")
        direct_id, menu_index, sub_index = btn_cfg

        # 形态A：定位固定id的买入
        btn_ctrl = self.AutoMainWin.ButtonControl(AutomationId=direct_id)
        if btn_ctrl.Exists(1):
            btn_ctrl.Click()
            time.sleep(0.5)
        else:
            # 形态B：右键五档 → 上下文菜单按位置索引点击（0=买入 1=卖出 2=融买 3=融卖 4=还款/还券父行，子菜单0=卖还 1=买还）
            menu = self._open_flash_context_menu_sr()
            items = [c for c in menu.GetChildren() if c.ControlTypeName == 'MenuItemControl']
            if menu_index == 4:
                # 还款/还券在二级子菜单：悬停父行(索引4)展开子菜单再点
                prect = items[4].BoundingRectangle
                mouse.move(coords=((prect.left + prect.right) // 2, (prect.top + prect.bottom) // 2))
                time.sleep(1)
                submenu = self._find_flash_submenu_sr(menu)
                sub_items = [c for c in submenu.GetChildren() if c.ControlTypeName == 'MenuItemControl']
                sub_items[sub_index].Click()
            else:
                items[menu_index].Click()
            time.sleep(0.5)
        # 判断步长
        step_check = 0
        # 点击步长向上件获取值
        more_button = uiauto.ButtonControl(AutomationId="MoreButton", foundIndex=2)
        less_button = uiauto.ButtonControl(AutomationId="LessButton", foundIndex=2)
        more_button.Click()
        more_button.Click()
        v1 = int(uiauto.EditControl(AutomationId=Automation_rule_sr[busniesstype][1]).GetValuePattern().Value)
        if v1 == rules[securityType][1]:
            # 点击第三次
            more_button.Click()
            time.sleep(0.5)
            v2 = int(uiauto.EditControl(AutomationId=Automation_rule_sr[busniesstype][1]).GetValuePattern().Value)
            # 核心数学判断
            if (v2 - v1) == rules[securityType][2]:
                step_check = 1
            else:
                print("步长校验失败")
                return step_check
        else:
            return step_check
        # 点击步长向下件
        less_button.Click()
        v3 = int(uiauto.EditControl(AutomationId=Automation_rule_sr[busniesstype][1]).GetValuePattern().Value)
        if v3 == rules[securityType][1]:
            # 点击，拿第二次
            less_button.Click()
            time.sleep(0.5)
            v4 = int(uiauto.EditControl(AutomationId=Automation_rule_sr[busniesstype][1]).GetValuePattern().Value)
            # 核心数学判断
            if (v3 - v4) == rules[securityType][2]:
                print("校验成功")
                step_check = 1
                return step_check
            else:
                print("校验失败")
                step_check = 0
                return step_check
        else:
            return step_check

    def tdx_buysell_static_trade_step_size(self, stkcode, ordertype, market, price, qty, bstype, securityType,
                                           busniesstype):
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists():
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 点击金典交易
        if self.AutoMainWin.PaneControl(AutomationId='3016').Exists():
            self.AutoMainWin.PaneControl(AutomationId='3016').Click()
        # 点击一下查询
        if self.AutoMainWin.TreeItemControl(Name='查询').Exists(1):
            self.AutoMainWin.TreeItemControl(Name='查询').Click()
        # 将窗口放到最大
        if self.AutoMainWin.ButtonControl(Name='最大化').Exists(1):
            self.AutoMainWin.ButtonControl(Name='最大化').Click()
        #  判断如果是买入就点击买入
        if bstype == '对买对卖':
            self.AutoMainWin.TreeItemControl(Name='特色委托').Click()
            self.AutoMainWin.TreeItemControl(Name='对买对卖').Click()
        elif bstype == '买入':
            self.AutoMainWin.ButtonControl(Name='买入').Click()
        elif bstype == '市价买入':
            self.AutoMainWin.TreeItemControl(Name='市价委托').Click()
            self.AutoMainWin.TreeItemControl(Name='市价买入').Click()
        elif bstype == '盘后买入':
            self.AutoMainWin.ButtonControl(Name='盘后买入').Click()
        elif bstype == '市价卖出':
            self.AutoMainWin.TreeItemControl(Name='市价委托').Click()
            self.AutoMainWin.TreeItemControl(Name='市价卖出').Click()
        elif bstype == '盘后卖出':
            self.AutoMainWin.ButtonControl(Name='盘后卖出').Click()
        elif bstype == '卖出':
            self.AutoMainWin.ButtonControl(Name='卖出').Click()
        # 判断是否进入下单主页，否则直接返回
        target_pane = self.AutoMainWin.PaneControl(AutomationId='59649')
        step_check = 0
        # 输入证券代码
        target_edit = target_pane.PaneControl(AutomationId="12005")
        if '对买对卖' in bstype:
            target_edit = target_pane.EditControl(AutomationId="12005")
        if target_edit.Exists(3):
            self.clear_and_move_to_start()
            target_edit.SendKeys(stkcode)

        # 处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 再次处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 处理多市场代码
        if market == '0':
            if uiauto.ButtonControl(AutomationId='991').Exists(1):
                uiauto.ButtonControl(AutomationId='991').Click()
        elif market == '1':
            if uiauto.ButtonControl(AutomationId='992').Exists(1):
                uiauto.ButtonControl(AutomationId='992').Click()
        # 点击步长向上件获取值
        more_button = uiauto.ButtonControl(AutomationId="MoreButton", foundIndex=2)
        less_button = uiauto.ButtonControl(AutomationId="LessButton", foundIndex=2)
        more_button.Click()
        more_button.Click()
        v1 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
        if v1 == rules[securityType][1]:
            # 点击第三次
            more_button.Click()
            time.sleep(0.5)
            v2 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
            # 核心数学判断
            if (v2 - v1) == rules[securityType][2]:
                step_check = 1
            else:
                print("步长校验失败")
                return step_check
        else:
            return step_check
        # 点击步长向下件
        less_button.Click()
        v3 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
        if v3 == rules[securityType][1]:
            # 点击，拿第二次
            less_button.Click()
            time.sleep(0.5)
            v4 = int(uiauto.EditControl(AutomationId="12007").GetValuePattern().Value)
            # 核心数学判断
            if (v3 - v4) == rules[securityType][2]:
                print("校验成功")
                step_check = 1
                return step_check
            else:
                print("校验失败")
                step_check = 0
                return step_check
        else:
            return step_check

    def tdx_buysell_static(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        买入
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 点击金典交易
        if self.AutoMainWin.PaneControl(AutomationId='3016').Exists(1):
            self.AutoMainWin.PaneControl(AutomationId='3016').Click()
        # 点击一下查询
        if self.AutoMainWin.TreeItemControl(Name='查询').Exists(1):
            self.AutoMainWin.TreeItemControl(Name='查询').Click()
        # 将窗口放到最大
        if self.AutoMainWin.ButtonControl(Name='最大化').Exists(1):
            self.AutoMainWin.ButtonControl(Name='最大化').Click()
        # 点击特色委托
        if self.AutoMainWin.TreeItemControl(Name='特色委托').Exists(1):
            self.AutoMainWin.TreeItemControl(Name='特色委托').Click()
        # 点击对买对卖
        if self.AutoMainWin.TreeItemControl(Name='对买对卖').Exists(1):
            self.AutoMainWin.TreeItemControl(Name='对买对卖').Click()

        # 判断交易类型是对卖对买就执行，否则直接返回
        target_pane = self.AutoMainWin.PaneControl(AutomationId='59649')
        # ********填写买参数*********
        # 输入证券代码
        target_edit = target_pane.EditControl(AutomationId='12005')
        if target_edit.Exists(2):
            self.clear_and_move_to_start()
            target_edit.SendKeys(stkcode)
        # 处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 再次处理风险警示
        if uiauto.ButtonControl(AutomationId='7015').Exists(1):
            uiauto.ButtonControl(AutomationId='7015').Click()
        # 处理多市场代码
        if market == '0':
            if uiauto.ButtonControl(AutomationId='991').Exists(1):
                uiauto.ButtonControl(AutomationId='991').Click()
        elif market == '1':
            if uiauto.ButtonControl(AutomationId='992').Exists(1):
                uiauto.ButtonControl(AutomationId='992').Click()

        Market_automationId = {
            '0': ['1129', '1138'],
            '1': ['1133', '1142'],
            '2': ['1129', '1138'],
            'B': ['1133', '1142'],
            '3': ['1133', '1142'],
            '4': ['1129', '1138'],
            '6': ['1133', '1142'],
            '7': ['1129', '1138'],
        }
        # 选择报价方式
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源')
        if '债' not in securityType and market != '7':
            combo = self.AutoMainWin.ComboBoxControl(AutomationId=Market_automationId[market][0])
            if combo.Exists(2):
                # 直接尝试按名1653030106 123123
                # 选择
                combo.Click()
            if '五档即时成交剩余撤销' in  ordertype and market  in ('0','3'):
                target = uiauto.ListItemControl(foundIndex=5, searchDepth=0xFFFFFFFF)
            else:
                target = uiauto.ListItemControl(Name=ordertype, searchDepth=0xFFFFFFFF)
            target.Click()
            # 选择卖的报价方式 后选择买的价格会跳转成新的值
            combo = self.AutoMainWin.ComboBoxControl(AutomationId=Market_automationId[market][1])
            if combo.Exists(2):
                # 直接尝试按名称选择
                combo.Click()
            if '五档即时成交剩余撤销' in ordertype and market=='0':
                target = uiauto.ListItemControl(foundIndex=5, searchDepth=0xFFFFFFFF)
            else:
                target = uiauto.ListItemControl(Name=ordertype, searchDepth=0xFFFFFFFF)
            target.Click()
        # 输入数量
        target_qty = target_pane.EditControl(AutomationId='12007')
        if target_qty.Exists(2):
            target_qty.SendKeys(qty)
            time.sleep(1)
        # 输入数量
        target_qty = target_pane.EditControl(AutomationId='3030')
        if target_qty.Exists(2):
            target_qty.Click()
            target_qty.SendKeys(qty)
            time.sleep(1)
        if not (market == '0' and '限价' not in ordertype):
            # 输入价格
            target_price = target_pane.EditControl(AutomationId='12006')
            target_price.SendKeys(str(price))
            time.sleep(2)
            # 输入价格
            target_price = target_pane.EditControl(AutomationId='12039')
            target_price.SendKeys(str(price))
        if bstype == '对买对卖':
            # 点击同时买卖
            self.AutoMainWin.ButtonControl(AutomationId='9032', Name='同时买卖').Click()
        elif bstype == '买入' or bstype == '买入撤单' or bstype == '买入撤单相同的代码':
            self.AutoMainWin.ButtonControl(AutomationId='2010', Name='买入确认').Click()
        elif bstype == '卖出' or bstype == '卖出撤单' or bstype == '买入撤单相同的代码':
            self.AutoMainWin.ButtonControl(AutomationId='3032', Name='卖出确认').Click()
        time.sleep(0.5)
        maxqtyui = resui = ''
        # 二次弹框校验
        expected = {
            '操作类别': bstype,
            '股票代码': stkcode,
            '委托价格': price,
            '委托数量': qty,
            '委托方式': ordertype,
        }

        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('交易确认') == 0:
            return '无行情' '' ''
        text = autoit.win_get_text('交易确认',buf_size=512)
        lines = text.split('\n')
        actual_list = []
        for line in lines:
            # 遇到操作类别，说明新的一笔交易开始，往列表里添加一个新字典
            if '操作类别' in line:
                actual_list.append({'操作类别': line.split(':')[1].strip()})
            # 后面的字段，统一塞进列表里的最后一个字典里
            if '股票代码' in line:
                actual_list[-1]['股票代码'] = line.split(':')[1].split()[0]
            if '委托价格' in line or '保护限价' in line:
                actual_list[-1]['委托价格'] = line.split(':')[1].strip()
            if '委托数量' in line:
                actual_list[-1]['委托数量'] = line.split(':')[1].replace('股', '').replace('张', '').strip()
            if '委托方式' in line:
                actual_list[-1]['委托方式'] = line.split(':')[1].strip()

        # 提取完之后，直接解包给两个字典
        # 如果有2笔，刚好分开；如果只有1笔，actual_2 给个空字典防报错
        actual_1 = actual_list[0] if len(actual_list) > 0 else {}
        actual_2 = actual_list[1] if len(actual_list) > 1 else {}

        # 1. 先判断两个是否同时存在且相等
        if actual_1 and actual_2:
            # 拷贝一份，把“操作类别”删掉
            dict1 = actual_1.copy()
            dict2 = actual_2.copy()
            dict1.pop('操作类别', None)
            dict2.pop('操作类别', None)
            if dict1 == dict2:
                print("检测到两笔交易数据一致，取第一笔进行后续校验")
                actual = actual_1  # 取第一个
                expected['操作类别'] = actual['操作类别']
            else:
                print("异常：存在两笔交易，但数据不一致！")
                for key in dict1:
                    val1 = dict1.get(key)
                    val2 = dict2.get(key)
                    if val1 != val2:
                        print(f"  -> {key}对不上：第一笔是 '{val1}'，第二笔是 '{val2}'")
                autoit.send("{ESC}")
                return '弹框买卖参数异常', maxqtyui, resui  # 直接退出，不再往下比

        # 2. 如果只有一笔（或者因为上面相等被赋值为 actual_1）
        else:
            actual = actual_1 if actual_1 else actual_2
            print("检测到单笔交易，直接进行校验")
        try:
            # 用 assert 逐项校验，断言失败会抛出带有提示信息的异常
            for key in expected:
                is_cancel = any('撤单' in str(value) for value in expected.values())
                if is_cancel:
                    print("检测到撤单操作，跳过所有校验")
                    continue
                if key == '委托价格' and market == '0' and '限价' not in actual['委托方式']:
                    print("深市非限价委托，跳过价格校验")
                    continue
                else:
                    if key == '委托价格':
                        expected[key] = float(str(expected[key]).strip())
                        actual[key] = float(str(actual[key]).strip())
                    assert str(expected[key])[:10] == str(actual[key])[:10], f"{key}不匹配！期望: {expected[key]}，实际: {actual[key]}"
            print("全部校验通过")
            uiauto.SendKeys('{ENTER}')
        except AssertionError as e:
            # 捕获断言异常，打印具体哪个字段不对，并执行取消操作
            print(f"校验失败：{e}")
            autoit.send("{ESC}")
            return f'{e}', maxqtyui, resui
        # 获取委托编号
        sno = self.setPromptSnoStatic(bstype)
        self.click_if_exists(automation_id='7015', required=False)
        if sno != '无行情':
            if '撤单' in bstype:
                self.bs_cancel_static(bstype)
        return sno, maxqtyui, resui

    def tdx_buysell_qqb(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        买入
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'D:\QlOption\QLMain.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源期权宝')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源期权宝')

        # 点击股票选项 开始现货下单操作
        if self.AutoMainWin.ButtonControl(AutomationId='2305').Exists(0.5):
            self.AutoMainWin.ButtonControl(AutomationId='2305').Click()
        time.sleep(0.5)

        # 根据bstype类型进行点击交易类型
        if bstype == '买入':
            self.AutoMainWin.ButtonControl(AutomationId='3001').Click()
        elif bstype == '卖出':
            self.AutoMainWin.ButtonControl(AutomationId='3002').Click()
        elif bstype == "撤单":
            self.AutoMainWin.ButtonControl(AutomationId='3003').Click()

        target_pane = self.AutoMainWin.PaneControl(AutomationId='8657752')
        # 输入证券代码
        target_edit = target_pane.EditControl(AutomationId='1129')
        if target_edit.Exists(2):
            self.clear_and_move_to_start()
            target_edit.GetValuePattern().SetValue(stkcode)
        # dataprepare.select_ordertype(ordertype, market,securityType,bstype)
        # 输入报价方式ordertype 限价-市价
        target_edit = target_pane.ComboBoxControl(AutomationId='5000')
        if target_edit.Exists(2):
            if ordertype != "限价委托":
                target_edit.GetValuePattern().SetValue(bstype)
        else:
            target_edit.GetValuePattern().SetValue(ordertype)
            # 是限价委托就输入价格
            target_edit = target_pane.EditControl(AutomationId='1131')
            if target_edit.Exists(2):
                target_edit.GetValuePattern().SetValue(str(price))
                time.sleep(0.5)
        # 输入数量
        target_qty = target_pane.EditControl(AutomationId='5009')
        if target_qty.Exists(2):
            target_qty.GetValuePattern().SetValue(qty)
            time.sleep(1)
        # 获取最大可买/可卖
        maxqtyui = ''
        # 单击对应业务的按钮
        if bstype == "买入":
            self.AutoMainWin.ButtonControl(AutomationId='1152').Click()
        else:
            # to do
            pass
        # 委托弹出框信息
        resui = self.get_uiorderinfo()
        # print("UI委托信息:", resui)
        # 弹出框确认按钮
        uiauto.SendKeys('{ENTER}')
        time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSnoQqb(bstype)
        uiauto.SendKeys('{ENTER}')
        return sno, maxqtyui, resui

    def tdx_flashbuysell(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        闪电下单买入卖出
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        resui = ''
        # 点击面板
        self.AutoMainWin.PaneControl(AutomationId='59648').Click()
        # 输入证券代码
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(2)
        uiauto.SendKeys("{Enter}")
        time.sleep(2)
        # 点击闪电买入卖出按钮
        pricepos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sell5.png", confidence='0.8')
        pyautogui.leftClick(pricepos[0], pricepos[1] - 30)
        time.sleep(1)
        if bstype == "买入":
            # self.AutoMainWin.ButtonControl(Name='闪电买入').Click()
            buytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashbuy1.png", confidence='0.8')
            pyautogui.click(buytap)
            # if buytap:
            #     pyautogui.click(buytap)
            # else:
            #     buytapicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashbuyicon.png", confidence=0.8)
            #     if buytapicon:
            #         pyautogui.click(buytapicon[0] + 35,buytapicon[1])
            #         time.sleep(0.5)
            #         buytapbtn = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashbuy1.png", confidence=0.8)
            #         pyautogui.click(buytapbtn)
            #     else:
            #         errorinfo = stkcode + '无行情'
            # pyautogui.click(buytap)
            # pyautogui.rightClick()
            # buytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashbuyright.png", confidence =0.8)
            # pyautogui.click(buytap)
            # self.AutoMainWin.MenuItemControl(AutomationId='5091').Click()
        elif bstype == "卖出":
            buytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashsell1.png", confidence='0.8')
            pyautogui.click(buytap)
        else:
            print("交易类型不正确！")
        # 选择报价方式
        if ordertype != '限价委托':
            self.AutoMainWin.ComboBoxControl(Name='报价方式').Click()
        # if ordertype == '限价委托':
        # self.AutoMainWin.ListItemControl(Name='限价委托').Click()
        # print('限价委托不点')
        if ordertype == '五档即成剩撤':
            if securityType == '创业板':
                self.AutoMainWin.ListItemControl(Name='五档即时成交剩余撤销委托').Click()
            else:
                self.AutoMainWin.ListItemControl(Name='五档即成剩撤').Click()
        elif ordertype == '五档即成转限价':
            self.AutoMainWin.ListItemControl(Name='五档即成转限价').Click()
        elif ordertype == '对方最优价格':
            if securityType == '创业板':
                self.AutoMainWin.ListItemControl(Name='对手方最优价格委托').Click()
            else:
                self.AutoMainWin.ListItemControl(Name='对方最优价格').Click()
        elif ordertype == '本方最优价格':
            if securityType == '创业板':
                self.AutoMainWin.ListItemControl(Name='本方最优价格委托').Click()
            else:
                self.AutoMainWin.ListItemControl(Name='本方最优价格').Click()
        elif ordertype == '即时成交剩余撤销':
            time.sleep(0.5)
            if securityType == '创业板':
                self.AutoMainWin.ListItemControl(Name='即时成交剩余撤销委托').Click()
            else:
                self.AutoMainWin.ListItemControl(Name='即时成交剩余撤销').Click()
        elif ordertype == '即时成交剩撤':
            time.sleep(0.5)
            if securityType == '创业板':
                self.AutoMainWin.ListItemControl(Name='即时成交剩余撤销委托').Click()
            else:
                self.AutoMainWin.ListItemControl(Name='即时成交剩余撤销').Click()

        elif ordertype == '全额成交或撤销':
            if securityType == '创业板':
                self.AutoMainWin.ListItemControl(Name='全额成交或撤销委托').Click()
            else:
                self.AutoMainWin.ListItemControl(Name='全额成交或撤销').Click()
            time.sleep(0.5)
        if securityType == "科创板" or ordertype == '限价委托':
            self.AutoMainWin.EditControl(AutomationId='12006').DoubleClick()
            pywinauto.keyboard.send_keys('{DEL}')
            uiauto.SendKeys(str(price))
            time.sleep(0.5)
        # 输入数量
        self.AutoMainWin.EditControl(AutomationId='12007').DoubleClick()
        uiauto.SendKeys(str(qty))
        time.sleep(0.5)
        # 单击买入按钮
        self.AutoMainWin.ButtonControl(AutomationId='1').Click()
        # 委托弹出框信息
        resui = self.get_uiorderinfoflash()
        # 弹出框确认按钮
        if self.AutoMainWin.ButtonControl(AutomationId='9032').Exists(1):
            self.AutoMainWin.ButtonControl(AutomationId="9032").Click()
        time.sleep(0.5)
        self.AutoMainWin.ButtonControl(AutomationId='7015').Click()
        time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno, resui

    def setPromptSnoStatic(self, bstype):
        """
        取委托号
        :return: sno
        """
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('提示'):
            prompt = autoit.win_get_text('提示')
            if '合同号是' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("合同号是")[1]
                print("<委托编号:", sno, '>')
                if bstype == '对买对卖':
                    sno_s = autoit.win_get_text('提示').split('\n')[6].split("合同号是")[1]
                    print("**************数据字典end*****************")
                    print(sno_s)
                    print("**************数据字典end*****************")
                    data = [sno, sno_s]
                    # 方案一：转成字符串（比如用逗号连接），并去掉回车符
                    cell_value = ', '.join(item.strip() for item in data)
                    return cell_value
                return sno
            else:
                sno = autoit.win_get_text('提示').split('\n')[5]
                return sno
        else:
            sno = '订单未录入系统，下单参数错误'
            return sno

    def setPromptSnoQqb(self, busniesstype):
        """
        取委托号
        :return: sno
        """
        # 先把弹框截图，再截图数字再用ddddocr.DdddOcr(show_ad=False).classification

        text_ctrl = uiauto.WindowControl(Name=busniesstype).TextControl(searchDepth=10)

        if text_ctrl.Exists(1):
            # 2. 自动获取这行字的坐标
            print(' iam coming ')
            rect = text_ctrl.BoundingRectangle
            print(' iam coming ')
            # 3. 只要这句话最右边的 30% 区域（避开左边中文）
            width = rect.right - rect.left
            crop_box = (
                rect.left + int(width * 0.70),  # 从70%开始切
                rect.top,
                rect.right,
                rect.bottom
            )

            # 4. 截图并存下来
            img = ImageGrab.grab(bbox=crop_box)
            img.save('save_number.png')

        # 3. 截图并保存（你可以打开看看是不是只有数字）
        img = ImageGrab.grab(bbox=crop_box)
        img.save('save_number.png')
        buf = io.BytesIO()
        img.save(buf, format='PNG')
        res = ddddocr.DdddOcr(show_ad=False).classification(buf.getvalue())

        print("最终数字:", re.sub(r'\D', '', res))

        return res

    def setPromptSnoOpt(self, bstype):
        """
        取委托号
        :return: sno
        """
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists(bstype):
            print(333333)
            prompt = autoit.win_get_text("买入")
            print('1111:', prompt)
            if '委托合同号为:' in prompt:  # 返回正确信息
                print(222222)
                sno = autoit.win_get_text('买入').split('\n')[4].split("委托合同号为:")[1]
                print("<委托合同号为:", sno, '>')
                print("**************数据字典end*****************")
            else:
                sno = ''
        return sno

    def setPromptSno(self):
        """
        取委托号
        :return: sno
        """
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('提示'):
            prompt = autoit.win_get_text('提示')
            # print('1111:',prompt)
            if '委托编号:' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("委托编号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '流水号' in prompt:
                sno = autoit.win_get_text('提示').split('\n')[4].split("流水号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '委托编号' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("委托编号")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '合同号是' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("合同号是")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '您的申请' in prompt or '已发送申购委托' in prompt:  # 返回正确信息
                sno1 = autoit.win_get_text('提示')
                sno = str(sno1.split("Button3")[1]).replace('\n', '').replace('\r', '')
                print("<新股新债信息：", sno, '>')
                print("**************数据字典end*****************")
            else:
                sno = ''
                print("<委托失败提示信息：", prompt, '>')
        elif autoit.win_exists(''):
            prompt = autoit.win_get_text('')
            print('2222:', prompt)
            if '委托编号:' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("委托编号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '流水号' in prompt:
                sno = autoit.win_get_text('').split('\n')[4].split("流水号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '委托编号为' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("委托编号为")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '委托编号' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("委托编号")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '合同号是' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("合同号是")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '您的申请' in prompt or '已发送申购委托' in prompt:  # 返回正确信息
                sno1 = autoit.win_get_text('')
                sno = str(sno1.split("Button3")[1]).replace('\n', '').replace('\r', '')
                print("<新股新债信息：", sno, '>')
                print("**************数据字典end*****************")
            else:
                sno = ''
                print("<委托失败提示信息：", prompt, '>')
        else:
            sno = ''
        return sno

    def setPromptSnodz(self):
        """
        取委托号
        :return: sno
        """
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('提示'):
            prompt = autoit.win_get_text('提示')

            if '委托编号:' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("委托编号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '流水号' in prompt:
                sno = autoit.win_get_text('提示').split('\n')[4].split("流水号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '委托编号' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("委托编号")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '合同号是' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('提示').split('\n')[4].split("合同号是")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '您的申请' in prompt or '已发送申购委托' in prompt:  # 返回正确信息
                sno1 = autoit.win_get_text('提示')
                sno = str(sno1.split("Button3")[1]).replace('\n', '').replace('\r', '')
                print("<新股新债信息：", sno, '>')
                print("**************数据字典end*****************")
            else:
                sno = ''
                print("<委托失败提示信息：", prompt, '>')
        elif autoit.win_exists(''):
            prompt = autoit.win_get_text('')

            if '委托编号:' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("委托编号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '流水号' in prompt:
                sno = autoit.win_get_text('').split('\n')[4].split("流水号:")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '委托编号为' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("委托编号为")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '委托编号' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("委托编号")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '合同号是' in prompt:  # 返回正确信息
                sno = autoit.win_get_text('').split('\n')[4].split("合同号是")[1]
                print("<委托编号:", sno, '>')
                print("**************数据字典end*****************")
            elif '您的申请' in prompt or '已发送申购委托' in prompt:  # 返回正确信息
                sno1 = autoit.win_get_text('')
                sno = str(sno1.split("Button3")[1]).replace('\n', '').replace('\r', '')
                print("<新股新债信息：", sno, '>')
                print("**************数据字典end*****************")
            else:
                sno = ''
                print("<委托失败提示信息：", prompt, '>')
        else:
            sno = ''
        return sno, prompt

    def tdx_todayorder(self, busniesstype):
        """
        当日委托
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        time.sleep(0.5)
        # if busniesstype == "担保品":
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
        #     pyautogui.click(coll)
        #     time.sleep(0.5)
        # if busniesstype == '融资':
        #     coll = pyautogui.locateCenterOnScreen(r"..\resource\screenpic\coll.png")
        #     pyautogui.click(coll)
        # elif busniesstype == '融券':
        #     coll = pyautogui.locateCenterOnScreen(r"..\resource\screenpic\coll.png")
        #     pyautogui.click(coll)
        #     time.sleep(0.5)
        # coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rq.png")
        # pyautogui.click(coll)
        # 区分不同位置当日委托
        if busniesstype == '担保品':
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 980, bstypetap.top - 20))
            coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
            pyautogui.click(coll)
            time.sleep(2)
            pmdrwt = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\pmdrwt.png", confidence='0.8')
            pyautogui.click(pmdrwt)
            # todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            # mouse.click(button='left', coords=(todayord.left + 160, todayord.top + 5))
        elif busniesstype == '融资':
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1050, bstypetap.top - 20))
            coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
            pyautogui.click(coll)
            time.sleep(2)
            pmdrwt = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\pmdrwt.png", confidence='0.8')
            pyautogui.click(pmdrwt)
            # todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            # mouse.click(button='left', coords=(todayord.left + 450, todayord.top + 5))
        elif busniesstype == '融券':
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1120, bstypetap.top - 20))
            coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
            pyautogui.click(coll)
            time.sleep(2)
            # todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            pmdrwt = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\pmdrwt.png", confidence='0.8')
            pyautogui.click(pmdrwt)
            # mouse.click(button='left', coords=(todayord.left + 450, todayord.top + 5))
        else:
            # 从买入页面进
            bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            mouse.click(button='left', coords=(bstypetap.left + 15, bstypetap.top - 15))
            # 选择当日委托tap(持仓左移)
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(todayord.left + 160, todayord.top + 5))
        # 单击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5204').Click()
        # 选择txt格式保存
        cbo = self.AutoMainWin.ComboBoxControl(AutomationId='1136')
        self.AutoMainWin.Click(cbo.BoundingRectangle.xcenter() + 60, cbo.BoundingRectangle.ycenter())
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        # time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(1):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()

    def read_txt_entrust(self, sno):
        """
        获取excel-UI当日委托数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日委托' + '.txt'
        print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[1] == sno:
                resp['委托时间'] = row_value[0].replace(':', '')
                resp['委托编号'] = row_value[1]
                resp["申报合同序号"] = row_value[2]
                resp["证券代码"] = row_value[3]
                resp["证券名称"] = str(row_value[4]).replace(' ', '')
                resp["买卖标志"] = str(row_value[5])
                resp["描述"] = str(row_value[6])
                resp["委托价格"] = str(row_value[7])
                resp["委托数量"] = str(row_value[8])
                resp["冻结金额"] = str(row_value[9])
                resp["成交数量"] = str(row_value[10])
                resp["成交金额"] = str(row_value[11])
                resp["成交价格"] = str(row_value[12])
                resp["撤单数量"] = str(row_value[13])
                resp["撤单标志"] = str(row_value[14])
                resp["状态说明"] = str(row_value[15])
                resp["备注"] = str(row_value[16])
                resp["股东代码"] = str(row_value[17])
                resp["交易市场"] = str(row_value[18])
                resp["资金账户"] = str(row_value[19])
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日委托 ***:', resp)
        return resp

    def read_txt_entrust_nhg(self, sno):
        """
        获取excel-UI当日委托数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日委托' + '.txt'
        # filename = EXPORT_PATH + '当日委托' + '.txt'
        print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[1] == sno:
                resp['委托时间'] = row_value[0].replace(':', '')
                resp['委托编号'] = row_value[1]
                resp["申报合同序号"] = row_value[2]
                resp["证券代码"] = row_value[3]
                resp["证券名称"] = str(row_value[4]).replace(' ', '')
                resp["买卖标志"] = str(row_value[5])
                resp["描述"] = str(row_value[6])
                resp["委托价格"] = str(row_value[7])
                resp["委托数量"] = str(row_value[8])
                resp["冻结金额"] = str(row_value[9])
                resp["成交数量"] = str(row_value[10])
                resp["成交金额"] = str(row_value[11])
                resp["成交价格"] = str(row_value[12])
                resp["撤单数量"] = str(row_value[13])
                resp["撤单标志"] = str(row_value[14])
                resp["状态说明"] = str(row_value[15])
                resp["备注"] = str(row_value[16])
                resp["股东代码"] = str(row_value[17])
                resp["交易市场"] = str(row_value[18])
                resp["资金账户"] = str(row_value[19])
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日委托 ***:', resp)
        return resp

    def tdx_todaymatch(self, busniesstype):
        """
        当日成交
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # if busniesstype == "担保品":
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
        #     pyautogui.click(coll)
        #     time.sleep(0.5)
        #     todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
        #     mouse.click(button='left', coords=(todayord.left + 300, todayord.top + 5))
        # elif busniesstype == '融资' or busniesstype == '融券':
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rz.png")
        #     pyautogui.click(coll)
        #     todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
        #     mouse.click(button='left', coords=(todayord.left + 830, todayord.top + 5))
        # # elif busniesstype == '融券':
        # #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rz.png")
        # #     pyautogui.click(coll)
        # #     time.sleep(0.5)
        # #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rq.png")
        # #     pyautogui.click(coll)
        if busniesstype == '担保品':
            # 双融-点击当日成交tap
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(todayord.right + 350, todayord.top + 5))
        elif busniesstype == '融资' or busniesstype == '融券':
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(todayord.right + 600, todayord.top + 5))
        else:
            # 从买入页面进
            bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            mouse.click(button='left', coords=(bstypetap.left + 15, bstypetap.top - 15))
            time.sleep(0.5)
            # 选择当日委托tap(持仓左移)
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(todayord.left + 300, todayord.top + 5))

        # 单击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5204').Click()
        # 选择txt格式保存
        self.AutoMainWin.ComboBoxControl(AutomationId='1136').Click()
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(1):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()

    def read_txt_match(self, sno):
        """
        获取excel-UI当日成交数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日成交' + '.txt'
        print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[0] == sno:
                resp["委托编号"] = row_value[0]
                resp["申报合同序号"] = row_value[1]
                resp['证券代码'] = row_value[2]
                resp["证券名称"] = str(row_value[3]).replace(' ', '')
                resp["买卖标志"] = str(row_value[4])
                resp["描述"] = str(row_value[5])
                resp["委托价格"] = str(row_value[6])
                resp["委托数量"] = str(row_value[7])
                resp["成交价格"] = str(row_value[8])
                resp["成交数量"] = str(row_value[9])
                resp["成交金额"] = ('%.2f' % float(str(row_value[10])))
                resp["成交时间"] = str(row_value[11]).replace(':', '')
                resp["股东代码"] = str(row_value[13])
                resp["交易市场"] = str(row_value[14])
                resp["成交编号"] = str(row_value[15])

                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日成交 ***:', resp)
        return resp

    def read_txt_match_sr(self, sno):
        """
        获取excel-UI当日成交数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日成交' + '.txt'
        print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[0] == sno:
                resp["委托编号"] = row_value[0]
                resp["申报合同序号"] = row_value[1]
                resp['证券代码'] = row_value[2]
                resp["证券名称"] = str(row_value[3]).replace(' ', '')
                resp["买卖标志"] = str(row_value[4])
                resp["描述"] = str(row_value[5])
                resp["委托价格"] = str(row_value[6])
                resp["委托数量"] = str(row_value[7])
                resp["成交价格"] = str(row_value[8])
                resp["成交数量"] = str(row_value[9])
                resp["成交金额"] = ('%.2f' % float(str(row_value[10])))
                resp["成交时间"] = str(row_value[11]).replace(':', '')
                resp["股东代码"] = str(row_value[13])
                resp["交易市场"] = str(row_value[14])
                resp["成交编号"] = str(row_value[15])

                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日成交 ***:', resp)
        return resp

    def tdx_allholding(self, busniesstype):
        """
        我的持仓
        """
        # if busniesstype == "担保品":
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\coll.png")
        #     pyautogui.click(coll)
        #     time.sleep(0.5)
        # elif busniesstype == '融资':
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rz.png")
        #     pyautogui.click(coll)
        # elif busniesstype == '融券':
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rz.png")
        #     pyautogui.click(coll)
        #     time.sleep(0.5)
        #     coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rq.png")
        #     pyautogui.click(coll)
        if busniesstype == '':
            # 从买入页面进
            bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            mouse.click(button='left', coords=(bstypetap.left + 15, bstypetap.top - 15))
        # 获取资金可用余额
        fundavlui = pubfun.get_replace_null(self.AutoMainWin.TextControl(AutomationId='9008').Name)
        # print("UI资金可用余额:", fundavlui)
        # 区分不同位置当日委托
        if busniesstype == '融资' or busniesstype == '融券':
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(todayord.left + 500, todayord.top + 5))
        elif busniesstype == '担保品':
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            mouse.click(button='left', coords=(todayord.left + 5, todayord.top + 5))
        else:
            # 选择当日委托tap(持仓左移)
            allhoding = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(allhoding.left + 5, allhoding.top + 5))
        # 单击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5204').Click()
        # 选择txt格式保存
        self.AutoMainWin.ComboBoxControl(AutomationId='1136').Click()
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(0):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()
        return fundavlui

    def read_txt_allholding(self, stkcode):
        """
        获取excel-UI持仓数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 我的持仓' + '.txt'
        # print(filename)
        data1 = pd.read_csv(filename, encoding='gbk')
        rownume = int(data1.shape[0]) + 1
        resp = {}
        for j in range(rownume):
            data = pd.read_table(filename, encoding='gbk', header=j)
            # print(resp)
            if resp == {}:
                for i in range(len(data.columns)):
                    if data.columns[0] == stkcode:
                        resp["证券代码"] = data.columns[0]
                        resp["证券名称"] = str(data.columns[1]).replace(' ', '')
                        resp['证券数量'] = str(data.columns[2])
                        resp["可卖数量"] = data.columns[3]
                        resp["成本价"] = str(data.columns[4])
                        resp["成本金额"] = str(data.columns[5])
                        resp["盈亏比例%"] = str(data.columns[6])
                        resp["买入冻结"] = str(data.columns[7])
                        resp["卖出冻结"] = str(data.columns[8])
                        resp["在途买入"] = str(data.columns[9])
                        resp["在途卖出"] = str(data.columns[10])
                        resp["股东代码"] = str(data.columns[11])
                        resp["交易市场"] = str(data.columns[12])
                        resp["最新价"] = str(data.columns[13])
                        resp["最新市值"] = str(data.columns[14])
                        resp["浮动盈亏"] = str(data.columns[15])
                        # print('1111', resp)
                        # break
            else:
                break
        print('*** UI我的持仓 ***:', resp)
        return resp

    def tdx_withdraw(self, bussniesstype, bstype):
        """
        撤单
        :return:
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if bussniesstype == "集中" or bussniesstype == "申购撤单" or bussniesstype == "赎回撤单":
            bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            mouse.click(button='left', coords=(bstypetap.left + 130, bstypetap.top - 20))
        elif bussniesstype == "现金认购撤单" or bussniesstype == "股票认购撤单":
            todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=5).rectangle()
            mouse.click(button='left', coords=(todayord.left + 700, todayord.top + 5))
            # loc = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\etfwithdraw.png")
            # pyautogui.click(loc)
        elif bussniesstype == "港股通":
            bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            mouse.click(button='left', coords=(bstypetap.left + 650, bstypetap.top - 40))
        else:
            if bstype == "担保品划入撤单" or bstype == "担保品划出撤单":
                todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
                mouse.click(button='left', coords=(todayord.left + 230, todayord.top + 5))
            else:
                # righttap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\right.png", confidence=0.8)
                # pyautogui.click(righttap)
                # time.sleep(0.5)
                # pyautogui.click(righttap)
                # time.sleep(0.5)
                # pyautogui.click(righttap)
                # time.sleep(0.5)
                # pyautogui.click(righttap)
                # time.sleep(0.5)
                # for i in range(5):
                #     pyautogui.click(righttap)
                #     time.sleep(0.5)
                # pyautogui.click(righttap)
                # time.sleep(1)
                loc = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\withdrawsr.png", confidence=0.8)
                pyautogui.click(loc)
                # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
                # mouse.click(button='left', coords=(bstypetap.left + 1180, bstypetap.top - 20))
        time.sleep(0.5)
        for i in range(5):
            loc = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ordersnoup.png", confidence=0.8)
            pyautogui.click(loc)
            loc_2 = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ordersnodown.png", confidence=0.8)
            if loc_2:
                break
        pyautogui.doubleClick(loc_2[0], loc_2[1] + 20)
        time.sleep(0.5)
        for i in range(3):
            if self.AutoMainWin.ButtonControl(Name='确定').Exists(1):
                self.AutoMainWin.ButtonControl(Name='确定').Click()

    def tdx_ggtbuysell(self, stkcode, ordertype, market, price, qty, bstype, amounttype):
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class', timeout=15)
        # self.win = self.tdx.window(title_re='申万宏源金融终端V')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 交易tap
        jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
        pyautogui.click(jytap)
        time.sleep(1)
        # 点击港股通tap
        coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ggttap.png", confidence=0.8)
        pyautogui.click(coll)
        # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
        # mouse.click(button='left', coords=(bstypetap.left + 550, bstypetap.top - 20))
        time.sleep(5)
        # 选择买卖tap
        if bstype == "卖出" or bstype == "卖出撤单":
            bstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
            mouse.click(button='left', coords=(bstypetap.left + 180, bstypetap.top + 5))
            if amounttype == "碎股卖出":
                bstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
                mouse.click(button='left', coords=(bstypetap.left + 180, bstypetap.bottom + 30))
        # # 输入证券代码
        inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
        mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
        pywinauto.keyboard.send_keys('{DEL}')
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(0.5)
        # 选择市场
        if self.AutoMainWin.PaneControl(Name='请选择').Exists(1):
            if market == '5':
                self.AutoMainWin.ButtonControl(Name='沪港通').Click()
            else:
                self.AutoMainWin.ButtonControl(Name='深港通').Click()
        # 选择报价方式AfxWnd42
        dataprepare.select_ordertype(ordertype, market, '', bstype)
        # 输入委托价格
        inputprice = self.win.child_window(class_name='Edit', found_index=3).rectangle()
        mouse.double_click(button='left', coords=(inputprice.right - 15, inputprice.top + 5))
        pywinauto.keyboard.send_keys('{DEL}')
        pyautogui.typewrite(str(price))
        # 输入数量
        inputqty = self.win.child_window(class_name='Edit', found_index=5).rectangle()
        mouse.double_click(button='left', coords=(inputqty.left + 5, inputqty.top + 5))
        time.sleep(0.5)
        pywinauto.keyboard.send_keys('{DEL}')
        pyautogui.typewrite(str(qty))
        # 单击买入/卖出按钮
        self.AutoMainWin.ButtonControl(AutomationId='9019').Click()
        # 弹出框确认按钮
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno

    def tdx_ggttodayorder(self):
        """
        港股通当日委托
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 点击港股通tap
        bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
        mouse.click(button='left', coords=(bstypetap.left + 550, bstypetap.top - 20))
        # 选择当日委托tap(持仓左移)
        todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
        mouse.click(button='left', coords=(todayord.left + 230, todayord.top + 5))
        # 单击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5205').Click()
        # 选择txt格式保存
        self.AutoMainWin.ComboBoxControl(AutomationId='1136').Click()
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        # time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(0):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()

    def read_txt_ggtentrust(self, sno):
        """
        获取excel-UI港股通当日委托数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日委托' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[14] == sno:
                resp["交易市场"] = str(row_value[0])
                resp['委托时间'] = row_value[1].replace(':', '')
                resp["证券代码"] = row_value[2]
                resp["证券名称"] = str(row_value[3]).replace(' ', '')
                resp["买卖标志"] = str(row_value[4])
                resp["委托价格"] = str(row_value[5])
                resp["委托数量"] = str(row_value[6])
                resp["成交数量"] = str(row_value[7])
                resp["撤单标志"] = str(row_value[8])
                resp["撤单状态"] = str(row_value[9])
                resp["状态说明"] = str(row_value[10])
                resp["撤单数量"] = str(row_value[11])
                resp["成交金额"] = str(row_value[12])
                resp["冻结金额"] = str(row_value[13])
                resp['委托编号'] = str(row_value[14])
                resp["股东代码"] = str(row_value[15])
                resp["参考汇率"] = str(row_value[16])
                resp["备注"] = str(row_value[17])
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI港股通当日委托 ***:', resp)
        return resp

    def tdx_ggttodaymatch(self):
        """
        当日成交
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 选择当日成交tap(持仓左移)
        todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
        mouse.click(button='left', coords=(todayord.left + 360, todayord.top + 5))
        # 单击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5205').Click()
        # 选择txt格式保存
        self.AutoMainWin.ComboBoxControl(AutomationId='1136').Click()
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(0):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()

    def read_txt_ggtmatch(self, sno):
        """
        获取excel-UI港股通当日成交数据
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日成交' + '.txt'
        print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]

        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[10] == sno:
                resp["交易市场"] = row_value[0]
                resp["成交时间"] = str(row_value[1]).replace(':', '')
                resp['证券代码'] = row_value[2]
                resp["证券名称"] = row_value[3]
                resp["买卖标志"] = str(row_value[4])
                resp["委托价格"] = str(row_value[5])
                resp["委托数量"] = str(row_value[6])
                resp["成交价格"] = str(row_value[7])
                resp["成交数量"] = str(row_value[8])
                resp["成交金额"] = ('%.2f' % float(str(row_value[9])))
                resp["委托编号"] = str(row_value[10])
                resp["申报合同序号"] = str(row_value[11])
                resp["成交编号"] = str(row_value[12])
                resp["股东代码"] = str(row_value[13])

                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI港股通当日成交 ***:', resp)
        return resp

    def tdx_newstock(self, bstype):
        """
        新股新债
        :return:
        """
        self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class',
                                                                timeout=10)
        self.win = self.tdx.window(title_re='申万宏源金融终端V')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 交易tap
        # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
        pyautogui.click(jytap)
        time.sleep(1)
        # 单击新股新债tap
        coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xgxz.png", confidence=0.8)
        pyautogui.click(coll)
        # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
        # mouse.click(button='left', coords=(bstypetap.left + 950, bstypetap.top - 20))
        # 一键申购
        time.sleep(5)
        if bstype == "新债":
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newstk.png", confidence=0.8)
            pyautogui.click(coll)
        time.sleep(0.5)
        self.AutoMainWin.PaneControl(AutomationId='5200').Click()
        self.AutoMainWin.ButtonControl(Name='确定').Click()
        # 返回结果
        time.sleep(0.5)
        sno = self.setPromptSno()
        # print('新股提示信息:',sno)
        # 完成
        self.AutoMainWin.ButtonControl(Name='确定').Click()
        return sno

    def tdx_banktrsec(self, trtype, moneytype, price, bstype):
        """
        银证转账
        """
        self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class',
                                                                timeout=10)
        self.win = self.tdx.window(title_re='申万宏源金融终端V')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        time.sleep(0.5)
        # 交易tap
        # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
        pyautogui.click(jytap)
        time.sleep(1)

        # 单击银证转账tap
        if bstype == "双融":
            righttap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\right.png", confidence=0.8)
            if righttap:
                pyautogui.click(righttap)
                time.sleep(0.3)
                pyautogui.click(righttap)
                time.sleep(0.3)
                pyautogui.click(righttap)
                time.sleep(0.3)
                pyautogui.click(righttap)
                time.sleep(0.3)
            # pyautogui.click(righttap)
            # time.sleep(0.5)
            # pyautogui.click(righttap)
            # time.sleep(0.5)
            # for i in range(7):
            #     pyautogui.click(righttap)
            #     time.sleep(0.5)
            # pyautogui.click(righttap)
            # time.sleep(1)
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\banktrans.png", confidence=0.8)
            pyautogui.click(coll)
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1260, bstypetap.top - 20))
        else:
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\yzzz.png", confidence=0.8)
            pyautogui.click(coll)
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 188, bstypetap.top - 20))
        time.sleep(2)
        # 选择转账类型
        print('该点银转证1')
        if trtype == '证券转银行':
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sectobank.png", confidence=0.7)
            pyautogui.click(coll)
        else:
            print('该点银转证2')
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\banktosec.png", confidence=0.7)
            pyautogui.click(coll)
        time.sleep(0.5)
        #  选择币种
        dataprepare.select_moneytype(moneytype)
        time.sleep(0.5)
        # 输入转账金额
        pywinauto.keyboard.send_keys(price)
        uiauto.SendKeys('{Enter}')
        # 输入银行密码
        time.sleep(0.5)
        if self.AutoMainWin.EditControl(Name='资金密码').Exists(1):
            pywinauto.keyboard.send_keys('123123')
            uiauto.SendKeys('{Enter}')
        time.sleep(0.5)
        if self.AutoMainWin.EditControl(Name='银行密码').Exists(1):
            pywinauto.keyboard.send_keys('123123')
        time.sleep(0.5)
        # 单击转入到证券
        self.AutoMainWin.ButtonControl(Name='').Click()
        # 操作弹出框
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 获取委托编号
        time.sleep(1)
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno

    def tdx_trorder(self):
        """
        银证转账-转账查询
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        time.sleep(0.5)
        # 点击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5208').Click()
        # 选择txt格式保存
        self.AutoMainWin.ComboBoxControl(AutomationId='1136').Click()
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(0):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()

    def read_txt_todaytrans(self, sno):
        """
        获取excel-UI转账查询数据
        """
        # filename = EXPORT_PATH + '当日转账查询' + '.txt'
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日转账查询' + '.txt'
        print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        operdate = datetime.datetime.now().strftime('%Y%m%d')
        print("uidate", operdate)
        resp = {}
        for i in range(row_num):
            row_value = data.loc[i].values
            if row_value[10] == sno and row_value[0] == operdate:
                resp["转帐日期"] = row_value[0]
                resp["转帐时间"] = str(row_value[1]).replace(':', '')
                resp['银行代码'] = row_value[2]
                resp["银行名称"] = row_value[3]
                resp["业务名称"] = str(row_value[4])
                resp["币种"] = str(row_value[5])
                resp["转帐金额"] = ('%.2f' % float(str(row_value[6])))
                resp["余额"] = str(row_value[7])
                resp["资金帐号"] = str(row_value[8])
                resp["委托状态"] = str(row_value[9])
                resp["流水号"] = str(row_value[10])

                break
            else:
                print('没有找到委托编号相同的数据')
        print('*** UI银证转账dict ***:', resp)
        return resp

    def tdx_reverse(self, stkcode, ordertype, market, price, qty):
        """
        国债逆回购
        """
        # self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class',                                                                timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端V')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 交易tap
        # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
        pyautogui.click(jytap)
        time.sleep(3)
        # 单击国债逆回购tap
        coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\gzhg.png", confidence=0.8)
        pyautogui.click(coll)
        time.sleep(5)
        # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
        # mouse.click(button='left', coords=(bstypetap.left + 410, bstypetap.top - 16))
        # 输入证券代码
        inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
        mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
        pywinauto.keyboard.send_keys('{DEL}')
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(1)
        pywinauto.keyboard.send_keys('{ENTER}')
        # 选择报价方式AfxWnd42
        dataprepare.select_ordertype(ordertype, market, '', '')
        # 输入限价委托价格
        if ordertype == "限价委托":
            pywinauto.keyboard.send_keys('{DEL}')
            pyautogui.typewrite(str(price))
        else:
            print("市价委托不需要输入价格！")
        # 输入利率
        inputqty = self.win.child_window(class_name='Edit', found_index=5).rectangle()
        mouse.double_click(button='left', coords=(inputqty.left + 5, inputqty.top + 5))
        time.sleep(0.5)
        pywinauto.keyboard.send_keys('{DEL}')
        pyautogui.typewrite(str(qty))
        # 单击逆回购按钮
        self.AutoMainWin.ButtonControl(AutomationId='9019').Click()
        # 弹出框确认按钮
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 获取委托编号
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno

    def tdx_reverseorder(self):
        """
        国债逆回购
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=10)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 点击国债逆回购-撤单后可用
        coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\gzhg.png", confidence=0.8)
        pyautogui.click(coll)
        # 选择当日委托tap(持仓左移)
        todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
        mouse.click(button='left', coords=(todayord.left + 500, todayord.top + 5))
        # 单击保存图标
        self.AutoMainWin.PaneControl(AutomationId='5204').Click()
        pyautogui.press('down')
        # 选择txt格式保存
        self.AutoMainWin.ComboBoxControl(AutomationId='1136').Click()
        self.AutoMainWin.ListItemControl(Name='txt文件 (*.txt)').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='保存(S)').Click()
        # txt弹出关闭
        self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        # time.sleep(0.5)
        if self.AutoMainWin.PaneControl(Name='提示').Exists(0):
            self.AutoMainWin.ButtonControl(Name='是(Y)').Click()
        # self.txt.ButtonControl(Name='关闭').Click()

    def tdx_fundredemption(self, stkcode, qty, businesstype):
        """
            场内基金 -认、申、赎
        """
        # self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class',timeout=100)
        # self.win = self.tdx.window(title_re='申万宏源金融终端V')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 交易tap
        # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
        pyautogui.click(jytap)
        time.sleep(3)
        # 单击场内基金tap
        coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\cnjj.png", confidence=0.8)
        pyautogui.click(coll)
        # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
        # mouse.click(button='left', coords=(bstypetap.left + 330, bstypetap.top - 36))
        time.sleep(5)
        # 选择业务类型
        inputqty = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
        if businesstype == '认购':
            mouse.double_click(button='left', coords=(inputqty.left + 120, inputqty.top + 10))
        elif businesstype == '申购':
            mouse.double_click(button='left', coords=(inputqty.left + 180, inputqty.top + 10))
        elif businesstype == '赎回':
            mouse.double_click(button='left', coords=(inputqty.left + 240, inputqty.top + 10))
        else:
            print("业务类型不正确！")
        # 输入基金代码
        inputstkcode = self.win.child_window(class_name='Edit', found_index=0).rectangle()
        mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        pywinauto.keyboard.send_keys('{ENTER}')
        # 输入份额
        time.sleep(0.5)
        pyautogui.typewrite(str(qty))
        # 单击认购/申购/赎回按钮
        self.AutoMainWin.ButtonControl(AutomationId='218').Click()
        # 弹出框确认按钮-已阅读
        if self.AutoMainWin.CheckBoxControl(AutomationId='9091').Exists(0):
            self.AutoMainWin.CheckBoxControl(AutomationId='9091').Click()
        # 弹出框确认按钮
        # self.AutoMainWin.ButtonControl(Name='确认').Click()
        time.sleep(0.5)
        if self.AutoMainWin.WindowControl(Name='基金信息披露').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        time.sleep(0.5)
        if self.AutoMainWin.TextControl(Name='适当性匹配意见告知书').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 获取委托编号
        time.sleep(0.5)
        sno = self.setPromptSno()
        time.sleep(0.5)
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno

    def tdx_ETFbuysell(self, stkcode, etfcode, businesstype, qty):
        """
        ETF基金
        """
        # self.tdx = pywinauto.Application(backend='uia').connect(title_re='申万宏源金融终端V', class_name='TdxW_MainFrame_Class', timeout=10)
        # self.win = self.tdx.window(title_re='申万宏源金融终端V')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 交易tap
        # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
        jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
        pyautogui.click(jytap)
        time.sleep(3)
        # 单击ETF基金tap
        coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\etf.png", confidence=0.8)
        pyautogui.click(coll)
        # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
        # mouse.click(button='left', coords=(bstypetap.left + 330, bstypetap.top - 16))
        time.sleep(5)
        # 选择业务类型
        bstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
        if businesstype == '股票认购':
            mouse.click(button='left', coords=(bstypetap.left + 120, bstypetap.top + 10))
        elif businesstype == '申购':
            mouse.click(button='left', coords=(bstypetap.left + 180, bstypetap.top + 10))
        elif businesstype == '赎回':
            mouse.click(button='left', coords=(bstypetap.left + 220, bstypetap.top + 10))
        else:
            mouse.click(button='left', coords=(bstypetap.left + 10, bstypetap.top + 10))
        # 输入基金代码、成分股代码
        if businesstype == '股票认购' or businesstype == '申购' or businesstype == '赎回':
            inputstkcode = self.win.child_window(class_name='Edit', found_index=0).rectangle()
            mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
            pywinauto.keyboard.send_keys('{DEL}')
            uiauto.SendKeys(stkcode, charMode=False)
            time.sleep(3)
            pywinauto.keyboard.send_keys('{ENTER}')
            if businesstype == '股票认购':
                time.sleep(2)
                # eftstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
                # mouse.click(button='left', coords=(eftstkcode.left + 5, eftstkcode.top + 5))688255
                # pywinauto.keyboard.send_keys('{DEL}')
                # uiauto.SendKeys(etfcode, charMode=False)
                eftstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
                mouse.click(button='left', coords=(eftstkcode.left + 140, eftstkcode.top + 5))
                time.sleep(0.5)
                mouse.click(button='left', coords=(eftstkcode.left + 120, eftstkcode.top + 30))
                time.sleep(0.5)
                # pywinauto.keyboard.send_keys('{ENTER}')
        else:
            inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
            mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
            pywinauto.keyboard.send_keys('{DEL}')
            uiauto.SendKeys(stkcode, charMode=False)
            time.sleep(1)
            pywinauto.keyboard.send_keys('{ENTER}')
        # 输入数量
        if businesstype == '申购' or businesstype == '赎回':
            inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
            mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
            pywinauto.keyboard.send_keys('{DEL}')
            time.sleep(1)
            uiauto.SendKeys(str(qty), charMode=False)
        else:
            inputstkcode = self.win.child_window(class_name='Edit', found_index=2).rectangle()
            mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
            pywinauto.keyboard.send_keys('{DEL}')
            time.sleep(1)
            uiauto.SendKeys(str(qty), charMode=False)
        # 单击认购按钮
        if businesstype == '股票认购':
            self.AutoMainWin.ButtonControl(AutomationId='248').Click()
        else:
            self.AutoMainWin.ButtonControl(AutomationId='218').Click()
        if self.AutoMainWin.TextControl(Name='适当性匹配意见告知书').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        if self.AutoMainWin.TextControl(Name='适当性匹配结果确认书').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        time.sleep(0.5)
        if self.AutoMainWin.TextControl(Name='网下股票认购承诺函').Exists(1):
            chekbox = self.win.child_window(class_name='Internet Explorer_Server', found_index=0).rectangle()
            mouse.click(button='left', coords=(chekbox.left + 25, chekbox.top + 125))
            time.sleep(0.5)
            self.AutoMainWin.ButtonControl(Name='我已阅读并同意签署').Click()
        if self.AutoMainWin.TextControl(Name='ETF网下股票认购的承诺函').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 弹出框确认按钮
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 获取委托编号
        time.sleep(0.5)
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno

    def inputorder(self, stkcode, ordertype, market, price, qty, bstype, securityType):
        '''
            tdx_coll_sr 拆分输入函数
        '''
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 输入证券代码
        # inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
        # mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
        stkcodepos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputstkcode.png",
                                                    confidence='0.8')
        pyautogui.leftClick(stkcodepos)
        pywinauto.keyboard.send_keys('{DEL}')
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(0.5)
        # 选择报价方式AfxWnd42
        dataprepare.select_ordertype(ordertype, market, securityType, bstype)
        # 输入限价委托价格
        if ordertype == "限价委托":
            pywinauto.keyboard.send_keys('{DEL}')
            pyautogui.typewrite(str(price))
        elif securityType == "科创板" or securityType == "股转京":
            inputprice = self.win.child_window(class_name='Edit', found_index=3).rectangle()
            mouse.double_click(button='left', coords=(inputprice.right - 15, inputprice.top + 5))
            pywinauto.keyboard.send_keys('{DEL}')
            pyautogui.typewrite(str(price))
        else:
            print("市价委托不需要输入价格！")
        # 输入数量
        qtypos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputqty.png", confidence=0.99)
        pyautogui.doubleClick(qtypos[0] + 50, qtypos[1])
        time.sleep(0.5)
        pywinauto.keyboard.send_keys('{DEL}')
        pyautogui.typewrite(str(qty))

    def inputrepayment(self, qty, bstype):
        '''
        tdx_coll_sr 拆分输入函数
        '''
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        monstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
        mouse.click(button='left', coords=(monstypetap.left + 180, monstypetap.top + 50))
        # 输入还款金额
        if bstype == '直接还券':
            qtypos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputqty.png", confidence=0.90)
            pyautogui.doubleClick(qtypos[0] + 50, qtypos[1])
        else:
            print('找还款按钮')
            qtypos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\hktap.png", confidence=0.90)
            pyautogui.doubleClick(qtypos[0] + 60, qtypos[1])
            print('双击还款输入框')
            # inputstkcode = self.win.child_window(class_name='Edit', found_index=1).rectangle()
            # mouse.click(button='left', coords=(inputstkcode.left + 5, inputstkcode.top + 5))
        pywinauto.keyboard.send_keys('{DEL}')
        uiauto.SendKeys(qty, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(0.5)

    def tdx_coll_sr(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
         担保品 - 划入划出
         融资  - 卖券还款/直接还款
         融券  - 买券还券/直接还券
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')

        # 担保品划入划出/撤单
        if busniesstype == '担保品':
            for i in range(3):
                # self.AutoMainWin.PaneControl(AutomationId='1005').Click()
                jytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\jytap.png", confidence=0.8)
                pyautogui.click(jytap)
                if self.AutoMainWin.ButtonControl(AutomationId='9019').Exists(1):
                    break
            time.sleep(0.5)
            if bstype == "担保品划入" or bstype == "担保品划入撤单":
                todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
                mouse.click(button='left', coords=(todayord.left + 380, todayord.top + 5))
            elif bstype == "担保品划出" or bstype == "担保品划出撤单":
                todayord = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
                mouse.click(button='left', coords=(todayord.left + 450, todayord.top + 5))
            else:
                print("非划入划出业务！")
            # 输入证券代码
            # inputstkcode = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            # mouse.click(button='left', coords=(inputstkcode.left + 200, inputstkcode.top + 40))
            stkcodepos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputstkcode.png",
                                                        confidence='0.8')
            pyautogui.leftClick(stkcodepos)
            uiauto.SendKeys(stkcode, charMode=False)
            # 输入数量
            # inputqty = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            # mouse.click(button='left', coords=(inputqty.left + 330, inputqty.top + 88))
            # mouse.double_click(button='left', coords=(inputqty.left + 330, inputqty.top + 88))
            inputpos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\inputqty.png", confidence=0.9)
            pyautogui.doubleClick(inputpos[0] + 50, inputpos[1])
            uiauto.SendKeys(qty, charMode=False)
            # 操作划入划出
            oper = self.win.child_window(class_name='CFQS_SwitchEx', found_index=4).rectangle()
            mouse.double_click(button='left', coords=(oper.left + 500, oper.top + 80))
            time.sleep(0.5)
            # 弹出框确认按钮
            self.AutoMainWin.ButtonControl(Name='确定').Click()
            time.sleep(0.5)
            # 合同号获取
            autoit.auto_it_set_option('WinDetectHiddenText', 1)
            if autoit.win_exists('提示'):
                prompt = autoit.win_get_text('提示')
                if '合同号是' in prompt:  # 返回正确信息
                    sno = autoit.win_get_text('提示').split('\n')[3].split("合同号是")[1]
                    print("<合同号是:", sno, '>')
                    print("**************数据字典end*****************")
                else:
                    sno = ''
            else:
                sno = ''
            if self.AutoMainWin.ButtonControl(Name='确定').Exists(1):
                self.AutoMainWin.ButtonControl(Name='确定').Click()
            if self.AutoMainWin.ButtonControl(Name='确认').Exists(1):
                self.AutoMainWin.ButtonControl(Name='确认').Click()
            return sno
        # 融资-卖券还款/直接还款
        elif busniesstype == '融资':
            # coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rz.png")
            # pyautogui.click(coll)
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\rz.png", confidence=0.8)
            pyautogui.click(coll)
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1120, bstypetap.top - 20))
            # 还款-选择还款类型
            monstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
            mouse.click(button='left', coords=(monstypetap.left + 180, monstypetap.top + 10))

            if bstype == '直接还款':
                self.inputrepayment(qty, bstype)
            else:
                self.inputorder(stkcode, ordertype, market, price, qty, bstype, securityType)
        elif busniesstype == '融券':
            # coll = pyautogui.locateCenterOnScreen(r"..\..\resource\screenpic\rq.png")
            # pyautogui.click(coll)
            coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\rq.png", confidence=0.8)
            pyautogui.click(coll)
            # bstypetap = self.win.child_window(class_name='Afx:00400000:300b', found_index=0).rectangle()
            # mouse.click(button='left', coords=(bstypetap.left + 1190, bstypetap.top - 20))
            # 还券-选择还券类型
            monstypetap = self.win.child_window(class_name='CFQS_SwitchEx', found_index=6).rectangle()
            mouse.click(button='left', coords=(monstypetap.left + 180, monstypetap.top + 10))
            if bstype == '直接还券':
                self.inputrepayment(qty, bstype)
            else:
                self.inputorder(stkcode, ordertype, market, price, qty, bstype, securityType)
        else:
            print('业务类别不正确！')
        if bstype == '直接还款' or bstype == '直接还券':
            maxqtyui = ''
        else:
            # 获取最大可买/可卖
            maxqtyui = pubfun.get_num_value(self.AutoMainWin.TextControl(AutomationId='9052').Name)
            print("UI最大可买卖值:", maxqtyui)
        # 单击买入按钮
        self.AutoMainWin.ButtonControl(AutomationId='9019').Click()
        time.sleep(0.5)
        # 委托弹出框信息
        resui = self.get_uiorderinfo()
        # print("UI委托信息:", resui)
        time.sleep(0.5)
        # 弹出框确认按钮
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        time.sleep(0.5)
        # 获取委托编号
        if bstype.find('划入') == -1 or bstype.find('划出') == -1:
            sno = self.setPromptSno()
        if self.AutoMainWin.ButtonControl(Name='确定').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确定').Click()
        if self.AutoMainWin.ButtonControl(Name='确认').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno, maxqtyui, resui

    def get_uiorderinfo(self):
        """获取弹出委托信息---界面UI"""
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('委托确认'):
            prompt = autoit.win_get_text('委托确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息1:', prompt)
            fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"证券代码：(.*?)委托", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"证券代码：(.*?)委托", prompt))[8:18])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格：(.*?)委", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量：(.*?)[股张]", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码：(.*?)\(如", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))

            res = {}
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace("张", "")
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
            print('UI委托弹出框信息：', 'fundid:', fundid, 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:',
                  qty, 'secuid:', secuid, 'bstype:', bstype, 'proprice:', proprice)
            return res
        elif autoit.win_exists('交易确认'):
            prompt = autoit.win_get_text('交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息2:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票名称:(.*?)委托价格", prompt))[0:10])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)[股张]", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:(.*?)\(如", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)股票代码", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            res = {}
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace("张", "")
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice

            return res
        elif autoit.win_exists('买入交易确认'):
            print('买入交易确认')
            prompt = autoit.win_get_text('买入交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:18])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委托数量", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)[股张]", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:\s*([0-9a-zA-Z]+)", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)股票代码", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"(?:委托方式：|报价方式：)(.*?)(?=股东代码)", prompt)))
            # secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:(.*?)\(如", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            res = {}
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace("张", "")
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
            return res

        elif autoit.win_exists('卖出交易确认'):
            print('卖出交易确认')
            prompt = autoit.win_get_text('卖出交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息:', prompt)
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)报价方式", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)报价方式", prompt))[8:18])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委托数量", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)[股张]", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:\s*([0-9a-zA-Z]+)", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)股票代码", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)股东代码", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            res = {}
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace("张", "")
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
            return res

    def get_uiorderinfoflash(self):
        #   """获取弹出委托信息---界面UI"""
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('买入交易确认'):
            print('买入交易确认')
            prompt = autoit.win_get_text('买入交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:18])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委托数量", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)[股张]", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:\s*([0-9a-zA-Z]+)", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            # secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:(.*?)\(如", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            res = {}
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace("张", "")
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
            return res

        elif autoit.win_exists('卖出交易确认'):
            print('卖出交易确认')
            prompt = autoit.win_get_text('卖出交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息:', prompt)
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)报价方式", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)报价方式", prompt))[8:18])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委托数量", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)[股张]", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:\s*([0-9a-zA-Z]+)", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            res = {}
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace("张", "")
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
            return res

    def get_uiorderinfodz(self):
        """获取弹出委托信息---界面UI"""
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        res = {}
        if autoit.win_exists('成交确认买入交易确认'):
            prompt = autoit.win_get_text('成交确认买入交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            print('委托弹出框信息:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:])
            # stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)股", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:(.*?)对方席位", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace('张', '')
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
        elif autoit.win_exists('成交确认卖出交易确认'):
            prompt = autoit.win_get_text('成交确认卖出交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            # print('委托弹出框信息:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)股", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:(.*?)对方席位", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace('张', '')
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
        elif autoit.win_exists('意向买入交易确认'):
            prompt = autoit.win_get_text('意向买入交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            # print('委托弹出框信息:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)股", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:\s*([A-Z0-9]+)", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace('张', '')
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice
        elif autoit.win_exists('意向卖出交易确认'):
            prompt = autoit.win_get_text('意向卖出交易确认')
            if prompt.find('：'):
                prompt = str(prompt.replace(' ', '').replace('\n', '').replace('\r', ''))
            # print('委托弹出框信息:', prompt)
            # fundid = pubfun.get_replace_null(str(re.findall(r"账号：(.*?)证券", prompt)))
            stkcode = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[0:8])
            stkname = pubfun.get_replace_null(str(re.findall(r"股票代码:(.*?)委托价格", prompt))[8:])
            price = pubfun.get_replace_null(str(re.findall(r"委托价格:(.*?)委", prompt)))
            qty = pubfun.get_replace_null(str(re.findall(r"委托数量:(.*?)股", prompt)))
            secuid = pubfun.get_replace_null(str(re.findall(r"股东代码:\s*([A-Z0-9]+)", prompt)))
            bstype = pubfun.get_replace_null(str(re.findall(r"操作类别：(.*?)委托方式", prompt)))
            ordertype = pubfun.get_replace_null(str(re.findall(r"委托方式：(.*?)委托价格", prompt)))
            print('UI委托弹出框信息：', 'stkcode:', stkcode, 'stkname:', stkname, 'price:', price, 'qty:', qty, 'secuid:',
                  secuid)
            # res['fundid'] = fundid
            res['stkcode'] = stkcode
            res['stkname'] = stkname
            res['price'] = price
            res['qty'] = qty.replace('张', '')
            res['secuid'] = secuid
            res['bstpye'] = bstype
            res['ordertype'] = ordertype
            proprice = pubfun.get_replace_null(str(re.findall(r"保护限价：(\d+\.?\d*)(?=委托数量)", prompt)))
            res['proprice'] = proprice

        return res

    # -------------经典交易---------------
    def click_if_exists(self, automation_id=None, name=None, timeout=1, required=True):
        """存在则点击，不存在等待后报错或跳过"""
        if automation_id:
            ctrl = self.AutoMainWin.ButtonControl(AutomationId=automation_id)
            ctrl_name = automation_id
        elif name:
            ctrl = self.AutoMainWin.ButtonControl(Name=name)
            ctrl_name = name
        else:
            return False
        if ctrl.Exists(timeout):
            ctrl.Click()
            return True
        if required:
            raise Exception(f"元素未找到：{ctrl_name}，等待{timeout}秒后超时")
        return False

    def safe_exists(self, ctrl, timeout=2):
        """线程隔离的 Exists，防止 COM 调用卡死"""
        result = [False]

        def check():
            try:
                result[0] = ctrl.Exists(timeout)
            except Exception:
                result[0] = False

        t = threading.Thread(target=check, daemon=True)
        t.start()
        t.join(timeout + 1)
        return result[0] if not t.is_alive() else False

    def select_ordertype_from_combo(self, combo, names, click_sleep=0.5):
        """点击报价方式下拉框，按顺序尝试候选项名称并点击命中的一项，全部未命中则报错"""
        combo.Click()
        time.sleep(click_sleep)
        for name in names:
            item = self.AutoMainWin.ListItemControl(Name=name)
            if self.safe_exists(item):
                item.Click()
                return name
            print(f"[报价方式] 未找到: '{name}'")
        raise Exception(f"下拉列表中未找到报价方式：{names}")

    def handle_dialog(self, market=None):
        """
        识别并处理单个弹框，返回 (type, data)
        type: 'success' / 'error' / 'confirm' / 'none'
        """
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        # 0. 处理交易确认弹框（下单必现：先提取内容再点击确认，确认后才是委托编号结果框）
        # 检测必须用 autoit.win_exists（约2ms），UIA Exists 单次约0.5s，会拖慢每轮弹框处理
        confirm_info = self.get_trade_confirm_info()
        if confirm_info is not None:
            self.trade_confirm_info = confirm_info
            # 弹框内确认按钮 AutomationId=7015，与sno结果框/撤单确认按钮一致；
            # 闪电卖出弹框按钮文案为"卖出确认"（id非7015），按文案兜底点击
            if not self.click_if_exists(automation_id='7015', timeout=1):
                if not self.click_if_exists(name='确认', timeout=0.5, required=False):
                    self.click_if_exists(name='卖出确认', timeout=0.5, required=False)
            return ('confirm', None)
        # 1. 处理"请选择"弹框
        if self.AutoMainWin.PaneControl(Name='请选择').Exists(0.1):
            if market == '1':
                self.AutoMainWin.ButtonControl(Name='上海股票').Click()
            elif market == '0':
                self.AutoMainWin.ButtonControl(Name='深圳股票').Click()
            time.sleep(0.3)
            return ('confirm', None)
        # 2. 处理多证券选择弹框
        if self.AutoMainWin.TextControl(AutomationId='1254').Exists(0.1):

            if market == '1':
                self.AutoMainWin.ButtonControl(Name='上海市场').Click()
            elif market == '0':
                self.AutoMainWin.ButtonControl(Name='深圳市场').Click()
            time.sleep(0.3)
            return ('confirm', None)
        # 3. 处理"提示"弹框

        if autoit.win_exists('提示'):
            prompt = autoit.win_get_text('提示')
            # 成功弹框：提取委托编号
            if '委托编号' in prompt or '合同号' in prompt or '流水号' in prompt:
                return ('success', self.setPromptSno())
            # 错误弹框：提取错误信息
            if '失败' in prompt or '证券系统返回的原因' in prompt or '禁止委托' in prompt:
                msg = '\n'.join(l for l in prompt.split('\n') if l.strip() not in ('确认', '取消', '放弃', ''))
                return ('error', msg)
            # 现金还款/直接还券：成功提示为"XX已提交"，无委托编号（须在错误分支之后判断，
            # 避免把"委托已提交,证券系统返回的原因:..."误判为成功）
            if '还款操作请求已提交' in prompt:
                return ('success', '还款已提交')
            # 其他提示框（如风险提示），按回车确认
            pywinauto.keyboard.send_keys('{ENTER}')
            time.sleep(0.3)
            return ('confirm', None)
        # 4. 点击可选确认按钮（9032/7015/2139）
        for auto_id in ['9032', '7015', '2139']:
            ctrl = self.AutoMainWin.ButtonControl(AutomationId=auto_id)
            if ctrl.Exists(0.2):
                ctrl.Click()
                return ('confirm', None)
        return ('none', None)

    def handle_dialog_chain(self, market=None):
        """
        循环处理连续弹框，直到无弹框或遇到 success/error
        :return: ('success', sno) 或 ('none', None)
        :raises: Exception 遇到错误弹框时抛出
        """
        for _ in range(5):
            result = self.handle_dialog(market=market)
            if result[0] == 'error':
                raise Exception(f"交易失败: {result[1]}")
            elif result[0] == 'success':
                return result
            elif result[0] == 'confirm':
                time.sleep(0.3)
                continue
            else:
                break
        return ('none', None)

    def get_trade_confirm_info(self):
        """
        提取交易确认弹框内容（只提取，不点击、不断言）
        弹框标题（经典无前缀；闪电按业务带前缀，均含"交易确认"子串）：
          交易确认 / 买入交易确认 / 卖出交易确认
        字段标签：操作类别/股票代码/报价方式(经典为委托方式)/委托价格/委托数量/股东代码
        :return: dict，弹框不存在或无可识别字段返回 None
        """
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        # 标题临时改用子串匹配（子串"交易确认"同时命中 交易确认/买入交易确认/卖出交易确认），
        # 用后恢复默认模式1，避免影响 setPromptSno 的空标题匹配等全局行为
        autoit.auto_it_set_option('WinTitleMatchMode', 2)
        try:
            if not autoit.win_exists('交易确认'):
                return None
            text = autoit.win_get_text('交易确认')
        finally:
            autoit.auto_it_set_option('WinTitleMatchMode', 1)
        info = {}
        for field, pattern in (
                ('操作类别', r'操作类别[:：]\s*(\S+)'),
                ('股票代码', r'股票代码[:：]\s*(\S+)'),
                ('委托方式', r'(?:委托|报价)方式[:：]\s*(\S+)'),  # 闪电弹框标签为"报价方式"
                ('委托价格', r'委托价格[:：]\s*([\d.,]+)'),
                ('委托数量', r'委托数量[:：]\s*([\d.,]+)'),  # 弹框显示如"023股"，只取数字
                ('还款金额', r'还款金额[:：]\s*([\d.,]+)'),  # 弹框显示如"100 元"，只取数字
        ):
            m = re.search(pattern, text)
            if m:
                info[field] = m.group(1)
        return info if info else None

    def clickbuysell(self):
        # 判断左侧菜单是否已存在，不存在再点击经典交易
        # 2026-11-11：Exists 会把隐藏页/未渲染节点算作存在（rect=(0,0,0,0)）——盘中
        # 冷渲染慢时经典树 Exists 已 True 但未布局，后续点零矩形菜单报
        # "Can not move cursor"（收盘后渲染秒出故昨日未踩中）；改为"矩形非0"才算已开
        def _menu_ok(name):
            n = self.AutoMainWin.TreeItemControl(Name=name)
            if not n.Exists(1):
                return False
            r = n.BoundingRectangle
            return r.right > r.left and r.bottom > r.top

        if not _menu_ok('买入') and not _menu_ok('担保品'):
            max_retries = 3
            for attempt in range(1, max_retries + 1):
                try:
                    self.AutoMainWin.PaneControl(AutomationId='3016').Click()
                    break
                except Exception as e:
                    if '3016' in str(e) and hasattr(self, '_login_userId'):
                        if attempt < max_retries:
                            logger.warning(
                                f"[clickbuysell] 控件3016超时，尝试重新登录 | userId={self._login_userId} | 第{attempt}次重试")
                            self.tdx_login(self._login_userId)
                            self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
                        else:
                            raise Exception(f"经典交易-登录失败-{self._login_userId}")
                    else:
                        raise
            time.sleep(0.5)

            # 2026-11-11：开页后等经典树真实渲染出矩形（盘中冷渲染可达数秒，
            # 替代原固定 sleep 0.5——Exists 早于布局，零矩形点了必报 Can not move cursor）
            render_deadline = time.time() + 6
            while time.time() < render_deadline:
                if _menu_ok('买入') or _menu_ok('担保品'):
                    break
                time.sleep(0.3)

        # 2026-11-11（用户定位的卡点）：经典面板「开着但未全屏」时没人去点全屏按钮——
        # 面板还原态被挤到左下（树高实测431px vs 全屏1202px），信用双向自由委托被推出
        # 视口(rect=0)→菜单点不动→1242全链失败。原最大化只在「树不存在」分支内执行，
        # 面板存在时被 _menu_ok 跳过。改为以【树高】为全屏态信号：<700px 才点（已全屏
        # 不点，防 toggle 还原）；按钮=面板标题行右缘 27x27 真「最大化」，位置随面板移动
        # （还原态(2103,833)/全屏态(2103,62)），遍历取最右避开悬浮栏18x18被裁剪的假按钮。
        tree = self.AutoMainWin.TreeControl(AutomationId='59653')
        if tree.Exists(2):
            r = tree.BoundingRectangle
            if (r.bottom - r.top) < 700:
                maximize_btn, rightmost = None, -1
                stack = [self.AutoMainWin]
                while stack:
                    for child in stack.pop().GetChildren():
                        if child.ControlTypeName == 'ButtonControl' and child.Name == '最大化':
                            if child.BoundingRectangle.right > rightmost:
                                maximize_btn, rightmost = child, child.BoundingRectangle.right
                        stack.append(child)
                if maximize_btn:
                    maximize_btn.Click()
                grow_deadline = time.time() + 5
                while time.time() < grow_deadline:
                    r2 = tree.BoundingRectangle
                    if (r2.bottom - r2.top) >= 700:
                        break
                    time.sleep(0.3)

    def _get_sno_or_raise(self):
        """取委托号，失败重试一次；为空则读取提示框内容并报错"""
        try:
            sno = self.setPromptSno()
        except Exception:
            time.sleep(0.5)
            sno = self.setPromptSno()
        if sno == '':
            autoit.auto_it_set_option('WinDetectHiddenText', 1)
            if autoit.win_exists('提示'):
                prompt = autoit.win_get_text('提示')
                # 现金还款/直接还券：成功提示为"XX已提交"，无委托编号，视为取号成功
                if '还款操作请求已提交' in prompt and '失败' not in prompt:
                    return '还款已提交'
                lines = [line for line in prompt.split('\n') if line.strip() not in ('确认', '取消', '放弃', '')]
                msg = '\n'.join(lines)
                raise Exception(f"委托编号为空，弹框内容：{msg}")
            raise Exception("委托编号为空")
        return sno

    def click_classic_buysell(self, stkcode, price, qty, bstype, market):
        """
        经典交易页面-普通买卖下单
        :param stkcode: 证券代码
        :param price: 价格
        :param qty: 数量
        :param bstype: 交易类型 (买入/卖出)
        :return: dict {'sno': 委托编号, 'confirm_info': 交易确认弹框内容dict或None}
        """
        # 点击经典交易 + 全屏
        self.clickbuysell()
        # 点击左侧菜单
        if not self.AutoMainWin.TreeItemControl(Name=bstype).Exists(3):
            raise Exception(f"左侧菜单 {bstype} 未出现，请检查经典交易页面是否加载成功")
        self.AutoMainWin.TreeItemControl(Name=bstype).Click()
        # 点击证券代码输入框并输入代码
        self.AutoMainWin.PaneControl(AutomationId='12005').Click()
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        # 弹框判断
        self.handle_dialog(market=market)
        # 等待价格输入框出现（页面加载完成标志）
        price_control = self.AutoMainWin.EditControl(AutomationId='12006')
        if not price_control.Exists(3):
            raise Exception("价格输入框未出现，请检查证券代码是否正确")
        # 点击价格输入框并输入价格
        price_control = self.AutoMainWin.EditControl(AutomationId='12006')
        price_control.Click()
        time.sleep(0.2)
        price_control.DoubleClick()
        uiauto.SendKeys(str(price), charMode=False)
        # 点击数量输入框并输入数量
        self.AutoMainWin.EditControl(AutomationId='12007').Click()
        uiauto.SendKeys(str(qty), charMode=False)
        # 点击下单按钮
        self.AutoMainWin.ButtonControl(AutomationId='2010').Click()

        time.sleep(0.5)
        # 委托弹出框信息
        resui = self.get_uiorderinfoflash()
        # 弹框判断
        self.handle_dialog_chain()

        # 获取委托编号
        sno = self._get_sno_or_raise()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno, resui

    def click_classic_cancel(self):
        """
        经典交易页面-撤单
        """
        # 点击撤单菜单
        self.AutoMainWin.TreeItemControl(Name='撤单').Click()
        time.sleep(0.5)
        # 双击第一行数据
        table_pane = self.AutoMainWin.PaneControl(AutomationId='59649')
        list_ctrl = table_pane.ListControl()
        header = list_ctrl.GetChildren()[0]
        header_rect = header.BoundingRectangle
        pyautogui.doubleClick(header_rect.left + 50, header_rect.bottom + 13)
        time.sleep(0.5)
        # 点击第一次确认，不存在则说明没有可撤销的订单
        try:
            self.click_if_exists(automation_id='7015', required=True)
        except Exception:
            raise Exception("未检测到确认按钮，没有可撤销的订单")

        # 断言弹框文本包含"撤单已提交"
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        prompt_text = autoit.win_get_text('提示')
        assert '撤单已提交' in prompt_text, f"弹框文本不包含'撤单已提交'，实际内容：{prompt_text}"

        # 点击第二次确认
        self.click_if_exists(automation_id='7015', required=False)

    def bs_cancel_static(self, cancel_name):
        """
        经典交易页面-撤单
        """
        # 点击撤单菜单
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源')
        if cancel_name in ('全撤', '买入撤单', '撤最后一笔'):
            auto_id = random.choice(['9816', '9817', '9298'])
            self.AutoMainWin.ButtonControl(AutomationId=auto_id).Click()
            if auto_id == '9817':
                uiauto.SendKeys('{ENTER}')
        elif cancel_name in ('卖出撤单'):
            auto_id = random.choice(['9816', '9817', '9297'])
            self.AutoMainWin.ButtonControl(AutomationId=auto_id).Click()
            if auto_id == '9817':
                uiauto.SendKeys('{ENTER}')
        elif cancel_name == '买入撤单相同代码' or cancel_name == '卖出撤单相同代码':
            # 双击第一行数据
            table_pane = self.AutoMainWin.TabItemControl(Name='可撤委托', searchDepth=10)
            self.AutoMainWin.TabItemControl(Name='可撤委托', searchDepth=10).Click()
            # 获取控件
            header = self.AutoMainWin.HeaderItemControl(Name='证券名称')
            if header.Exists():
                rect = header.BoundingRectangle
                # 直接计算：X取中间，Y取底部往下30像素
                uiauto.Click(rect.left + rect.width() // 2, rect.bottom + 10)
                self.AutoMainWin.ButtonControl(Name='撤相同代码').Click()
        time.sleep(0.5)
        # 点击第一次确认，不存在则说明没有可撤销的订单
        try:
            target = self.AutoMainWin.ButtonControl(Name='确 定', searchDepth=30)
            # 2. 判断是否存在，再执行点击
            if target.Exists(2, 1):  # 等待最多2秒
                target.Click()
        except Exception:
            raise Exception("未检测到确认按钮，没有可撤销的订单")
        # 断言弹框文本包含"撤单已提交"
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        prompt_text = autoit.win_get_text('提示')
        assert '已提交' in prompt_text, f"弹框文本不包含'撤单已提交'，实际内容：{prompt_text}"
        # 点击第二次确认
        self.click_if_exists(automation_id='7015', required=False)

    def click_market_buysell(self, stkcode, price, qty, bstype, ordertype, market):
        """
        经典交易页面-市价委托-买入/卖出下单
        :param stkcode: 证券代码
        :param price: 保护现价（部分报价方式需要）
        :param qty: 数量
        :param bstype: 交易类型 (买入/卖出)
        :param ordertype: 委托方式
        :return: sno 委托编号
        """
        MARKET_NAME = {
            '0': '深圳', 'S': '深圳', '2': '深圳',  # 深A/深港通/深B
            '1': '上海', '3': '上海', '5': '上海',  # 沪A/沪B/沪港通
            '6': '京', '7': '京', 'B': '京'  # 股转A/股转B/京
        }
        market_name = MARKET_NAME.get(market, market)

        ORDERTYPE_MAP = {
            # 上海
            ('上海', '五档即成剩撤'): ['五档即成剩撤', '五档即时成交剩余撤销委托'],
            ('上海', '五档即成转限价'): ['五档即成转限价', '五档即成成交剩余转限'],
            ('上海', '对方最优价格'): ['对方最优价格', '对方最优价格委托', '对手方最优价格委托'],
            ('上海', '本方最优价格'): ['本方最优价格', '本方最优价格委托'],
            # 深圳
            ('深圳', '对方最优价格'): ['对手方最优价格委托', '对方最优价格委托', '对方最优价格'],
            ('深圳', '本方最优价格'): ['本方最优价格委托', '对方最优价格委托', '本方最优价格'],
            ('深圳', '即时成交剩撤'): ['即时成交剩余撤销委托', '即时成交剩撤'],
            ('深圳', '五档即成剩撤'): ['五档即时成交剩余撤销委托', '五档即时成交剩余撤销', '五档即成剩撤'],
            ('深圳', '全额成交或撤销'): ['全额成交或撤销委托', '全额成交或撤销'],
            # 京
            ('京', '对方最优价格'): ['对手方最优价格委托', '对方最优价格委托', '对方最优价格'],
            ('京', '本方最优价格'): ['本方最优价格委托', '本方最优价格'],
            ('京', '五档即成剩撤'): ['五档即时成交剩余撤销委托', '五档即时成交剩余撤销', '五档即成剩撤'],
            ('京', '五档即成转限价'): ['五档即成转限价', '五档即成成交剩余转限'],
        }
        # 点击经典交易 + 全屏
        self.clickbuysell()

        # 点击市价委托入口（市价买入已存在则跳过）
        if not self.AutoMainWin.TreeItemControl(Name='市价买入').Exists(1):
            ctrl = self.AutoMainWin.TreeItemControl(Name='市价委托')
            if not ctrl.Exists(5):
                raise Exception("市价委托菜单未找到，请检查经典交易页面是否加载成功")
            ctrl.Click()
            time.sleep(0.3)

        # 点击市价买入/市价卖出
        if bstype == '买入':
            self.AutoMainWin.TreeItemControl(Name='市价买入').Click()
        elif bstype == '卖出':
            self.AutoMainWin.TreeItemControl(Name='市价卖出').Click()
        else:
            raise Exception(f"交易类型 {bstype} 不支持，仅支持 买入/卖出")
        time.sleep(0.3)

        # 点击证券代码输入框并输入代码
        self.AutoMainWin.PaneControl(AutomationId='12005').Click()
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)

        # 弹框判断
        self.handle_dialog(market=market)

        # 选择报价方式

        print(f"[报价方式] market={market}({market_name}), ordertype={ordertype}")
        names = ORDERTYPE_MAP.get((market_name, ordertype))
        if not names:
            raise Exception(f"未找到报价方式映射：市场={market_name}, 委托方式={ordertype}")
        combo = self.AutoMainWin.ComboBoxControl(AutomationId='1133')
        if not self.safe_exists(combo):
            combo = self.AutoMainWin.ComboBoxControl(AutomationId='1129')
        self.select_ordertype_from_combo(combo, names)

        # 部分报价方式有保护现价输入框，有就输入价格，没有跳过
        price_control = self.AutoMainWin.EditControl(AutomationId='12006')
        if price_control.Exists(0.5):
            price_control.Click()
            time.sleep(0.2)
            price_control.DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)

        # 输入数量
        self.AutoMainWin.EditControl(AutomationId='12007').Click()
        uiauto.SendKeys(str(qty), charMode=False)

        # 点击下单按钮
        self.AutoMainWin.ButtonControl(AutomationId='2010').Click()
        time.sleep(0.5)
        # 委托弹出框信息
        resui = self.get_uiorderinfoflash()

        # 检查是否有弹框确认按钮，如果有则点击
        self.handle_dialog_chain()
        # 获取委托编号
        sno = self._get_sno_or_raise()

        self.click_if_exists(automation_id='7015', required=False)

        return sno, resui

    def tdx_aftmktentrustcancel(self, stkcode, bstype, market='1'):
        """
        经典交易-盘后委托撤单
        当委托方式=盘后定价 且 BSTYPE=买入撤单/卖出撤单 时调用
        :param stkcode: 证券代码
        :param bstype: 交易类型 (买入撤单/卖出撤单)
        :param market: 市场（上海/深圳/京）
        :return: True 撤单成功
        """
        # 点击盘后撤单（未展开则先点击盘后委托）
        if not self.AutoMainWin.TreeItemControl(Name='盘后撤单').Exists(1):
            self.AutoMainWin.TreeItemControl(Name='盘后委托').Click()
            time.sleep(0.5)

        self.AutoMainWin.TreeItemControl(Name='盘后撤单').Click()
        time.sleep(0.5)

        # 双击第一行数据
        table_pane = self.AutoMainWin.PaneControl(AutomationId='59649')
        list_ctrl = table_pane.ListControl()
        header = list_ctrl.GetChildren()[0]
        header_rect = header.BoundingRectangle
        pyautogui.doubleClick(header_rect.left + 50, header_rect.bottom + 13)
        time.sleep(0.5)

        # 点击第一次确认，不存在则说明没有可撤销的订单
        try:
            self.click_if_exists(automation_id='7015', required=True)
        except Exception:
            raise Exception("未检测到确认按钮，没有可撤销的订单")

        # 断言弹框文本包含"撤单已提交"
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        prompt_text = autoit.win_get_text('提示')
        assert '撤单已提交' in prompt_text, f"弹框文本不包含'撤单已提交'，实际内容：{prompt_text}"

        # 点击第二次确认
        self.click_if_exists(automation_id='7015', required=False)

        return True

    def click_after_hours(self, stkcode, price, qty, bstype, market='1'):
        """
        经典交易-盘后定价委托
        :param stkcode: 证券代码
        :param price: 委托价格
        :param qty: 数量
        :param bstype: 交易类型 (买入/卖出)
        :param market: 市场（上海/深圳/京）
        :return: sno 委托编号
        """
        # 点击经典交易 + 全屏
        self.clickbuysell()
        # 步骤1: 点击盘后委托（已展开则跳过）
        if not self.AutoMainWin.TreeItemControl(Name='盘后买入').Exists(1):
            self.AutoMainWin.TreeItemControl(Name='盘后委托').Click()
            time.sleep(0.5)

        # 步骤2: 根据买入/卖出配置AutomationId
        if bstype == '买入':
            tree_name = '盘后买入'
            stkcode_auto_id = '12005'
            price_auto_id = '12006'
            qty_auto_id = '12007'
            submit_auto_id = '2010'
        elif bstype == '卖出':
            tree_name = '盘后卖出'
            stkcode_auto_id = '9028'
            price_auto_id = '9702'
            qty_auto_id = '12025'
            submit_auto_id = '9704'
        else:
            raise Exception(f"交易类型 {bstype} 不支持，仅支持 买入/卖出")

        self.AutoMainWin.TreeItemControl(Name=tree_name).Click()
        time.sleep(0.5)

        # 步骤3: 输入证券代码
        self.AutoMainWin.EditControl(AutomationId=stkcode_auto_id).Click()
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        # 弹框判断
        self.handle_dialog(market=market)
        # 等待价格输入框出现
        price_control = self.AutoMainWin.EditControl(AutomationId=price_auto_id)
        if not price_control.Exists(3):
            raise Exception("价格输入框未出现，请检查证券代码是否正确")
        # 步骤4: 点击价格输入框并输入价格
        price_ctrl = self.AutoMainWin.EditControl(AutomationId=price_auto_id)
        price_ctrl.Click()
        time.sleep(0.2)
        price_ctrl.DoubleClick()
        uiauto.SendKeys(str(price), charMode=False)

        # 步骤5: 输入数量
        self.AutoMainWin.EditControl(AutomationId=qty_auto_id).Click()
        uiauto.SendKeys(str(qty), charMode=False)

        # 步骤6: 点击下单按钮
        self.AutoMainWin.ButtonControl(AutomationId=submit_auto_id).Click()
        time.sleep(0.5)
        # 委托弹出框信息
        resui = self.get_uiorderinfoflash()

        # 检查弹框确认
        self.click_if_exists(automation_id='7015', required=False)

        # 步骤7: 获取委托编号
        sno = self._get_sno_or_raise()
        self.click_if_exists(automation_id='7015', required=False)
        return sno, resui

    # -------------经典交易-双融---------------
    # 经典双融-委托方式 -> 报价方式映射（值为列表，匹配任意一个即可）
    SR_ORDERTYPE_MAP = {
        '限价委托': ['限价委托'],
        '盘后定价': ['盘后定价'],
        '五档即成转限价': ['五档即成转限价', '五档即成成交剩余转限'],
        '五档即成剩撤': ['五档即成剩撤', '五档即时成交剩余撤销委托', '五档即时成交剩余撤销'],
        '对方最优价格': ['对方最优价格', '对方最优价格委托', '对手方最优价格委托'],
        '本方最优价格': ['本方最优价格', '本方最优价格委托'],
        '即时成交剩撤': ['即时成交剩撤', '即时成交剩余撤销委托', '即时成交剩余撤销'],
        '全额成交或撤销': ['全额成交或撤销', '全额成交或撤销委托'],
    }

    # 经典双融-(业务类型, 交易类型) -> 左侧菜单名映射
    SR_MENU_MAP = {
        ('担保品', '买入'): '担保品买入',
        ('担保品', '卖出'): '担保品卖出',
        ('融资', '买入'): '融资买入',
        ('融资', '卖券还款'): '卖券还款',
        ('融资', '直接还款'): '现金还款',
        ('融券', '卖出'): '融券卖出',
        ('融券', '买券还券'): '买券还券',
        ('融券', '直接还券'): '现券还券',
    }

    def _open_sr_menu(self, busniesstype, bstype, timeout=3):
        """点击左侧菜单（菜单名由 业务类型+交易类型 决定），菜单不存在时先展开一级菜单"""
        menu_name = self.SR_MENU_MAP.get((busniesstype, bstype))
        if not menu_name:
            raise Exception(f"未找到菜单映射：业务类型={busniesstype}, 交易类型={bstype}")
        menu_item = self.AutoMainWin.TreeItemControl(Name=menu_name)
        if not menu_item.Exists(timeout):
            parent_menu = self.AutoMainWin.TreeItemControl(Name=busniesstype)
            if parent_menu.Exists(2):
                print(f"[菜单] {menu_name} 未找到，点击一级菜单 {busniesstype} 展开")
                parent_menu.Click()
            if not menu_item.Exists(timeout):
                raise Exception(f"左侧菜单 {menu_name} 未出现，请检查经典交易页面是否加载成功")
        menu_item.Click()

    def click_classic_sr_buysell(self, stkcode, ordertype, market, price, qty, bstype, securitytype, busniesstype):
        """
        经典交易页面-双融买卖下单
        覆盖业务: 担保品买入/担保品卖出、融资买入、融券卖出、卖券还款、买券还券
        :param stkcode: 证券代码
        :param ordertype: 委托方式
        :param market: 市场
        :param price: 委托价格
        :param qty: 委托数量
        :param bstype: 交易类型（买入/卖出/卖券还款/买券还券）
        :param securitytype: 证券类型
        :param busniesstype: 业务类型（担保品/融资/融券）
        :return: sno 委托编号
        """
        # 点击经典交易 + 全屏
        self.clickbuysell()
        # 点击左侧菜单（菜单名由 业务类型+交易类型 决定）
        self._open_sr_menu(busniesstype, bstype, timeout=3)
        # 1.点击证券代码输入框并输入代码
        self.AutoMainWin.EditControl(AutomationId='313').Click()
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.3)
        # 判断"请选择"弹框是否存在
        self.handle_dialog(market=market)
        # 2.先判断报价方式下拉框能不能点击
        combo = None
        for auto_id in ('274', '1133', '1129'):
            combo = self.AutoMainWin.ComboBoxControl(AutomationId=auto_id)
            if self.safe_exists(combo):
                break
        combo_clickable = False
        try:
            combo_clickable = combo.IsEnabled
        except Exception:
            pass
        if combo_clickable:
            # 能点击才查映射
            print(f"[报价方式] ordertype={ordertype}")
            ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
            if not ui_names:
                raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
            self.select_ordertype_from_combo(combo, ui_names, click_sleep=0.3)
            time.sleep(0.3)
        else:
            print("[报价方式] 下拉框不可点击，跳过")
        # 4.买入价格输入框，能点击则输入价格，不能点击不报错
        price_control = self.AutoMainWin.EditControl(AutomationId='314')
        if price_control.Exists(1):
            try:
                price_control.Click()
                time.sleep(0.2)
                price_control.DoubleClick()
                uiauto.SendKeys(str(price), charMode=False)
            except Exception:
                pass
        # 5.输入数量
        self.AutoMainWin.EditControl(AutomationId='315').Click()
        uiauto.SendKeys(str(qty), charMode=False)
        time.sleep(0.3)
        # 6.点击下单按钮
        self.trade_confirm_info = None
        self.AutoMainWin.ButtonControl(AutomationId='196').Click()
        time.sleep(0.5)
        # 委托弹出框信息
        resui = self.get_uiorderinfo()
        print(resui)
        # 7.弹框判断并点击确认，遇到委托编号结果框则停止
        self.handle_dialog_chain()
        # 8.获取委托编号
        time.sleep(0.3)
        sno = self._get_sno_or_raise()

        self.click_if_exists(automation_id='7015', required=False)
        return {'sno': sno, 'confirm_info': self.trade_confirm_info, 'resui': resui}

    def click_classic_sr_repay(self, stkcode, ordertype, market, price, qty, bstype, securitytype, busniesstype):
        """
        经典交易页面-双融直接还款/直接还券下单
        覆盖业务: 直接还款(现金还款)、直接还券(现券还券)
        :param stkcode: 证券代码（现金还款可为空）
        :param ordertype: 委托方式
        :param market: 市场
        :param price: 委托价格
        :param qty: 委托数量
        :param bstype: 交易类型（直接还款/直接还券）
        :param securitytype: 证券类型
        :param busniesstype: 业务类型（融资/融券）
        :return: dict {'sno': 委托编号, 'confirm_info': 交易确认弹框内容dict或None}
        """
        # 1. 点击经典交易 + 全屏
        self.clickbuysell()
        # 2. 点击左侧菜单
        self._open_sr_menu(busniesstype, bstype, timeout=2)
        # 3. 判断有没有证券代码输入框，有就点击输入
        code_ctrl = self.AutoMainWin.EditControl(AutomationId='313')
        if code_ctrl.Exists(0.3) and stkcode:
            code_ctrl.Click()
            uiauto.SendKeys(stkcode, charMode=False)
            self.handle_dialog(market=market)
            # 4. 输入数量
            self.AutoMainWin.EditControl(AutomationId='315').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            time.sleep(0.3)
            # 5. 点击下单按钮
            self.trade_confirm_info = None
            self.AutoMainWin.ButtonControl(AutomationId='196').Click()
            time.sleep(0.3)
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # 6. 弹框判断并点击确认，遇到委托编号结果框则停止
            self.handle_dialog()
            # 7. 获取委托编号
            time.sleep(0.3)
            sno = self._get_sno_or_raise()
            # 8. 点击sno弹框确认
            self.click_if_exists(automation_id='7015', required=False)
            return {'sno': sno, 'confirm_info': self.trade_confirm_info, 'resui': resui}

    def click_classic_sr_withdraw(self):
        """
        经典交易页面-双融撤单
        :return: True 撤单成功
        """
        # 点击撤单
        self.AutoMainWin.TreeItemControl(Name='撤单').Click()

        # 双击第一行数据
        table_pane = self.AutoMainWin.PaneControl(AutomationId='59649')
        list_ctrl = table_pane.ListControl()
        header = list_ctrl.GetChildren()[0]
        header_rect = header.BoundingRectangle
        pyautogui.doubleClick(header_rect.left + 50, header_rect.bottom + 13)
        time.sleep(0.3)

        # 点击第一次确认，不存在则说明没有可撤销的订单
        try:
            self.click_if_exists(automation_id='7015', required=True)
        except Exception:
            raise Exception("未检测到确认按钮，没有可撤销的订单")

        # 断言弹框文本包含"撤单已提交"
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        prompt_text = autoit.win_get_text('提示')
        assert '撤单已提交' in prompt_text, f"弹框文本不包含'撤单已提交'，实际内容：{prompt_text}"

        # 点击第二次确认
        self.click_if_exists(automation_id='7015', required=False)

        return True

    def _get_prompt_text_wchannel(self):
        """读取"提示"窗口正文全文（pywin32 W通道逐个子控件读取），
        返回含业务关键字的子控件文本；autoit对正文读取为乱码，W通道(Unicode)可正常读出。
        读不到返回''。合同号/委托编号可直接对该文本正则提取"""
        try:
            import win32gui
            if not autoit.win_exists('提示'):
                return ''
            hwnd = autoit.win_get_handle('提示')
            children = []

            def _cb(h, _):
                children.append(h)
                return True

            win32gui.EnumChildWindows(hwnd, _cb, None)
            for h in children:
                txt = win32gui.GetWindowText(h)
                if txt and ('合同号' in txt or '委托' in txt or '失败' in txt
                            or '原因' in txt or '提交' in txt or '流水号' in txt):
                    return txt
        except Exception:
            pass
        return ''

    def tdx_flashbuysell_sr(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        双融闪电下单
        """
        # 点击面板
        self.AutoMainWin.PaneControl(AutomationId='59648').Click()
        # 输入证券代码
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(1)
        # 双形态下单按钮：(业务类型, 交易类型) -> (形态A直接按钮id, 菜单主索引, 菜单子索引)
        # 形态A：页面直接显示按钮(ButtonControl)；形态B：右键五档走上下文菜单(MenuItemControl)
        # 注意：右键菜单项AutoId每次打开菜单会+1(动态分配)，菜单按【位置索引】定位
        # 主菜单索引: 0=买入 1=卖出 2=融买 3=融卖 4=还款/还券父行; 子菜单索引: 0=买还 1=卖还（实测顺序）
        btn_map = {
            ('担保品', '买入'): ('5091', 0, None),
            ('担保品', '卖出'): ('5111', 1, None),
            ('融资', '买入'): ('5191', 2, None),
            ('融券', '卖出'): ('5204', 3, None),
            ('融资', '卖券还款'): ('5251', 4, 1),
            ('融券', '买券还券'): ('5230', 4, 0),
        }
        btn_cfg = btn_map.get((busniesstype, bstype))
        if not btn_cfg:
            raise Exception(f"业务类型[{busniesstype}]+交易类型[{bstype}]无对应下单按钮")
        direct_id, menu_index, sub_index = btn_cfg

        # 形态A：定位固定id的买入
        btn_ctrl = self.AutoMainWin.ButtonControl(AutomationId=direct_id)
        if btn_ctrl.Exists(1):
            btn_ctrl.Click()
            time.sleep(0.5)
        else:
            # 形态B：右键五档 → 上下文菜单按位置索引点击（0=买入 1=卖出 2=融买 3=融卖 4=还款/还券父行，子菜单0=卖还 1=买还）
            menu = self._open_flash_context_menu_sr()
            items = [c for c in menu.GetChildren() if c.ControlTypeName == 'MenuItemControl']
            if menu_index == 4:
                # 还款/还券在二级子菜单：悬停父行(索引4)展开子菜单再点
                prect = items[4].BoundingRectangle
                mouse.move(coords=((prect.left + prect.right) // 2, (prect.top + prect.bottom) // 2))
                time.sleep(1)
                submenu = self._find_flash_submenu_sr(menu)
                sub_items = [c for c in submenu.GetChildren() if c.ControlTypeName == 'MenuItemControl']
                sub_items[sub_index].Click()
            else:
                items[menu_index].Click()
            time.sleep(0.5)

        # 根据委托方式选择报价方式（参考经典双融：SR_ORDERTYPE_MAP映射 ）；下拉框不可点击时跳过不报错
        ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
        if not ui_names:
            raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
        combo = self.AutoMainWin.ComboBoxControl(Name='报价方式')
        try:
            clickable = self.safe_exists(combo) and combo.IsEnabled
        except Exception:
            clickable = False
        if not clickable:
            print("[双融闪电下单] 报价方式下拉框不可点击，跳过")
        else:
            self.select_ordertype_from_combo(combo, ui_names, click_sleep=0.3)
            time.sleep(0.3)

        # 输入委托价格（限价输入框：不同业务表单id不同——闪电面板12006/经典布局314，
        # 可输入才输入，不能输入跳过不报错）
        price_control = None
        for auto_id in ('12006', '314'):
            ctrl = self.AutoMainWin.EditControl(AutomationId=auto_id)
            if ctrl.Exists(2):
                price_control = ctrl
                break
        try:
            if price_control is not None and price_control.IsEnabled:
                price_control.DoubleClick()
                pywinauto.keyboard.send_keys('{DEL}')
                uiauto.SendKeys(str(price), charMode=False)
                time.sleep(0.3)
        except Exception:
            pass
        # 输入数量（必填：先双击选中清空框内自带默认值0，再输入）
        # 数量框id随业务表单不同——闪电面板12007/融资买入等经典布局315，逐个尝试定位
        qty_control = None
        for auto_id in ('12007', '315'):
            ctrl = self.AutoMainWin.EditControl(AutomationId=auto_id)
            if ctrl.Exists(2):
                qty_control = ctrl
                break
        if qty_control is None:
            raise Exception("未找到数量输入框(12007/315)，下单面板可能未打开")
        qty_control.DoubleClick()
        pywinauto.keyboard.send_keys('{DEL}')
        uiauto.SendKeys(str(qty), charMode=False)
        time.sleep(0.3)

        # 点击下单按钮
        self.trade_confirm_info = None
        self.AutoMainWin.ButtonControl(AutomationId='1').Click()
        time.sleep(0.5)
        # 委托弹出框信息
        resui = self.get_uiorderinfo()

        # 处理交易确认弹框（如出现，点击确认后才会弹合同号提示框）
        self.handle_dialog(market=market)
        time.sleep(0.5)
        # 提示框取号：先走原setPromptSno提取（异常报错弹框可能使其越界，套保护）；
        # 提取不到时W通道读一次正文：从正文提取编号，提取不到再按内容区分"异常报错弹框"
        try:
            sno = self.setPromptSno()
        except Exception:
            sno = ''
        tip_text = ''
        if sno == '':
            tip_text = self._get_prompt_text_wchannel()
            m = re.search(r'(?:合同号是|委托编号为?|流水号)[:：]?\s*(\d+)', tip_text)
            if m:
                sno = m.group(1)
        if sno == '':
            time.sleep(0.3)
            if tip_text and ('失败' in tip_text or '证券系统返回的原因' in tip_text
                             or '禁止委托' in tip_text):
                raise Exception(f"委托失败，弹框内容：{tip_text}")
            if tip_text:
                raise Exception(f"提示框未提取到合同号/委托编号，弹框内容：{tip_text}")
            raise Exception("提示框未提取到合同号/委托编号")
        # 关闭提示框
        time.sleep(0.3)
        self.click_if_exists(automation_id='7015', required=False)
        return sno, self.trade_confirm_info, resui

    # 五档卖一锚点列表（相对容器59648矩形：(右缘内偏移, 顶部下偏移)），按机器逐个尝试：
    FLASH_SR_SELL1_OFFSETS = [
        (250, 200),  # 测试机校准值
        (160, 140),  # 服务器卖一
        (160, 160),  # 服务器买一
    ]

    def _open_flash_context_menu_sr(self):
        pane = self.AutoMainWin.PaneControl(AutomationId='59648', ClassName='Afx:00400000:300b')
        if not pane.Exists(3):
            raise Exception("未找到行情容器Pane 59648，无法右键五档")
        rect = pane.BoundingRectangle
        for dx, dy in self.FLASH_SR_SELL1_OFFSETS:
            mouse.right_click(coords=(rect.right - dx, rect.top + dy))
            time.sleep(0.6)
            # 枚举所有#32768菜单
            menus = []
            for parent in (uiauto.GetRootControl(), self.AutoMainWin):
                try:
                    menus += [c for c in parent.GetChildren()
                              if c.ControlTypeName == 'MenuControl' and c.ClassName == '#32768']
                except Exception:
                    pass
            # 逐个验签，命中交易菜单即返回
            for m in menus:
                items = [c for c in m.GetChildren() if c.ControlTypeName == 'MenuItemControl']
                if 18 <= len(items) <= 22:
                    aid = items[0].AutomationId
                    if aid.isdigit() and 5050 <= int(aid) <= 5150:
                        print(f"[双融闪电下单] 五档卖一锚点命中: (right-{dx}, top+{dy})")
                        return m
            # 未命中：有弹框先关闭，否则下一锚点的右键会点在残留弹框内容上
            if menus:
                uiauto.SendKeys('{Esc}')
                time.sleep(0.5)
        raise Exception("五档卖一买一均无行情")

    def _find_flash_submenu_sr(self, main_menu):
        """找二级子菜单：Class=#32768 但不是主菜单的那个"""
        main_rect = main_menu.BoundingRectangle
        for parent in (uiauto.GetRootControl(), self.AutoMainWin):
            try:
                for c in parent.GetChildren():
                    if c.ControlTypeName == 'MenuControl' and c.ClassName == '#32768':
                        r = c.BoundingRectangle
                        if (r.left, r.top, r.right, r.bottom) != (main_rect.left, main_rect.top,
                                                                  main_rect.right, main_rect.bottom):
                            return c
            except Exception:
                continue
        return None

    def tdx_newbuysell(self, stkcode, ordertype, price, qty, bstype):
        """
        经典交易页面-新三板买卖
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击经典交易并最大化
        self.clickbuysell()
        # 单击新三板tap
        for i in range(3):
            if bstype.find('大宗') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newbuydz.png", confidence=0.7):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newbuydz.png",
                                                             confidence=0.7)
                    sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newselldz.png",
                                                              confidence=0.7)
                    if bstype.find('卖出') > -1:
                        pyautogui.click(sellicon)
                    else:
                        pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='新三板交易').Click()
            elif bstype.find('可转债') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newbuykzz.png", confidence=0.7):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newbuykzz.png",
                                                             confidence=0.7)
                    sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newsellkzz.png",
                                                              confidence=0.7)
                    if bstype.find('卖出') > -1:
                        pyautogui.click(sellicon)
                    else:
                        pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='新三板交易').Click()
            else:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newbuy.png", confidence=0.7):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newbuy.png",
                                                             confidence=0.7)
                    sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\newsell.png",
                                                              confidence=0.7)
                    if bstype.find('卖出') > -1:
                        pyautogui.click(sellicon)
                    else:
                        pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='新三板交易').Click()
        if bstype.find('大宗') > -1 or bstype.find('可转债') > -1:
            self.tdx_newbuyselldz(stkcode, price, qty)
            # 获取最大可买/可卖
            maxqtyui = pubfun.get_num_value(self.AutoMainWin.TextControl(AutomationId='2022').Name)
            # print("UI最大可买卖值:",maxqtyui)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(Name='下  单').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            self.AutoMainWin.ButtonControl(Name='买入交易确认').Click()
            time.sleep(0.5)
        else:
            # 输入证券代码
            self.AutoMainWin.EditControl(Name='证券代码:').Click()
            uiauto.SendKeys(str(stkcode), charMode=False)
            # 选择报价方式AfxWnd42
            dataprepare.select_ordertype_new(ordertype)
            # 输入委托价格
            self.AutoMainWin.EditControl(Name='委托价格:').DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)
            # 买入数量
            if bstype.find('卖出') > -1:
                self.AutoMainWin.EditControl(Name='卖出数量:').Click()
            else:
                self.AutoMainWin.EditControl(Name='买入数量:').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 获取最大可买/可卖
            maxqtyui = pubfun.get_num_value(self.AutoMainWin.TextControl(AutomationId='1136').Name)
            # print("UI最大可买卖值:",maxqtyui)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(Name='下单').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            self.AutoMainWin.ButtonControl(Name='确认').Click()
            time.sleep(0.5)
        # 获取委托编号
        prompt = self.setPromptSnodz()
        sno = prompt[0]
        sno = sno.replace('是:', '')
        promptinfo = prompt[1]
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print(sno, maxqtyui, promptinfo)
        return sno, maxqtyui, promptinfo

    def tdx_Classicbigbuysell(self, stkcode, ordertype, price, qty, bstype, market, xstype):
        """
        经典交易页面-大宗买卖
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击经典交易并最大化
        self.clickbuysell()
        time.sleep(1)
        # 单击大宗交易tap
        bigicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bigbuysell.png", confidence=0.8)
        pyautogui.click(bigicon)
        time.sleep(1)
        pyautogui.moveTo(bigicon.x + 150, bigicon.y)
        buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bigbuy.png", confidence=0.8)
        sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bigsell.png", confidence=0.8)
        planbuyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\planbuyicon.png", confidence=0.8)
        if bstype.find('大宗卖出') > -1:
            pyautogui.click(buyicon.x, buyicon.y + 12)
        elif bstype.find('大宗买入') > -1:
            pyautogui.click(buyicon)
        elif bstype.find('大宗意向买入') > -1:
            pyautogui.click(planbuyicon)
        elif bstype.find('大宗意向卖出') > -1:
            pyautogui.click(planbuyicon.x, planbuyicon.y + 12)

        if bstype.find('意向') == -1:
            self.tdx_bigbuysell(stkcode, price, qty, market, xstype)
            # 获取最大可买/可卖
            if bstype.find('买') > -1:
                qtyname = self.AutoMainWin.TextControl(AutomationId='2022').Name
            else:
                qtyname = self.AutoMainWin.TextControl(AutomationId='2065').Name
            maxqtyui = pubfun.get_num_value(qtyname)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(AutomationId='2010').Click()
            time.sleep(0.5)
            # 关联提示
            if autoit.win_exists('关联关系大宗交易合规承诺书'):
                self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
            # 大宗合规
            if autoit.win_exists('大宗交易买入合规承诺书'):
                self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
            if autoit.win_exists('大宗交易卖出合规承诺书'):
                self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfodz()
            time.sleep(0.5)
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            # self.AutoMainWin.ButtonControl(Name='买入交易确认').Click()
            self.AutoMainWin.ButtonControl(AutomationId='7015').Click()
            time.sleep(0.5)
        else:
            self.tdx_bigplanbuysell(stkcode, price, qty, market)
            # 获取最大可买/可卖
            if bstype.find('买') > -1:
                qtyname = self.AutoMainWin.TextControl(AutomationId='2022').Name
            else:
                qtyname = self.AutoMainWin.TextControl(AutomationId='2065').Name
            maxqtyui = pubfun.get_num_value(qtyname)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(AutomationId='2010').Click()
            time.sleep(0.5)
            # 关联提示
            if autoit.win_exists('关联关系大宗交易合规承诺书'):
                self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
            # 大宗合规
            if autoit.win_exists('大宗交易买入合规承诺书'):
                self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
            if autoit.win_exists('大宗交易卖出合规承诺书'):
                self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfodz()
            time.sleep(0.5)
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            # self.AutoMainWin.ButtonControl(Name='买入交易确认').Click()
            self.AutoMainWin.ButtonControl(AutomationId='7015').Click()
            time.sleep(0.5)

        # 获取委托编号
        prompt = self.setPromptSnodz()
        sno = prompt[0]
        promptinfo = prompt[1]
        # sno = sno.replace('是:','')
        if self.AutoMainWin.ButtonControl(Name='确认').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        else:
            self.AutoMainWin.ButtonControl(AutomationId='9032').Click()

        return sno, maxqtyui, resui, promptinfo

    def tdx_newbuyselldz(self, stkcode, price, qty):
        '''大宗买UI'''
        print('****大宗买Ui*****')
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 输入证券代码
        self.AutoMainWin.EditControl(AutomationId='12005').Click()
        uiauto.SendKeys(str(stkcode), charMode=False)
        # 京A风险提示弹出框确认按钮
        if self.AutoMainWin.ButtonControl(Name='确 定').Exists(1):
            self.AutoMainWin.ButtonControl(Name="确 定").Click()
        # 输入价格
        self.AutoMainWin.EditControl(AutomationId='12006').Click()
        uiauto.SendKeys(str(price), charMode=False)
        # 输入数量
        self.AutoMainWin.EditControl(AutomationId='12007').Click()
        uiauto.SendKeys(str(qty), charMode=False)
        # 输入对方股东
        self.AutoMainWin.EditControl(AutomationId='12014').Click()
        uiauto.SendKeys(str('1'), charMode=False)
        # 输入对方席位
        self.AutoMainWin.EditControl(AutomationId='12013').Click()
        uiauto.SendKeys(str('1'), charMode=False)
        # 输入约定序号
        self.AutoMainWin.EditControl(AutomationId='12011').Click()
        uiauto.SendKeys(str('1'), charMode=False)

    def tdx_bigbuysell(self, stkcode, price, qty, market, xstype):
        '''大宗买UI'''
        print('****大宗买Ui*****')
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 输入证券代码
        self.AutoMainWin.EditControl(AutomationId='12005').Click()
        uiauto.SendKeys(str(stkcode), charMode=False)
        time.sleep(0.5)
        # 选择市场
        if self.AutoMainWin.ButtonControl(AutomationId='991').Exists(1):
            if market == '1':
                self.AutoMainWin.ButtonControl(AutomationId="992").Click()
            else:
                self.AutoMainWin.ButtonControl(AutomationId="991").Click()
        # 行情服务器未运行
        if self.AutoMainWin.ButtonControl(AutomationId='7015').Exists(1):
            self.AutoMainWin.ButtonControl(AutomationId="7015").Click()
        if self.AutoMainWin.ButtonControl(Name='确定').Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 京A风险提示弹出框确认按钮
        if self.AutoMainWin.ButtonControl(Name='确 定').Exists(1):
            self.AutoMainWin.ButtonControl(Name="确 定").Click()
        # 输入价格
        self.AutoMainWin.EditControl(AutomationId='12006').DoubleClick()
        uiauto.SendKeys(str(price), charMode=False)
        time.sleep(0.5)

        # 输入数量
        self.AutoMainWin.EditControl(AutomationId='12007').Click()
        uiauto.SendKeys(str(qty), charMode=False)
        # 是否受限
        if '非受限' not in xstype:
            # 受限
            self.AutoMainWin.ComboBoxControl(AutomationId='9428').Click()
            time.sleep(0.3)
            self.AutoMainWin.ListItemControl(Name='受限股份').Click()
        if '大股东' in xstype:
            # 大股东其他受限
            self.AutoMainWin.ComboBoxControl(AutomationId='12017').Click()
            time.sleep(0.3)
            self.AutoMainWin.ListItemControl(Name='是').Click()
        # 输入对方股东
        if self.AutoMainWin.EditControl(AutomationId='12014').Exists(1):
            self.AutoMainWin.EditControl(AutomationId='12014').Click()
            uiauto.SendKeys(str('1'), charMode=False)
        # 输入对方席位
        xiwei = pubfun.get_num_value(self.AutoMainWin.TextControl(AutomationId='8091').Name)
        self.AutoMainWin.EditControl(AutomationId='12013').Click()
        uiauto.SendKeys(xiwei, charMode=False)
        # 输入约定序号
        num = random.randint(1, 100)
        self.AutoMainWin.EditControl(AutomationId='12011').Click()
        uiauto.SendKeys(str(num), charMode=False)
        # 是否关联
        if '无关联' not in xstype:
            # 有关联
            self.AutoMainWin.CheckBoxControl(AutomationId='2260').Click()

    def tdx_bigplanbuysell(self, stkcode, price, qty, market):
        '''大宗买UI'''
        print('****大宗买Ui*****')
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 输入证券代码
        self.AutoMainWin.EditControl(AutomationId='12005').Click()
        uiauto.SendKeys(str(stkcode), charMode=False)
        time.sleep(0.5)
        # 选择市场
        if self.AutoMainWin.ButtonControl(AutomationId='991').Exists(1):
            if market == '1':
                self.AutoMainWin.ButtonControl(AutomationId="992").Click()
            else:
                self.AutoMainWin.ButtonControl(AutomationId="991").Click()
        # 行情服务器未运行
        if self.AutoMainWin.ButtonControl(AutomationId='7015').Exists(1):
            self.AutoMainWin.ButtonControl(AutomationId="7015").Click()
        if self.AutoMainWin.ButtonControl(Name='确定').Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 京A风险提示弹出框确认按钮
        if self.AutoMainWin.ButtonControl(Name='确 定').Exists(1):
            self.AutoMainWin.ButtonControl(Name="确 定").Click()
        # 输入价格
        self.AutoMainWin.EditControl(AutomationId='12006').DoubleClick()
        uiauto.SendKeys(str(price), charMode=False)

        # 输入数量
        self.AutoMainWin.EditControl(AutomationId='12007').Click()
        uiauto.SendKeys(str(qty), charMode=False)

        # 输入联系信息
        self.AutoMainWin.EditControl(AutomationId='12013').Click()
        uiauto.SendKeys(str('1'), charMode=False)
        self.AutoMainWin.EditControl(AutomationId='12011').Click()
        uiauto.SendKeys(str('1'), charMode=False)

    def tdx_neworder(self, type):
        """
        经典交易页面-新三板当日委托
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 单击当日委托
        if type == '成交':
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\cjnew.png", confidence=0.8)
            pyautogui.click(todayordericon)
        elif type == '持仓':
            allholdingicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ccicon.png",
                                                            confidence=0.7)
            pyautogui.click(allholdingicon)
        elif type == '北交所委托':
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsorder.png",
                                                            confidence=0.8)
            pyautogui.click(todayordericon)
        elif type == '北交所成交':
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjscj.png", confidence=0.9)
            pyautogui.click(todayordericon)
        else:
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\todaynew.png",
                                                            confidence=0.7)
            pyautogui.click(todayordericon)
        time.sleep(1)
        # 排序ordersno.png
        if type.find('委托') > -1:
            ordersnoicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ordersno.png",
                                                          confidence=0.7)
            for i in range(3):
                time.sleep(1)
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\dxordersno.png"):
                    break
                else:
                    pyautogui.click(ordersnoicon)
        else:
            pass
        # 单击保存图标
        self.AutoMainWin.ButtonControl(Name='输 出').Click()
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='确  定').Click()
        # txt弹出关闭
        # self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        # self.txt.ButtonControl(Name='关闭').Click()
        closeicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\close.png", confidence=0.9)
        pyautogui.click(closeicon)

    def tdx_bjsbuysell(self, stkcode, ordertype, price, qty, bstype):
        """
        经典交易页面-北交所买卖
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击平面交易并最大化
        self.clickbuysell()
        maxqtyui = ''
        resui = ''
        # 单击北交所tap
        for i in range(3):
            if bstype.find('大宗') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsdzbuy.png", confidence=0.7):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsdzbuy.png",
                                                             confidence=0.8)
                    sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsdzsell.png",
                                                              confidence=0.75)
                    if bstype.find('卖出') > -1:
                        # 识别有问题，检索卖出时总是会点买入
                        pyautogui.click(sellicon.x, sellicon.y + 15)
                        print('BJ大宗卖出')
                    else:
                        pyautogui.click(buyicon)
                        print('BJ大宗买入')
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='北交所').Click()
                    pyautogui.move(200, 50, 0.3)
                    time.sleep(1)


            elif bstype == '新股申购':
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsxgsg.png", confidence=0.7):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsxgsg.png",
                                                             confidence=0.8)
                    pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='北交所').Click()
            else:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsbuy.png", confidence=0.8):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjsbuy.png",
                                                             confidence=0.8)
                    sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjssell.png",
                                                              confidence=0.8)
                    if bstype.find('卖出') > -1:
                        pyautogui.click(sellicon)
                    else:
                        pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='北交所').Click()
        if bstype.find('大宗') > -1:
            self.tdx_newbuyselldz(stkcode, price, qty)
            self.AutoMainWin.ButtonControl(Name='下  单').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            if bstype.find('卖出') > -1:
                self.AutoMainWin.ButtonControl(Name='卖出交易确认').Click()
                time.sleep(0.5)
            else:
                self.AutoMainWin.ButtonControl(Name='买入交易确认').Click()
                time.sleep(0.5)
        elif bstype == '新股申购':
            # 选择代码双击
            self.AutoMainWin.TextControl(Name='889606').DoubleClick()
            # 输入数量
            self.AutoMainWin.EditControl(Name='委托数量:').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(Name='下单').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        else:
            # 输入证券代码
            self.AutoMainWin.EditControl(Name='证券代码:').Click()
            uiauto.SendKeys(str(stkcode), charMode=False)
            # uiauto.SendKeys('835185', charMode=False)
            # 京A风险提示弹出框确认按钮
            if self.AutoMainWin.ButtonControl(Name='确 定').Exists(1):
                self.AutoMainWin.ButtonControl(Name="确 定").Click()
            # 选择报价方式AfxWnd42
            dataprepare.select_ordertype_new(ordertype)
            # 输入委托价格
            # self.AutoMainWin.EditControl(AutomationID='12006').Click()
            self.AutoMainWin.EditControl(Name='委托价格:').DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)
            # uiauto.SendKeys('11.11',charMode=False)
            # 买入数量
            if bstype.find('卖出') > -1:
                self.AutoMainWin.EditControl(Name='卖出数量:').Click()
            else:
                self.AutoMainWin.EditControl(Name='买入数量:').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 获取最大可买/可卖
            maxqtyui = pubfun.get_num_value(self.AutoMainWin.TextControl(AutomationId='1136').Name)
            # print("UI最大可买卖值:",maxqtyui)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(Name='下单').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            self.AutoMainWin.ButtonControl(Name='确认').Click()
            time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSno()
        sno = sno.replace('是:', '')
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print(sno, maxqtyui, resui)
        return sno, maxqtyui, resui

    def tdx_withdrawnew(self):
        '''
        经典交易界面，新三板等撤单
        '''
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 单击当日委托
        todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\todaynew.png", confidence=0.7)
        pyautogui.click(todayordericon)
        time.sleep(1)
        # 排序ordersno.png
        ordersnoicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ordersno.png", confidence=0.7)
        for i in range(3):
            time.sleep(1)
            if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\dxordersno.png"):
                break
            else:
                pyautogui.click(ordersnoicon)
        dxordersno = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\dxordersno.png", confidence=0.9)
        time.sleep(1)
        # 单击第一个撤单
        pyautogui.doubleClick(dxordersno[0] + 0, dxordersno[1] + 15)
        time.sleep(0.5)
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print("------撤单完成-----")
        time.sleep(1)
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='刷新').Click()
        time.sleep(1)
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='刷新').Click()

    def read_txt_entrustnew(self, sno, market):
        """
        获取excel-UI当日委托数据-新三板
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + '_' + market + '委托查询' + '.txt'
        # filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' '+market+'委托查询' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(2, row_num):
            row_value = data.loc[i].values
            print(row_value[0])
            data = row_value[0].replace(' ', '<>')
            data = data.replace("><", '')
            row_value = data.split('<>')
            # print(row_value)
            if row_value[7] == sno:
                resp['委托日期'] = row_value[0]
                resp['委托时间'] = row_value[1].replace(':', '')
                resp["证券代码"] = row_value[2]
                resp["证券名称"] = row_value[3].replace(' ', '')
                resp["买卖标志"] = str(row_value[4])
                resp["委托价格"] = str(row_value[5])
                resp["委托数量"] = str(row_value[6])
                resp["委托编号"] = str(row_value[7])
                resp["成交数量"] = str(row_value[8])
                resp["成交金额"] = str(row_value[9])
                resp["成交均价"] = str(row_value[10])
                resp["撤单数量"] = str(row_value[11])
                resp["状态说明"] = str(row_value[12])
                resp["撤单标志"] = str(row_value[13])
                resp["股东代码"] = str(row_value[14])
                resp["资金账户"] = str(row_value[15])
                resp["交易市场"] = str(row_value[16])
                break
            else:
                print('没有找到委托编号相同的数据')
        print('*** UI当日委托 ***:', resp)
        return resp

    def get_today_entrust_from_txt(self, sno):
        entrust_list = []
        txt_path = EXPORT_PATH + time.strftime("%Y%m%d") + ' ' + '当日委托' + '.txt'
        with open(txt_path, "r", encoding="gb18030") as f:
            for line in f:
                line = line.strip()
                # 过滤分割线、表头、空行
                if not line or "委托时间" in line or "----" in line:
                    continue
                # 按空白分割，固定列顺序
                cols = line.split()
                entrust_time = cols[0]
                entrust_no = cols[1]  # 委托编号
                report_no = cols[2]
                stk_code = cols[3]  # 证券代码
                stk_name = cols[4]
                buy_sell_flag = cols[5]  # 买卖标志
                price = cols[7]  # 价格
                qty = cols[8]  # 数量
                entrust_list.append({
                    "entrust_no": entrust_no,
                    "stk_code": stk_code,
                    "buy_sell_flag": buy_sell_flag,
                    "entrust_time": entrust_time,
                    "qty": qty,
                    "price": price
                })
        # 根据委托编号查找
        for item in entrust_list:
            if item["entrust_no"] == sno:
                print(item)
                return item
        # 找不到抛出异常，pytest执行直接失败
        raise AssertionError(f"未找到委托编号：{sno}")

    def read_txt_matchnew(self, sno, market):
        """
        获取excel-UI当日成交数据-新三板
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + '_' + market + '当日成交查询' + '.txt'
        # filename = EXPORT_PATH + time.strftime("%Y%m%d")+ ' '+market+ '当日成交查询' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(2, row_num):
            row_value = data.loc[i].values
            # print(row_value[0])
            data = row_value[0].replace(' ', '<>')
            data = data.replace("><", '')
            row_value = data.split('<>')
            print(row_value)
            if row_value[0] == sno:
                resp['委托编号'] = row_value[0]
                resp['申报合同序号'] = row_value[1]
                resp["证券代码"] = row_value[2]
                resp["证券名称"] = row_value[3].replace(' ', '')
                resp["买卖标志"] = str(row_value[4])
                resp["描述"] = str(row_value[5])
                resp["委托价格"] = str(row_value[6])
                resp["委托数量"] = str(row_value[7])
                resp["成交价格"] = str(row_value[8])
                resp["成交数量"] = str(row_value[9])
                resp["成交金额"] = ('%.2f' % float(str(row_value[10])))
                resp["成交时间"] = str(row_value[11]).replace(':', '')
                resp["成交类型"] = str(row_value[12])
                resp["股东代码"] = str(row_value[13])
                resp["交易市场"] = str(row_value[14])
                resp["成交编号"] = str(row_value[15])
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日成交 ***:', resp)
        return resp

    def read_txt_allholdingnew(self, stkcode):
        """
        获取excel-UI当日成交数据-新三板
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + '_资金股份查询' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        print(stkcode)
        for i in range(0, row_num):
            row_value = data.loc[i].values
            if i == 0:
                list = row_value[0]
                resp['余额'] = list[list.find("余额:") + len("余额:"):].split()[0]
                resp['可用'] = list[list.find("可用:") + len("可用:"):].split()[0]
                resp['参考市值'] = list[list.find("参考市值:") + len("参考市值:"):].split()[0]
                resp['资产'] = list[list.find("资产:") + len("资产:"):].split()[0]
                resp['盈亏'] = list[list.find("盈亏:") + len("盈亏:"):].split()[0]
                # print(resp)
            if i == row_num - 1:
                row_value = str(row_value).replace(' ', '<>')
                list = row_value.replace("><", '')
                row_value = list.split('<>')
                row_value[0] = row_value[0].replace("['", '').replace(' ', '')
                stkcode = stkcode.replace(' ', '')
                if row_value[0] == stkcode:
                    resp['证券代码'] = row_value[0]
                    resp['证券名称'] = row_value[1].replace(' ', '')
                    resp["证券数量"] = row_value[2]
                    resp["可卖数量"] = row_value[3]
                    resp["最新价"] = str(row_value[4])
                    resp["最新市值"] = str(row_value[5])
                    resp["成本价"] = str(row_value[6])
                    resp["成本金额"] = ('%.2f' % float(str(row_value[9])))
                    resp["参考盈亏"] = ('%.2f' % float(str(row_value[10])))
                    resp["盈亏比例"] = str(row_value[11])
                    resp["买入冻结"] = str(row_value[12])
                    resp["卖出冻结"] = str(row_value[13])
                    resp["在途买入"] = str(row_value[14])
                    resp["在途卖出"] = str(row_value[15])
                    resp["股东代码"] = str(row_value[16])
                    break
                else:
                    print('没有找到证券代码相同的数据')
        print('*** UI持仓 ***:', resp)
        return resp

    def tdx_gs_sh(self, stkcode, price, qty, bstype, ydid, jstype):
        """
        经典交易页面-上海债券固收买卖
        """
        # 定义全局变量
        maxqtyui = ''
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击平面交易并最大化
        self.clickbuysell()
        time.sleep(2)
        # 单击固收tap
        self.AutoMainWin.TreeItemControl(Name="查询").Click()
        time.sleep(0.3)
        self.AutoMainWin.TreeItemControl(Name='上海债券固收交易').Click()
        for i in range(3):
            if bstype.find('协商成交') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xscjbuy.png", confidence=0.8):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xscjbuy.png",
                                                             confidence=0.8)
                    sellicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xscjsell.png",
                                                              confidence=0.8)
                    if bstype.find('卖出') > -1:
                        pyautogui.click(buyicon.x, buyicon.y + 12)
                    else:
                        pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='上海债券固收交易').Click()
            elif bstype.find('股') > -1 or bstype.find('回售') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\zghghs.png", confidence=0.8):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\zghghs.png",
                                                             confidence=0.8)
                    pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='上海债券固收交易').Click()

            elif bstype.find('点击成交') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\shxqxjsb.png", confidence=0.8):
                    self.AutoMainWin.TreeItemControl(Name='点击成交申报').Click()
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='上海债券固收交易').Click()
            elif bstype.find('现券询价') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\shxqxjsb.png", confidence=0.8):
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\shxqxjsb.png",
                                                             confidence=0.8)
                    if bstype.find('申报') > -1:
                        print('申报')
                        self.AutoMainWin.TreeItemControl(Name='上海现券询价申报').Click()
                        # pyautogui.click(buyicon)
                    elif bstype.find('报价') > -1:
                        self.AutoMainWin.TreeItemControl(Name='上海现券询价报价').Click()
                        # pyautogui.click(buyicon.x, buyicon.y + 12)
                    elif bstype.find('询价成交') > -1:
                        self.AutoMainWin.TreeItemControl(Name='上海现券询价成交').Click()
                        # pyautogui.click(buyicon.x, buyicon.y + 24)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='上海债券固收交易').Click()

            else:
                print('无此业务:', bstype)
        if bstype.find('询价报价') > -1:
            self.AutoMainWin.TabItemControl(Name='被询价行情').Click()
            time.sleep(0.5)
            x = self.AutoMainWin.TabItemControl(Name='被询价行情').BoundingRectangle.left
            y = self.AutoMainWin.TabItemControl(Name='被询价行情').BoundingRectangle.top
            if bstype.find('买') > -1:
                mouse.double_click(button='left', coords=(x, y + 85))

            else:
                mouse.double_click(button='left', coords=(x, y + 50))

            time.sleep(0.2)
            uiauto.SendKeys('100', charMode=False)
            # 发起交易员
            self.AutoMainWin.EditControl(AutomationId='9783').Click()
            uiauto.SendKeys(str(ydid), charMode=True)
            # 投资者
            if jstype.find('机构投资者') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='机构投资者').Click()
            elif jstype.find('自营投资者') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='机构投资者').Click()
            if bstype.find('卖') > -1 and bstype.find('询价') > -1:
                if bstype.find('询价报价') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价报价申报卖出').Click()
                elif bstype.find('拒绝成交') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价成交申报拒绝卖出').Click()
                elif bstype.find('询价成交') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价成交申报卖出').Click()
                else:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价申报卖出').Click()
            elif bstype.find('询价申报拒绝买') > -1 and bstype.find('询价') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='询价申报拒绝买入').Click()
        elif bstype.find('询价成交') > -1:
            self.AutoMainWin.TabItemControl(Name='询价行情').Click()
            time.sleep(0.5)
            x = self.AutoMainWin.TabItemControl(Name='询价行情').BoundingRectangle.left
            y = self.AutoMainWin.TabItemControl(Name='询价行情').BoundingRectangle.top
            if bstype.find('买') > -1:
                mouse.double_click(button='left', coords=(x, y + 50))

            else:
                mouse.double_click(button='left', coords=(x, y + 74))
            # 发起交易员
            self.AutoMainWin.EditControl(AutomationId='9783').Click()
            uiauto.SendKeys(str(ydid), charMode=True)
            # 投资者
            if jstype.find('机构投资者') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='机构投资者').Click()
            elif jstype.find('自营投资者') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='机构投资者').Click()
            if bstype.find('卖') > -1 and bstype.find('询价') > -1:
                if bstype.find('报价') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价报价申报卖出').Click()
                elif bstype.find('成交') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价成交申报卖出').Click()
                else:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价申报卖出').Click()
        elif bstype.find('点击成交') > -1:
            self.AutoMainWin.TabItemControl(Name='确定报价转发行情').Click()
            time.sleep(0.5)
            x = self.AutoMainWin.TabItemControl(Name='确定报价转发行情').BoundingRectangle.left
            y = self.AutoMainWin.TabItemControl(Name='确定报价转发行情').BoundingRectangle.top
            if bstype.find('买') > -1:
                # 待定
                mouse.double_click(button='left', coords=(x, y + 50))

            else:
                mouse.double_click(button='left', coords=(x, y + 50))
                self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='点击成交申报卖出').Click()
            if jstype.find('机构投资者') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='机构投资者').Click()
            elif jstype.find('自营投资者') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='机构投资者').Click()

        else:
            # 输入证券代码
            if bstype.find('股') > -1 or bstype.find('回售') > -1:
                # 判断转股换股回售菜单
                self.AutoMainWin.ComboBoxControl(AutomationId='12019').Click()
                time.sleep(0.5)
                if bstype.find('换股') > -1:
                    self.AutoMainWin.ListItemControl(Name='换股').Click()
                elif bstype.find('回售') > -1:
                    self.AutoMainWin.ListItemControl(Name='回售').Click()
                else:
                    self.AutoMainWin.ListItemControl(Name='转股').Click()
                # 输入代码
                self.AutoMainWin.EditControl(AutomationId='12005').Click()
                uiauto.SendKeys(str(stkcode), charMode=False)
            else:
                self.AutoMainWin.PaneControl(AutomationId='12005').Click()
                uiauto.SendKeys(str(stkcode), charMode=False)
            # 询价买卖
            if bstype.find('卖') > -1 and bstype.find('询价') > -1:
                if bstype.find('报价') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价报价申报卖出').Click()
                elif bstype.find('成交') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价成交申报卖出').Click()
                else:
                    self.AutoMainWin.ComboBoxControl(AutomationId='1133').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='询价申报卖出').Click()
            # 输入委托价格
            if bstype.find('协商成交') > -1:
                self.AutoMainWin.EditControl(AutomationId='12006').DoubleClick()
                pywinauto.keyboard.send_keys('{DEL}')
                uiauto.SendKeys(str(price), charMode=False)
            # 买入数量
            self.AutoMainWin.EditControl(AutomationId='12007').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 获取最大可买/可卖
            if bstype.find('卖出') > -1:
                maxvalue = self.AutoMainWin.TextControl(AutomationId='2065').Name
            elif bstype.find('股') > -1 or bstype.find('回售') or bstype.find('询价') > -1:
                maxvalue = '无最大可买UI0'
            else:
                maxvalue = self.AutoMainWin.TextControl(AutomationId='2022').Name
            maxqtyui = pubfun.get_num_value(maxvalue)
            # print("UI最大可买卖值:",maxqtyui)
            # 约定序号
            if bstype.find('询价') == -1:
                self.AutoMainWin.EditControl(AutomationId='12011').Click()
                if bstype.find('股') > -1 or bstype.find('回售') > -1:
                    uiauto.SendKeys(('i020055806'), charMode=True)
                else:
                    num = random.randint(1, 1000)
                    uiauto.SendKeys(str(num), charMode=False)
            if bstype.find('协商成交') > -1:
                # 对方交易员
                self.AutoMainWin.EditControl(AutomationId='9781').Click()
                uiauto.SendKeys(str(ydid), charMode=True)
                # 对方交易商
                self.AutoMainWin.EditControl(AutomationId='9785').Click()
                uiauto.SendKeys(('00558'), charMode=False)
                # 本方交易员
                self.AutoMainWin.EditControl(AutomationId='9783').Click()
                uiauto.SendKeys(str(ydid), charMode=True)
                # 方式
                if jstype.find('净额结算') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='9937').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='净额结算').Click()
                elif jstype.find('RTGS全额结算') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='9937').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='RTGS全额结算').Click()
                # 补充
                self.AutoMainWin.EditControl(AutomationId='8092').Click()
                uiauto.SendKeys(('123'), charMode=False)
            elif bstype.find('询价申报') > -1:

                # 结算方式
                if jstype.find('净额结算') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='9937').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='净额结算').Click()
                elif jstype.find('RTGS结算') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='9937').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='RTGS结算').Click()
                # 本方交易员
                self.AutoMainWin.EditControl(AutomationId='9783').Click()
                uiauto.SendKeys(str(ydid), charMode=True)
                # 对方交易商
                self.AutoMainWin.EditControl(AutomationId='9785').Click()
                uiauto.SendKeys(('00558'), charMode=False)

                # 具名匿名
                if jstype.find('匿名') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='9890').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='匿名').Click()
                # 投资者
                if jstype.find('机构投资者') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='机构投资者').Click()
                elif jstype.find('自营投资者') > -1:
                    self.AutoMainWin.ComboBoxControl(AutomationId='14087').Click()
                    time.sleep(0.5)
                    self.AutoMainWin.ListItemControl(Name='机构投资者').Click()

        # 点击下单按钮
        self.AutoMainWin.ButtonControl(AutomationId='2010').Click()
        # 委托弹出框信息
        # resui = self.get_uiorderinfo()
        # print("UI委托信息:", resui)
        # 弹出框确认按钮
        if bstype.find('卖出') > -1:
            self.AutoMainWin.ButtonControl(Name='卖出确认').Click()
            time.sleep(0.5)
        else:
            self.AutoMainWin.ButtonControl(Name='确认').Click()
            time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSno()
        sno = sno.replace('是:', '')
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print(sno, maxqtyui)
        return sno, maxqtyui

    def tdx_gs_sz(self, stkcode, price, qty, bstype, ydid, jstype):
        """
        经典交易页面-深圳债券固收买卖
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击平面交易并最大化
        self.clickbuysell()
        time.sleep(0.3)
        # 单击固收tap
        self.AutoMainWin.TreeItemControl(Name="查询").Click()
        time.sleep(0.3)
        self.AutoMainWin.TreeItemControl(Name='深圳债券固收交易').Click()
        for i in range(3):
            if bstype.find('协商成交') > -1:
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xscjbuysz.png", confidence=0.8):
                    # print(1111)
                    buyicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xscjbuysz.png",
                                                             confidence=0.8)
                    qzicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xscjqrsz.png",
                                                            confidence=0.8)
                    if bstype.find('确认') > -1:
                        pyautogui.click(qzicon)
                    else:
                        pyautogui.click(buyicon)
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='深圳债券固收交易').Click()

            elif bstype.find('点击报价') > -1:
                if self.AutoMainWin.TreeItemControl(Name='点击报价'):
                    self.AutoMainWin.TreeItemControl(Name='点击报价').Click()
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='深圳债券固收交易').Click()
            elif bstype.find('点击确认') > -1:
                if self.AutoMainWin.TreeItemControl(Name='点击确认'):
                    self.AutoMainWin.TreeItemControl(Name='点击确认').Click()
                    break
                else:
                    self.AutoMainWin.TreeItemControl(Name='深圳债券固收交易').Click()

            else:
                print('无此业务:', bstype)
        if bstype.find('询价委托') > -1:
            self.AutoMainWin.TabItemControl(Name='被询价行情').Click()
            time.sleep(0.5)
            if bstype.find('买'):
                icon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xjhqsell.png", confidence=0.9)
            else:
                icon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\xjhqbuy.png", confidence=0.9)
            pyautogui.doubleClick(icon)
            time.sleep(0.2)
            uiauto.SendKeys('100', charMode=False)
            # 发起交易员
            self.AutoMainWin.EditControl(AutomationId='9783').Click()
            uiauto.SendKeys(str(ydid), charMode=True)
        elif bstype.find('点击报价') > -1:
            # 输入证券代码
            self.AutoMainWin.EditControl(AutomationId='12005').Click()
            uiauto.SendKeys(str(stkcode), charMode=False)
            time.sleep(0.5)
            # 判断市场
            if self.AutoMainWin.ButtonControl(Name='深圳市场').Exists(0):
                self.AutoMainWin.ButtonControl(Name='深圳市场').Click()
            # 选择买卖
            if bstype.find('卖') > -1:
                self.AutoMainWin.ComboBoxControl(Name='委托类型:').Click()
                self.AutoMainWin.ListItemControl(Name='现券报价卖出').Click()
            # 输入价格
            self.AutoMainWin.EditControl(AutomationId='12006').DoubleClick()
            pywinauto.keyboard.send_keys('{DEL}')
            uiauto.SendKeys(str(price), charMode=False)
            # 数量
            self.AutoMainWin.EditControl(AutomationId='12025').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 是否匿名
            if jstype.find('匿名') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='1782').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='是').Click()
            else:
                self.AutoMainWin.ComboBoxControl(AutomationId='1782').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='否').Click()
            # 结算方式
            if jstype.find('逐笔全额') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='9937').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='逐笔全额').Click()
            elif jstype.find('多边净额') > -1:
                self.AutoMainWin.ComboBoxControl(AutomationId='9937').Click()
                time.sleep(0.5)
                self.AutoMainWin.ListItemControl(Name='多边净额').Click()
            # 最小数量
            self.AutoMainWin.EditControl(AutomationId='11450').Click()
            uiauto.SendKeys(str(qty), charMode=False)
        else:
            # 输入证券代码
            self.AutoMainWin.EditControl(AutomationId='12005').Click()
            uiauto.SendKeys(str(stkcode), charMode=False)
            time.sleep(0.5)
            if self.AutoMainWin.ButtonControl(Name='深圳市场').Exists(0):
                self.AutoMainWin.ButtonControl(Name='深圳市场').Click()
            # 选择委托类型
            if bstype.find('卖出') > -1:
                self.AutoMainWin.ComboBoxControl(Name='委托类型:').Click()
                self.AutoMainWin.ListItemControl(Name='现券协商卖出').Click()
            # 输入委托价格
            if bstype.find('协商成交') > -1:
                self.AutoMainWin.EditControl(AutomationId='12006').DoubleClick()
                pywinauto.keyboard.send_keys('{DEL}')
                uiauto.SendKeys(str(price), charMode=False)
            # 买入数量
            self.AutoMainWin.EditControl(AutomationId='12025').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 约定号
            self.AutoMainWin.EditControl(AutomationId='9865').Click()
            num = random.randint(1, 1000)
            uiauto.SendKeys(str(num), charMode=False)
            # 对方交易主体代码
            self.AutoMainWin.EditControl(AutomationId='9876').Click()
            uiauto.SendKeys('3600003989', charMode=False)
            # 对方交易商
            self.AutoMainWin.EditControl(AutomationId='1001').Click()
            uiauto.SendKeys('000077', charMode=False)
            # 对方交易员
            self.AutoMainWin.EditControl(AutomationId='9875').Click()
            uiauto.SendKeys('00250038', charMode=False)
            # 备注
            self.AutoMainWin.EditControl(AutomationId='11452').Click()
            uiauto.SendKeys(('123'), charMode=False)
        # 提交按钮
        self.AutoMainWin.ButtonControl(Name='提  交').Click()
        time.sleep(0.5)
        # 委托弹出框信息
        # resui = self.get_uiorderinfo()
        # print("UI委托信息:", resui)
        # 确认按钮
        self.AutoMainWin.ButtonControl(Name='交易确认').Click()
        time.sleep(0.5)
        # 获取委托编号
        sno = self.setPromptSno()
        sno = sno.replace('是:', '')
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print("深圳债券固收委托编号", sno)
        return sno

    def tdx_neworder_gs(self, type, status, bstype):
        """
        经典交易页面-固收当日委托
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 单击当日委托
        if type == '成交':
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\cjnew.png",
                                                            confidence=0.85)
            pyautogui.click(todayordericon)
        elif type == '持仓':
            allholdingicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ccicon.png",
                                                            confidence=0.7)
            pyautogui.click(allholdingicon)
        elif bstype == '协商成交' or bstype == '协商成交撤单':
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\todaynewsz.png",
                                                            confidence=0.7)
            pyautogui.click(todayordericon)
        else:
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\wtnew.png",
                                                            confidence=0.85)
            pyautogui.click(todayordericon)
        time.sleep(1)
        # 排序ordersno.png
        if type == '委托':
            if bstype.find('撤单') > -1:
                pass
            else:
                ordersnoicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ordersno.png",
                                                              confidence=0.7)
                for i in range(3):
                    time.sleep(1)
                    if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\dxordersno.png"):
                        break
                    else:
                        pyautogui.click(ordersnoicon)
            # if status == '已成':
            #     time.sleep(15)
            #     self.AutoMainWin.ButtonControl(Name='刷新').Click()
            #     time.sleep(5)
            #     self.AutoMainWin.ButtonControl(Name='刷新').Click()
        else:
            pass
        # 单击保存图标
        self.AutoMainWin.ButtonControl(Name='输 出').Click()
        time.sleep(0.5)
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='确  定').Click()
        # txt弹出关闭
        # self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        # self.txt.ButtonControl(Name='关闭').Click()
        closeicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\close.png", confidence=0.9)
        pyautogui.click(closeicon)

    def read_txt_gs_order(self, sno):
        """
        获取excel-UI当日委托数据-上海债券固收
        """
        time.sleep(1)
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日委托查询' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(2, row_num):
            row_value = data.loc[i].values
            # print(row_value[0])
            data = row_value[0].replace(' ', '<>')
            data = data.replace("><", '')
            row_value = data.split('<>')
            print(row_value)
            if row_value[2] == sno:
                resp['委托日期'] = row_value[0]
                resp['委托时间'] = row_value[1].replace(':', '')
                resp["委托编号"] = row_value[2]
                resp["证券代码"] = row_value[3].replace(' ', '')
                resp["证券名称"] = str(row_value[4])
                resp["买卖标志"] = str(row_value[5])
                resp["委托价格"] = str(row_value[6])
                resp["委托数量"] = str(row_value[7])
                resp["冻结金额"] = str(row_value[8])
                resp["成交数量"] = str(row_value[9])
                resp["成交金额"] = str(row_value[10])
                resp["撤单数量"] = str(row_value[11])
                resp["状态说明"] = str(row_value[12])
                resp["撤单标志"] = str(row_value[13])
                resp["股东代码"] = str(row_value[14])
                resp["约定序号"] = str(row_value[15])
                resp["对方交易员代码"] = str(row_value[16])
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日委托 ***:', resp)
        return resp

    def read_txt_gs_match(self, sno):
        """
        获取excel-UI当日成交数据-固收
        """
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 当日成交查询' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(2, row_num):
            row_value = data.loc[i].values
            # print(row_value[0])
            data = row_value[0].replace(' ', '<>')
            data = data.replace("><", '')
            row_value = data.split('<>')
            print(row_value)
            sno = sno.replace(' ', '')
            if row_value[3] == sno:
                resp['成交日期'] = row_value[0]
                resp['成交时间'] = str(row_value[1]).replace(':', '')
                resp["成交编号"] = row_value[2]
                resp["委托编号"] = str(row_value[3])
                resp["证券代码"] = str(row_value[4])
                resp["证券名称"] = row_value[5].replace(' ', '')
                resp["买卖标志"] = str(row_value[6])
                resp["委托价格"] = str(row_value[7])
                resp["委托数量"] = str(row_value[8])
                resp["成交价格"] = str(row_value[9])
                resp["成交数量"] = str(row_value[10])
                resp["成交金额"] = ('%.2f' % float(str(row_value[11])))
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日成交 ***:', resp)
        return resp

    def read_txt_gs_order_sz(self, sno):
        """
        获取excel-UI当日委托数据-深圳固收
        """
        print('I当日委托数据-深圳固收')
        filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' 深圳债券当日委托查询' + '.txt'
        # print(filename)
        data = pd.read_table(filename, encoding='gbk', header=None)
        row_num = data.shape[0]
        resp = {}
        for i in range(2, row_num):
            row_value = data.loc[i].values
            # print(row_value[0])
            data = row_value[0].replace(' ', '<>')
            data = data.replace("><", '')
            row_value = data.split('<>')
            print(row_value)
            if row_value[7] == sno:
                resp['委托日期'] = row_value[0]
                resp['委托时间'] = row_value[1].replace(':', '')
                resp["证券代码"] = row_value[2]
                resp["证券名称"] = row_value[3].replace(' ', '')
                resp["买卖标志"] = str(row_value[4])
                resp["委托价格"] = str(row_value[5])
                resp["委托数量"] = str(row_value[6])
                resp["委托编号"] = str(row_value[7])
                resp["成交数量"] = str(row_value[8])
                resp["成交金额"] = str(row_value[9])
                resp["撤单数量"] = str(row_value[10])
                resp["状态说明"] = str(row_value[11])
                resp["本方交易员代码"] = str(row_value[12])
                resp["本方交易主体代码"] = str(row_value[13])
                resp["对方交易员代码"] = str(row_value[14])
                resp["对方交易主体代码"] = str(row_value[15])
                resp["对方交易主体类型"] = str(row_value[16])
                resp["对方交易商代码"] = str(row_value[17])
                resp["约定序号"] = str(row_value[18])
                resp["申报合同序号"] = str(row_value[19])
                resp["资金帐号"] = str(row_value[21])
                resp["交易市场"] = str(row_value[22])
                break
        else:
            print('没有找到委托编号相同的数据')
        print('*** UI当日委托 ***:', resp)
        return resp

    def tdx_withdrawnew_gs(self, bstype, market):
        '''
        经典交易界面，债券固收等撤单
        '''
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 单击撤单
        print('market:', market, bstype)
        if bstype.find('股撤单') > -1 or bstype.find('回售撤单') > -1:
            cdicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\zghghscd.png", confidence=0.8)
            pyautogui.click(cdicon)
        elif (bstype.find('协商成交卖出撤单') > -1 or bstype.find('协商成交买入撤单') > -1) and market == '0':
            self.AutoMainWin.TreeItemControl(Name='深圳债券申报撤单').Click()
        else:
            cdicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\cd.png", confidence=0.7)
            pyautogui.click(cdicon)
        time.sleep(1)
        # 选择撤单数据
        checkboxicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\checkbox.png", confidence=0.7)
        pyautogui.click(checkboxicon)
        # 单击第一个撤单
        self.AutoMainWin.ButtonControl(Name='撤 单').Click()
        time.sleep(0.5)
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print("------撤单完成-----")

    def tdx_withdrawnew_opt(self, bstype):
        '''
        经典交易界面，债券固收等撤单
        '''
        # 单击撤单
        if bstype.find('股撤单') > -1 or bstype.find('回售撤单') > -1:
            cdicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\zghghscd.png", confidence=0.8)
        elif bstype.find('协商成交卖出撤单') > -1:
            cdicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\szzqcd.png", confidence=0.7)
        else:
            cdicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\cd.png", confidence=0.7)
        pyautogui.click(cdicon)
        time.sleep(1)
        # 选择撤单数据
        checkboxicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\checkbox.png", confidence=0.7)
        pyautogui.click(checkboxicon)
        # 单击第一个撤单
        self.AutoMainWin.ButtonControl(Name='撤 单').Click()
        time.sleep(0.5)
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 单击确认
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        print("------撤单完成-----")

    def tdx_ggtvote(self, market, stkcode, trtype, bstype, ordertype, qty, noticeno, vid, gsxwcode):
        """
        经典交易页面-投票申报和公司行为申报
        """
        # 定义全局变量
        # self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        # self.win = self.tdx.window(title_re='申万宏源金融终端')
        # self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击经典交易并最大化
        self.clickbuysell()
        # 单击经典交易港股通
        pyautogui.click(pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ggt.png", confidence=0.7))
        time.sleep(1)
        # 单击港股通投票申报 5即沪港通 S即深港通

        # if market == '5' and trtype == '投票申报':
        #     hgtvote = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\hgttpsb.png", confidence=0.7)
        #     pyautogui.click(hgtvote)
        # elif market == 'S' and trtype == '投票申报':
        #     sgtvote = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sgttpsb.png", confidence=0.95)
        #     pyautogui.click(sgtvote)
        # elif market == '5' and trtype == '公司行为申报':
        #     hgticon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\hgtgsxwsb.png", confidence=0.7)
        #     pyautogui.click(hgticon)
        # elif market == 'S' and trtype == '公司行为申报':
        #     sgticon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sgtgsxwsb.png", confidence=0.95)
        #     pyautogui.click(sgticon)
        # else:
        #     self.AutoMainWin.TreeItemControl(Name='港股通').Click()
        # time.sleep(1)

        if market == '5' and trtype == '投票申报':
            self.AutoMainWin.TreeItemControl(Name='沪港通投票申报').Click()
        elif market == 'S' and trtype == '投票申报':
            self.AutoMainWin.TreeItemControl(Name='深港通投票申报').Click()
        elif market == '5' and trtype == '公司行为申报':
            self.AutoMainWin.TreeItemControl(Name='沪港通投票申报').Click(-20, 20)
        elif market == 'S' and trtype == '公司行为申报':
            self.AutoMainWin.TreeItemControl(Name='深港通投票申报').Click(-20, 20)
        else:
            self.AutoMainWin.TreeItemControl(Name='港股通').Click()
        time.sleep(1)

        if trtype.find('投票申报') > -1:
            # 输入证券代码
            self.AutoMainWin.EditControl(Name='证券代码:').Click()
            uiauto.SendKeys(str(stkcode), charMode=False)
            # 输入公告编号
            self.AutoMainWin.EditControl(Name='公告编号:').DoubleClick()
            uiauto.SendKeys(str(noticeno), charMode=False)
            # 输入议案编号
            self.AutoMainWin.EditControl(Name='议案编号:').DoubleClick()
            uiauto.SendKeys(str(vid), charMode=False)
            # 输入数量
            if ordertype.find('赞成数量') > -1:
                self.AutoMainWin.EditControl(Name='赞成数量:').Click()
            elif ordertype.find('反对数量') > -1:
                self.AutoMainWin.EditControl(Name='反对数量:').Click()
            else:
                self.AutoMainWin.EditControl(Name='弃权数量:').Click()
            uiauto.SendKeys(str(qty), charMode=False)
            # 点击下单按钮
            self.AutoMainWin.ButtonControl(Name='投票申报').Click()
            # 委托弹出框信息
            resui = self.get_uiorderinfo()
            # print("UI委托信息:", resui)
            # 弹出框确认按钮
            self.AutoMainWin.ButtonControl(Name='投票确认').Click()
            time.sleep(0.5)
            # 获取委托编号
            sno = self.setPromptSno()
            sno = sno.replace('是:', '')
            self.AutoMainWin.ButtonControl(Name='确认').Click()
            print(sno, resui)
            return sno, resui
        else:
            # 输入证券代码
            self.AutoMainWin.EditControl(Name='证券代码:').Click()
            uiauto.SendKeys(str(stkcode), charMode=False)
            # 选择交易类型
            dataprepare.select_bstype_new(bstype)
            # 选择委托方式
            dataprepare.select_wttype_new(ordertype)
            # 输入行为代码
            self.AutoMainWin.EditControl(Name='行为代码:').DoubleClick()
            uiauto.SendKeys(str(gsxwcode), charMode=False)
            if ordertype != '查询':
                # 输入申报数量
                self.AutoMainWin.EditControl(Name='申报数量:').Click()
                uiauto.SendKeys(str(qty), charMode=False)
                # 点击下单按钮
                self.AutoMainWin.ButtonControl(Name='申报').Click()
                time.sleep(0.5)
                # 提示弹出框信息
                if self.AutoMainWin.PaneControl(Name='提示').Exists(1):
                    self.AutoMainWin.ButtonControl(Name='确认').Click()
                time.sleep(0.5)
                # 委托弹出框信息
                resui = self.get_uiorderinfo()
                # print("UI委托信息:", resui)
                # 弹出框确认按钮
                self.AutoMainWin.ButtonControl(Name='委托确认').Click()
                time.sleep(0.5)
                # 获取委托编号
                sno = self.setPromptSno()
                sno = sno.replace('是:', '')
                self.AutoMainWin.ButtonControl(Name='确认').Click()
                print(sno, resui)
                return sno, resui
            else:
                # 点击下单按钮
                self.AutoMainWin.ButtonControl(Name='申报').Click()
                # 委托弹出框信息
                resui = self.get_uiorderinfo()
                # print("UI委托信息:", resui)
                # 弹出框确认按钮
                self.AutoMainWin.ButtonControl(Name='委托确认').Click()
                time.sleep(0.5)

    def tdx_ggtvoteorder(self, trtype):
        """
        经典交易页面-港股通投票和公司行为申报当日委托
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        # 单击当日委托
        if trtype == '投票申报':
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\tpcx.png", confidence=0.8)
            pyautogui.click(todayordericon)
        else:
            todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ggxwcx.png",
                                                            confidence=0.8)
            pyautogui.click(todayordericon)
        time.sleep(1)

        # 单击开始日期下拉框
        self.AutoMainWin.TextControl(AutomationId='7045').Click(140, 0)
        time.sleep(1)
        # 单击选择今天
        self.AutoMainWin.TextControl(AutomationId='7045').Click(-60, 150)
        time.sleep(1)
        # 单击查询按钮
        self.AutoMainWin.ButtonControl(Name='查 询').Click()
        time.sleep(1)

        if trtype == '投票申报':
            # 排序ordersno.png
            ordersnoicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\ordersno.png",
                                                          confidence=0.7)
            for i in range(2):
                time.sleep(1)
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\dxordersno.png"):
                    break
                else:
                    pyautogui.click(ordersnoicon)
        else:
            # 排序sbxh.png
            osbxhicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sbxh.png", confidence=0.7)
            for i in range(2):
                time.sleep(1)
                if pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\dxsbxh.png"):
                    break
                else:
                    pyautogui.click(osbxhicon)

        # 单击保存图标
        self.AutoMainWin.ButtonControl(Name='输 出').Click()
        # 单击输出到文本文件
        self.AutoMainWin.RadioButtonControl(Name='输出到文本文件').Click()
        time.sleep(1)
        # 保存文件
        self.AutoMainWin.ButtonControl(Name='确  定').Click()
        # txt弹出关闭
        # self.txt = uiauto.WindowControl(searchDepth=1, ClassName='Notepad')
        # self.txt.ButtonControl(Name='关闭').Click()
        closeicon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\close.png", confidence=0.9)
        pyautogui.click(closeicon)

    def read_txt_ggtvoteentrustnew(self, sno, market, trtype):
        """
        获取excel-UI当日委托数据-港股通投票申报和公司行为申报
        """
        if trtype == '投票申报':
            filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' ' + market + '投票历史委托查询' + '.txt'
            # print(filename)
            data = pd.read_table(filename, encoding='gbk', header=None)
            row_num = data.shape[0]
            resp = {}
            for i in range(2, row_num):
                row_value = data.loc[i].values
                print(row_value[0])
                data = row_value[0].replace(' ', '<>')
                data = data.replace("><", '')
                row_value = data.split('<>')
                # print(row_value)
                if row_value[9] == sno:
                    resp['申报日期'] = row_value[1]
                    # resp['委托时间'] = row_value[1].replace(':', '')
                    resp["证券代码"] = row_value[3]
                    resp["议案编号"] = str(row_value[4])
                    # resp["证券名称"] = row_value[3].replace(' ', '')
                    resp["赞成票数"] = str(row_value[5])
                    resp["反对票数"] = str(row_value[6])
                    resp["弃权票数"] = str(row_value[7])
                    resp["委托编号"] = str(row_value[9])
                    break
                else:
                    print('没有找到委托编号相同的数据')
            print('*** UI当日委托 ***:', resp)
            return resp
        else:
            filename = EXPORT_PATH + time.strftime("%Y%m%d") + ' ' + market + '公司行为历史委托查询' + '.txt'
            # print(filename)
            data = pd.read_table(filename, encoding='gbk', header=None)
            row_num = data.shape[0]
            resp = {}
            for i in range(2, row_num):
                row_value = data.loc[i].values
                print(row_value[0])
                data = row_value[0].replace(' ', '<>')
                data = data.replace("><", '')
                row_value = data.split('<>')
                # print(row_value)
                if row_value[7] == sno:
                    resp['交易市场'] = row_value[0]
                    resp['申报日期'] = row_value[1]
                    resp["证券代码"] = row_value[2]
                    resp["公司行为代码"] = str(row_value[4])
                    resp["申报数量"] = str(row_value[5])
                    resp["申报序号"] = str(row_value[7])
                    if resp['交易市场'] == '沪港通':
                        resp["委托编号"] = str(row_value[9])
                    else:
                        resp["委托编号"] = str(row_value[10])
                    break
                else:
                    print('没有找到委托编号相同的数据')
            print('*** UI当日委托 ***:', resp)
            return resp

    def tdx_aftmktbuysell(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        """
        盘后委托
        """
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        if self.AutoMainWin.ButtonControl(Name="确定").Exists(1):
            self.AutoMainWin.ButtonControl(Name="确定").Click()
        # 单击经典交易并最大化
        self.clickbuysell()
        # 单击经典交易盘后委托
        self.AutoMainWin.TreeItemControl(Name='盘后委托').Click()
        time.sleep(0.5)
        print(stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype)
        if bstype.find("买入") != -1:
            self.AutoMainWin.TreeItemControl(Name='盘后买入').Click()
        elif bstype.find("卖出") != -1:
            self.AutoMainWin.TreeItemControl(Name='盘后卖出').Click()
        x = self.AutoMainWin.TextControl(Name="证券代码:").BoundingRectangle.left
        y = self.AutoMainWin.TextControl(Name="证券代码:").BoundingRectangle.top
        mouse.click(button='left', coords=(x + 80, y))
        pyautogui.typewrite(stkcode)
        mouse.click(button='left', coords=(x + 120, y + 30))
        pywinauto.keyboard.send_keys('{BS}' * 10)
        pyautogui.typewrite(str(price))
        if bstype.find("买入") != -1:
            mouse.click(button='left', coords=(x + 80, y + 90))
        elif bstype.find("卖出") != -1:
            mouse.click(button='left', coords=(x + 80, y + 80))
        pyautogui.typewrite(qty)
        uiauto.SendKeys("{Enter}")
        if self.AutoMainWin.ButtonControl(Name='确认').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        # 获取委托编号
        sno = self.setPromptSno()
        self.AutoMainWin.ButtonControl(Name='确认').Click()
        return sno

    def tdx_aftmktwithdraw(self, bussniesstype, bstype):
        """
        撤单
        :return:
        """
        # 单击经典交易盘后撤单
        self.AutoMainWin.TreeItemControl(Name='盘后撤单').Click()
        x = self.AutoMainWin.HeaderItemControl(Name="委托时间").BoundingRectangle.left
        y = self.AutoMainWin.HeaderItemControl(Name="委托时间").BoundingRectangle.top
        mouse.click(button='left', coords=(x + 20, y + 20))
        if self.AutoMainWin.ButtonControl(Name='撤 单').Exists(1):
            self.AutoMainWin.ButtonControl(Name='撤 单').Click()
        if self.AutoMainWin.ButtonControl(Name='确认').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()
        if self.AutoMainWin.ButtonControl(Name='确认').Exists(1):
            self.AutoMainWin.ButtonControl(Name='确认').Click()

    def tdx_test(self, stkcode, ordertype, market, price, qty, bstype, securityType, busniesstype):
        # 定义全局变量
        self.tdx = pywinauto.Application(backend='uia').connect(path=r'C:\Tdx\TdxW.exe', timeout=30)
        self.win = self.tdx.window(title_re='申万宏源金融终端')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')
        self.AutoMainWin.PaneControl(AutomationId='59648').Click()
        # 输入证券代码
        uiauto.SendKeys(stkcode, charMode=False)
        time.sleep(0.5)
        uiauto.SendKeys("{Enter}")
        time.sleep(1)
        # 双形态下单按钮：(业务类型, 交易类型) -> (形态A直接按钮id, 菜单主索引, 菜单子索引)
        # 形态A：页面直接显示按钮(ButtonControl)；形态B：右键五档走上下文菜单(MenuItemControl)
        # 注意：右键菜单项AutoId每次打开菜单会+1(动态分配)，菜单按【位置索引】定位
        # 主菜单索引: 0=买入 1=卖出 2=融买 3=融卖 4=还款/还券父行; 子菜单索引: 0=买还 1=卖还（实测顺序）
        btn_map = {
            ('担保品', '买入'): ('5091', 0, None),
            ('担保品', '卖出'): ('5111', 1, None),
            ('融资', '买入'): ('5191', 2, None),
            ('融券', '卖出'): ('5204', 3, None),
            ('融资', '卖券还款'): ('5251', 4, 1),
            ('融券', '买券还券'): ('5230', 4, 0),
        }
        btn_cfg = btn_map.get((busniesstype, bstype))
        if not btn_cfg:
            raise Exception(f"业务类型[{busniesstype}]+交易类型[{bstype}]无对应下单按钮")
        direct_id, menu_index, sub_index = btn_cfg

        # 形态A：定位固定id的买入
        btn_ctrl = self.AutoMainWin.ButtonControl(AutomationId=direct_id)
        if btn_ctrl.Exists(1):
            btn_ctrl.Click()
            time.sleep(0.5)
        else:
            # 形态B：右键五档 → 上下文菜单按位置索引点击（0=买入 1=卖出 2=融买 3=融卖 4=还款/还券父行，子菜单0=卖还 1=买还）
            menu = self._open_flash_context_menu_sr()
            items = [c for c in menu.GetChildren() if c.ControlTypeName == 'MenuItemControl']
            if menu_index == 4:
                # 还款/还券在二级子菜单：悬停父行(索引4)展开子菜单再点
                prect = items[4].BoundingRectangle
                mouse.move(coords=((prect.left + prect.right) // 2, (prect.top + prect.bottom) // 2))
                time.sleep(1)
                submenu = self._find_flash_submenu_sr(menu)
                sub_items = [c for c in submenu.GetChildren() if c.ControlTypeName == 'MenuItemControl']
                sub_items[sub_index].Click()
            else:
                items[menu_index].Click()
            time.sleep(0.5)


if __name__ == '__main__':
    uf = UIFunction()
    # uf.tdx_banktrsec('证券转银行','人民币','100','双融')
    #uf.tdx_buysell("688255", "限价委托", "1", "45.51", "200", "直接还券", "A股", "融券")
    # uf.tdx_newbuysell("838497","限价委托","72519.58","200","大宗买入")
    # uf.tdx_withdrawnew()
    # uf.tdx_coll_sr("780100","限价委托","B","27.53","2300","买入","","担保品")
    # uf.read_txt_ggtmatch('13')
    # uf.read_txt_todaytrans('5000003')
    # uf.tdx_ETFbuysell('159005','','申购','100')
    # uf.tdx_newstock('新股')
    # uf.tdx_reverseorder()
    # uf.tdx_login('1647040086')
    # uf.tdx_flashbuysell("510270","五档即成剩撤","1","45.51","200","买入","A股","")
    uf.setPromptSnoStatic('买入')
    # uf.tdx_withdraw('集中','')
    # uf.tdx_todayorder()
    # uf.tdx_GGTtodayorder()
    # uf.read_txt_match('1769')
    # uf.read_txt_GGTentrust('84')
    # uf.read_txt_allholding('601028')
    # uf.get_uiorderinfo()
    # uf.read_txt_entrustnew('562')
    # uf.tdx_neworder('委托')
    # uf.read_txt_allholdingnew('404002')
    # uf.read_txt_gs_order('896')
    # uf.read_txt_gs_order_sz('222')
    # uf.read_txt_gs_match('6705')
    # uf.tdx_gs_sh('190047','1.0','10','换股','Z05101')
    # uf.tdx_gs_sz('100609', '99119.88', '10', '协商成交')
    # uf.tdx_neworder_gs('委托','','')
    # uf.tdx_newbuyselldz('100609','1','1')
    # print(ret)

# 本地扩展挂载：导入本模块时自动加载 fun_UI_Public_Local 并把本地方法挂到 UIFunction（勿删）

from business import fun_UI_Public_Local  # noqa: F401
