# -*- coding: utf-8 -*-
import datetime
import os
import json
import re
import time
import pyautogui
import pywinauto
import uiautomation as automation
import win32con
import win32gui
from PIL import ImageGrab
from psutil import process_iter
from config.configInfo import LOG_PATH, TEST_CASE_PATH, JSON_PATH

class PublicFunc:

    # 去空格
    @classmethod
    def delete_strip(self, ss):
        if ss != '':
            ss = str(ss).strip(' ')
            return ss

    def setData(self,k,v):
        resp ={}

    def run_application(self,path):
        """
        运行应用程序
        """
        pywinauto.application.Application(backend='uia').start(path)

    def delete_allure_file(self):
        os.system('pytest main.py --alluredir=allure-results  --clean-alluredir')
        os.system('allure generate ./allure-results -o report -c ')
        # os.system('allure open allure-report')

    '''转换为多位小数点'''
    def setSumpDigital(self, data,x=2):
        if x== 1:
            xx = format(float(data), '.1f')
        if x == 2:
            xx = format(float(data), '.2f')
        elif x==3:
            xx = format(float(data), '.3f')
        else:
            xx = data
        return xx

    def get_current_title(self):
        """
        获取当前所有窗口标题
        """
        hwnd_title = dict()
        cur_title = []

        def get_all_hwnd(hwnd, mouse):
            if win32gui.IsWindow(hwnd) and win32gui.IsWindowEnabled(hwnd) and win32gui.IsWindowVisible(hwnd):
                hwnd_title.update({hwnd: win32gui.GetWindowText(hwnd)})

        win32gui.EnumWindows(get_all_hwnd, 0)

        for h, t in hwnd_title.items():
            if t != '':
                cur_title.append(t)

        return cur_title

    def get_window_title(self,name):
        """
        获取指定窗口的title
        """
        title = []
        for i in range(0, 20):
            if name in title:
                break
            else:
                time.sleep(0.1)
                t = self.get_current_title()
                for j in range(0, len(t)):
                    # print(t[i])
                    if name in t[j]:
                        title.append(t[j])
                        break
        if len(title) > 0:
            return title[0]
        else:
            return "目标窗口没有出现！"

    def get_pid(self,par):
        """
        获取进程
        """
        pid = process_iter()
        name = ''
        pid_num = 0
        for pid_temp in pid:
            pid_dic = pid_temp.as_dict(attrs=['pid', 'name'])

            if pid_dic['name'] == par:
                name = pid_dic['name']
                pid_num = pid_dic['pid']
                # print(name)
                # print(pid_num)
                break
        if name == par:
            return pid_num
        else:
            return False

    def getformatData(self,objStr):
        if objStr =='' or objStr==None:
            return ""
        if isinstance(objStr, int):
            objStr =str(objStr)
        newobj=objStr[0:2]+':'+objStr[2:4]+':'+objStr[4:6]
        return newobj;

    def connect_application(self,pid):
        """
        根据进程连接app
        """
        pywinauto.Application(backend='uia').connect(process=pid)

    def select_win(self,title, class_name):
        """
        选择窗口
        """
        pywinauto.Application(backend='uia').connect(title_re=title, class_name=class_name)

    def click_control(self,title_name, class_name, button):
        """
        点击
        """
        win = pywinauto.Application().connect(title_re=title_name, class_name=class_name)

    # # 5.查看一个窗体含有的控件，子窗体，菜单
    def control_identifiers(self,title, class_name):
        """
        查看一个窗体含有的控件，子窗体，菜单
        """
        print(
            pywinauto.Application(backend='uia').connect(title_re=title, class_name=class_name)[
                title].print_control_identifiers())

    def kill_application(self,name):
        """
        关闭应用程序进程
        """
        s = name in os.popen('tasklist').read()
        if s is True:
            os.system('taskkill /IM ' + name + ' /F')
        else:
            print('kill succeed!')

    '''点击截图位置'''
    def PhotoToLocation(self,path):

        locate = pyautogui.locateCenterOnScreen(path)
        pyautogui.click(locate)
    '''忽略大小写'''
    def ignoreUpDown(self,st):
        flags =(st ,re.IGNORECASE)
        print(flags)
        return flags;
    #button is enable
    def isEnable(self,obj):
        for i in range(30):
            if automation.ButtonControl(Name = obj).checkIsValid():
                time.sleep(0.5)
                break
            else:
                time.sleep(0.5)

    def get_current_title(self):
        """
        获取当前所有窗口标题
        """

        hwnd_title = dict()
        cur_title = []

        def get_all_hwnd(hwnd, mouse):
            if win32gui.IsWindow(hwnd) and win32gui.IsWindowEnabled(hwnd) and win32gui.IsWindowVisible(hwnd):
                hwnd_title.update({hwnd: win32gui.GetWindowText(hwnd)})

        win32gui.EnumWindows(get_all_hwnd, 0)

        for h, t in hwnd_title.items():
            if t != '':
                # print(t)
                cur_title.append(t)

        return cur_title

    def get_window_title(self, name):
        """
        获取指定窗口的title
        """
        for j in range(0, 20):
            all_title = self.get_current_title()
            # print("窗口：", all_title)
            for i in range(0, len(all_title)):
                if name in all_title[i]:
                    return all_title[i]
                else:
                    time.sleep(0.5)

    def get_all_hwnd(self):
        """
        获取所有句柄
        """
        hwnd_title = {}
        hwnd_dict = {}

        def get_hwnd(hwnd, mouse):
            if (win32gui.IsWindow(hwnd)
                    and win32gui.IsWindowEnabled(hwnd)
                    and win32gui.IsWindowVisible(hwnd)):
                hwnd_title.update({hwnd: win32gui.GetWindowText(hwnd)})

        win32gui.EnumWindows(get_hwnd, 0)
        for h, t in hwnd_title.items():
            if t:
                # print(h, t)
                hwnd_dict[t] = h

        return hwnd_dict

    def get_target_hwnd(self, title):
        """
        根据title获取目标程序的句柄
        """
        for j in range(0, 20):
            all_hwnd = self.get_all_hwnd()
            # print(all_hwnd)
            # 遍历字典的键值对
            for key, value in all_hwnd.items():
                # print(key)
                # print(value)
                if key == title:
                    # print(value)
                    return value
                else:
                    time.sleep(0.5)

    def window_bring_to_front(self, hwnd):
        """
        窗口置于顶层
        """
        # 强行显示界面后才好截图
        # win32gui.ShowWindow(hwnd, win32con.SW_RESTORE)
        # 将窗口提到最前
        win32gui.SetForegroundWindow(hwnd)
        # 窗口最大化
        # win32gui.ShowWindow(hwnd, win32con.SW_SHOWMAXIMIZED)

    def window_screenshot(self, hwnd, savepath=''):
        """
        窗口截图
        """
        self.window_bring_to_front(hwnd)
        # 裁剪得到全图
        rect = win32gui.GetWindowRect(hwnd)
        # print("窗口坐标：", rect)
        # 开始截图
        src_image = ImageGrab.grab(rect)
        # 展示图片
        # src_image.show()
        # 保存文件
        src_image.save(savepath)

    def wait_pic_appear(self, pic, timeout=60, interval=2):
        '''
        Function: Waiting for the pic to appear
        '''
        tick = time.time()
        while time.time() - tick <= timeout:
            if pyautogui.locateOnScreen(pic):
                return True
            else:
                time.sleep(interval)
                continue
        raise Exception('未出现等待元素,请查看流程是否出现错误')

    def click_pic_center(self, pic):
        '''
        Function: 点击图片中间
        '''
        locate = pyautogui.locateOnScreen(pic)
        if locate is None:
            raise Exception('未出现图片,请查看流程是否出现错误')
        center = pyautogui.center(locate)
        pyautogui.click(center)
        return center

    def get_newest_record_with_list(self, info, check_flag, time_index=3, fundacc_index=1):
        '''
        Function: 获取最新行
        '''
        table_list = []
        info_list = info.split('\n')
        for i in info_list[1:]:
            input_info_list = i.split('\t')
            if len(input_info_list) <= 2:
                continue
            if input_info_list[fundacc_index] == check_flag:
                table_list.append(input_info_list)
        if len(table_list) == 0:
            raise Exception('未查询到相关信息')
        time_tmp = datetime.datetime.strptime('00:00:01','%H:%M:%S')
        new_line = ''
        for j in table_list:
            time_j = datetime.datetime.strptime(str(j[time_index]), '%H:%M:%S')
            if time_j > time_tmp:
                time_tmp = time_j
                new_line = j
        return new_line

    def get_response_value(self,res):
        """获取接口返回参数-取数字值"""
        res = re.split('=', res)[1].replace('|', '').replace(' ', '')
        return res

    def get_num_value(self,raw):
        """获取数字"""
        res = re.search('\d+',raw).group(0).replace(' ','').replace('/','').replace(',','').replace('%','')
        # res='te'
        # res = re.search('(custid = )(.+)(| fundid)',raw)
        return res

    def get_replace_null(self, raw):
        """去除符号"""
        res = raw.replace(' ', '').replace('/', '').replace(',', '').replace('%', '').replace('[', '').replace(']', '').replace("'", '')
        return res

    def json_dump(self, data):
        # jsonFile = open("json_data.json", mode="r")
        with open(JSON_PATH + "json_data.json", "w") as file_object:
            json.dump(data, file_object)
        # jsonFile.close()

    def json_load(self):
        with open(JSON_PATH + "json_data.json") as file_object:
            data = json.load(file_object)
        return data

    def json_loadsr(self):
        with open(JSON_PATH + "json_datasr.json") as file_object:
            data = json.load(file_object)
        return data

    def delete_symbol(self,info):
        '''
            去除符号
        '''
        info = info.replace(' ','').replace("'", '').replace("（人民币）", '').replace("（港币）", '').replace(":", '')\
            .replace('股','').replace('张','').replace('"','').replace('[','').replace(']','')
        return info


if __name__ == '__main__':
    # con = Constrance().getEntrustNo()
    a = PublicFunc.get_num_value('','orgid  =  1653 | custid  =  1653044447 | fundid  =  1653044447 | fortuneid  =  0 | moneytype  =  0 | fundbal  =  100000.00 | fundavl  =  100000.00 | marketvalue  =  2846409.60 | fund  =  487000.00 | fundseq  =  0 | stkvalue  =  2159409.60 | fundbuy  =  0.00 | fundsale  =  0.00 | fundfrz  =  0.00 | fundlastbal  =  100000.00 | fundloan  =  0.00 | fundassetadjamt  =  200000.00 | stkassetadjamt  =  0.00 | cashproval  =  0.00 | ')
    print(a)

