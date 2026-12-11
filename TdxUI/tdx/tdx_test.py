# #encoding:utf-8
#
import os

import pyautogui
import time
import uiautomation as uiauto
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='申万宏源金融终端')

# pricepos = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\sell5.png")
# pyautogui.leftClick(pricepos[0], pricepos[1] - 30)
# buytap = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\flashsell1.png")
# pyautogui.click(buytap)
# 点击经典交易
# AutoMainWin.TreeItemControl(Name='新三板交易').Click()
# dl ="['20231012        14:15:44        872259          维勘科技        证券卖出        1.420           300             337             300             426.000         1.42000         0               已成            正常            0200461218        1653050620        股转A           ']"
# dl= dl.replace(' ','<>')
#
# dl = dl.replace("><",'')
# dl = dl.split('><')
# print(dl)
# for i in range(78):
#     # print(dl[5])
#     if dl[i].find("20231012") > -1:
#         # print('111111')
#         dl = dl[i].split(',')
#     # print(dl)

todayordericon = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\bjscj.png", confidence=0.9)
print(todayordericon)
pyautogui.click(todayordericon)