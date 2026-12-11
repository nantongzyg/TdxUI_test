#encoding: utf-8
# DB 地址配置

from datetime import datetime
import os
import getpass
from pathlib import Path


# 数据库配置信息 Dbinfo
JZJY_DbIp = "10.240.6.11"
JZJY_DbUser = "jz50user"
JZJY_DbPwd = "jz50user"
JZJY_DbPort = "1433"
JZJY_DbName = "run"

JZJY_HisDbIp = '10.240.6.12'
JZJY_HisDbUser = 'jz50user'
JZJY_HisDbPwd = 'jz50user'
JZJY_HisDbPort = '1433'
JZJY_HisDbName = 'his'

RZRQ_DbIp = "10.240.5.63"
RZRQ_DbUser = "rzrq2scyd"
RZRQ_DbPwd = "rzrq2scyd"
RZRQ_DbPort = "1433"
RZRQ_DbName = "run"

RZRQ_HisDbIp = "10.240.5.65"
RZRQ_HisDbUser = "rzrq2scyd"
RZRQ_HisDbPwd = "rzrq2scyd"
RZRQ_HisDbPort = "1433"
RZRQ_HisDbName = "his"

JZJYB_DbIp = "10.240.1.51"
JZJYB_DbUser = "reader"
JZJYB_DbPwd = "reader"
JZJYB_DbPort = "1433"
JZJYB_DbName = "run"

# 席位信息 Seatinfo
JZJY_SZA = "report:059900,part:391640,real:391387"
JZJY_SHA = "report:29608,part:26160, real:25436"
JZJY_SZB = "report:800200,part:800100, real:800700"
JZJY_SHB = "report:20060, part:20059, real:20015"
JZJY_SGT = "report:059900,part:391640,real:391387"
JZJY_HGT = "report:29608,part:26160, real:25436"
JZJY_GZ = "report:720200,part:720300, real:720100"

RZRQ_SZA = "report:398898, part:398598, real:353700"
RZRQ_SHA = "report:38228, part:25237, real:20126"
RZRQ_JA = "report:780100, part:780100, real:780100"



# 固定值信息
JZJY_serverid = '5'
JZJY_netaddr = '172.16.128.148'
JZJY_operway = 't'

RZRQ_serverid = '8'
RZRQ_netaddr = '172.16.128.148'
RZRQ_operway = 't'

BASE_DIR = Path(__file__).resolve().parent.parent
# 动态库
DLL_PATH = os.path.join(BASE_DIR, 'DLL')

# 当前时间
CURRENT_TIME = datetime.now().strftime('%H%M%S')

# 项目根目录
ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# 日志目录
LOG_PATH = os.path.join(ROOT_DIR, 'log')

# 导出文件目录
username = getpass.getuser()
if username =='xtuser':
    username = 'Administrator'
EXPORT_PATH = os.path.join(os.path.dirname(ROOT_DIR), 'C:/Users/' + username + '/Documents/')

# XLSX模板目录
XLSX_PATH = os.path.join(ROOT_DIR, 'resource', 'xlsxmodel', "merge.xlsx")

#JSON文件目录
JSON_PATH = os.path.join(ROOT_DIR, 'common/')

# 测试用例目录
TEST_CASE_PATH = os.path.join(ROOT_DIR, 'resource/testdata/')

# 报告目录
REPORT_PATH = os.path.join(ROOT_DIR, 'report')
# 报告名称
REPORT_NAME = 'report{}.html'.format(CURRENT_TIME)
