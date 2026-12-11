import requests
import json
from common.logger import logger
import re
import time
import datetime
import pandas as pd
import pyautogui
import threading
import pywinauto
import random
from pywinauto import mouse
from pywinauto import keyboard

import autoit
from common.public_funciton import PublicFunc
from config import dateDcit
from config.dateDcit import tdx
from database.DataPrepare import DataPrepare
from config.configInfo import EXPORT_PATH,ROOT_DIR
import uiautomation as uiauto
class abc:
    def acc(self):
        self.tdxlogin = pywinauto.Application(backend='uia').connect(title_re='期权宝.*')
        self.AutoMainWin = uiauto.WindowControl(searchDepth=1, RegexName='期权宝.*')
        self.winautologin = uiauto.PaneControl(searchDepth=1, RegexName='期权宝.*')
        self.winlogin = self.tdxlogin.window(title_re='期权宝.*')
        pwd_edit = uiauto.EditControl(searchDepth=10, AutomationId="3210")
        pwd_edit.Click()
        #pyautogui.typewrite("135246", interval=0.08)




obj = abc()
obj.acc()

# coll = pyautogui.locateCenterOnScreen(ROOT_DIR + r"\resource\screenpic\banktosec.png", confidence=0.8)
# pyautogui.click(coll)