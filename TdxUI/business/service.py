# -*- coding: utf-8 -*-
import ctypes
import os
import re
import sys
import requests
from ctypes import CDLL, c_char_p
from common import logger
from config.configInfo import DLL_PATH
from common.public_funciton import PublicFunc


class KCXPService(PublicFunc):
    def kcxp_connect_gpqq(self,type):
        """连接接口"""
        # 当前目录
        current_path = os.getcwd()

        # 切换到dll所在目录
        os.chdir(DLL_PATH)
        sys.path.append(DLL_PATH)

        self.dll = CDLL(os.path.join(DLL_PATH, 'kcxp.dll'))
        # 连接接口KCXP
        if type == 'RZRQ':
            res = self.dll.LoginFunc(b"10.240.1.60", 21000, b"req_app_rzrq38", b"ans_app_rzrq38", b"KCXP00", b"888888",
                                     b"testkcxp", 60)
        else:
            res = self.dll.LoginFunc(b"10.240.1.60", 21000, b"req_app_jzjy15", b"ans_app_jzjy15", b"KCXP00", b"888888",
                                     b"testkcxp", 60)
        # print("返回值：", res)
        if res == 0:
            return res
        else:
            return "KCXP连接错误！"

    def kcxp_api_gpqq(self, F_FUNCTION, request_data):
        """接口系统固定请求数据"""
        # fix_par1 = "funcid:410410,custid:1653101447,custorgid:1653,trdpwd:vt84WbE2BCMfp1g6V7ttXg==,netaddr:172.16.128.148,orgid:,operway:a,ext:0,custcert:,netaddr2:,ticket:,"
        # print(request_data)
        fundid = re.findall(r"fundid:(.+?),", request_data)
        fundid = str(fundid).replace('[','').replace(']','').replace("'",'')
        orgid = re.findall(r"orgid:(.+?),trdpwd", request_data)
        orgid = str(orgid).replace('[', '').replace(']', '').replace("'",'')
        trdpwd = re.split("trdpwd:",request_data)[1]
        trdpwd = str(trdpwd).replace('[', '').replace(']', '').replace("'",'').replace(' ','')
        # print(fundid,orgid,trdpwd)
        fix_par = "funcid:%s,custid:%s,custorgid:%s,trdpwd:%s,netaddr:192.168.168.55,orgid:%s,operway:t,ext:0,custcert:,netaddr2:,ticket:," %(F_FUNCTION,fundid,orgid,trdpwd,orgid)
        # print(fix_par)
        # 请求数据
        par = fix_par + request_data
        # logger.info(f'请求数据：{par}')
        # 指定返回类型
        self.dll.CommonCmdFunc.restype = c_char_p
        res = self.dll.CommonCmdFunc(bytes(F_FUNCTION, encoding="utf8"), bytes(par, encoding="utf8"))
        # logger.info(f'res：{res}')
        resp = str(res, encoding="gbk")
        # logger.info(f'返回数据：{resp}')
        return resp

    def close_func(self):
        self.dll.CloseFunc()

    # JZ-KCBP_取最大交易数量
    def KCBP_410410(self,market,secuid,fundid,stkcode,bsflag,price,orgid,trdpwd):
        request_data = f"market:{market}," \
                       f"secuid:{secuid}," \
                       f"fundid:{fundid}," \
                       f"stkcode:{stkcode}," \
                       f"bsflag:{bsflag}," \
                       f"price:{price}," \
                       f"orgid:{orgid}," \
                       f"trdpwd:{trdpwd}"
        self.kcxp_connect_gpqq('JZ')
        response = self.kcxp_api_gpqq('410410', request_data)
        # logger.info(f"响应数据：{response}")
        maxqty = self.get_response_value(response)
        # print('接口最大可买卖值:', maxqty)
        return maxqty

    # JZ-KCBP_资金查询
    def KCBP_410502(self,fundid,moneytype,remark,orgid,trdpwd):
        request_data = f"fundid:{fundid}," \
                       f"moneytype:{moneytype}," \
                       f"remark:{remark}," \
                       f"orgid:{orgid}," \
                       f"trdpwd:{trdpwd}"
        self.kcxp_connect_gpqq('JZ')
        response = self.kcxp_api_gpqq('410502', request_data)
        raw = response.split('|')
        # print(raw)
        # 资金可取金额
        fundavl = self.get_response_value(raw[8])
        # print('KCBP资金可取金额:', fundavl)
        return fundavl

    # JZ-KCBP-股份明细查询
    def KCBP_410503(self, market, fundid, secuid,stkcode, qryflag, count,poststr, orgid, trdpwd):
        request_data = f"market:{market}," \
                       f"fundid:{fundid}," \
                       f"secuid:{secuid}," \
                       f"stkcode:{stkcode}," \
                       f"qryflag:{qryflag}," \
                       f"count:{count}," \
                       f"poststr:{poststr}," \
                       f"orgid:{orgid}," \
                       f"trdpwd:{trdpwd}"
        self.kcxp_connect_gpqq('JZ')
        response = self.kcxp_api_gpqq('410503', request_data)
        raw = response.split('|')
        print(raw)
        # 可买卖数量
        stkavl = self.get_response_value(raw[14])
        print('KCBP可买卖数量:', stkavl)
        # 成本价格
        costprice = self.get_response_value(raw[17])
        print('KCBP成本价格:', costprice)
        # 成本金额
        profitcost = self.get_response_value(raw[25])
        print('KCBP成本金额:', stkavl)
        return stkavl, costprice, profitcost

    # RZRQ-KCBP_取最大交易数量
    def KCBP_R_410410(self, custid,market, secuid, fundid, stkcode, bsflag, price,creditid,creditflag, bankcode, orgid, trdpwd):
        request_data = f"custid:{custid}," \
                       f"market:{market}," \
                       f"secuid:{secuid}," \
                       f"fundid:{fundid}," \
                       f"stkcode:{stkcode}," \
                       f"bsflag:{bsflag}," \
                       f"price:{price}," \
                       f"creditid:{creditid}," \
                       f"creditflag:{creditflag}," \
                       f"bankcode:{bankcode}," \
                       f"orgid:{orgid}," \
                       f"trdpwd:{trdpwd}"
        self.kcxp_connect_gpqq('RZRQ')
        response = self.kcxp_api_gpqq('410410', request_data)
        # logger.info(f"响应数据：{response}")
        maxqty = self.get_response_value(response)
        # print('接口最大可买卖值:', maxqty)
        return maxqty

    # RZRQ-KCBP_资金查询
    def KCBP_R_410502(self,custid,fundid,moneytype,remark,orgid,trdpwd):
        request_data = f"custid:{custid},"\
                       f"fundid:{fundid}," \
                       f"moneytype:{moneytype}," \
                       f"remark:{remark}," \
                       f"orgid:{orgid}," \
                       f"trdpwd:{trdpwd}"
        self.kcxp_connect_gpqq('RZRQ')
        response = self.kcxp_api_gpqq('410502', request_data)
        raw = response.split('|')
        # print(raw)
        # 资金可取金额
        fundavl = self.get_response_value(raw[7])
        # print('KCBP资金可取金额:', fundavl)
        return fundavl

    # RZRQ-KCBP-股份明细查询
    def KCBP_R_410503(self,custid, market, fundid, secuid,stkcode, qryflag, count,poststr, orgid, trdpwd):
        request_data = f"custid:{custid},"\
                       f"market:{market}," \
                       f"fundid:{fundid}," \
                       f"secuid:{secuid}," \
                       f"stkcode:{stkcode}," \
                       f"qryflag:{qryflag}," \
                       f"count:{count}," \
                       f"poststr:{poststr}," \
                       f"orgid:{orgid}," \
                       f"trdpwd:{trdpwd}"
        self.kcxp_connect_gpqq('RZRQ')
        response = self.kcxp_api_gpqq('410503', request_data)
        raw = response.split('|')
        print(raw)
        # 可买卖数量
        stkavl = self.get_response_value(raw[13])
        print('KCBP可买卖数量:', stkavl)
        # 成本价格
        costprice = self.get_response_value(raw[16])
        print('KCBP成本价格:', costprice)
        # 股份可取金额
        # print(raw[24])
        profitcost = self.get_response_value(raw[24])
        print('KCBP成本金额:', profitcost)
        return stkavl, costprice, profitcost

#按照资金账号清空全部持仓-仅限自动化环境使用
def zs_del_stkasset(fundid):
    # 接口的URL
    url = 'http://192.168.177.183:8080/bigdata-build/auto/runBuildData?runMode=0&systemNo=RZRQ&EnvNo=AUTO-ZQ&' \
          'dataStr=按照资金账号清空全部持仓-仅限自动化环境使用&dtoStr=[{"fundid":"%s"}]'%(fundid)
    print(url)
    # 发送GET请求
    response = requests.post(url)
    # 检查请求是否成功
    if response.status_code == 200:
        # 获取响应内容
        data = response.json()
        print(data)
    else:
        print('Failed to retrieve data, status code:', response.status_code)



if __name__ == '__main__':
    # KCXPService = KCXPService()
    # KCXPService.kcxp_connect_gpqq()
    # aa = KCXPService.KCBP_410410("1","A002051015","1653100888 ","600100","0S","4.710","1653","6UPBdf8oj8veDwIeDn7MGQ==")
    # aa = KCXPService.KCBP_410502('1653044447','0','','1653','uIu8QxiLW99B1gpaPhgeUg==')
    # aa = KCXPService.KCBP_410503('1','1653101879', 'A001215227','600539', '1', '1', '0','1653','5aFJnJvBVz+Y2pKwuIBxPg==')
    # aa = KCXPService.KCBP_R_410410('2511035312',"1", "E034937988", "3900081778", "510010", "0B", "1.569 ",'0','6','', "2511","yyjGRAjgKPYY0yVSSmK+uA==")
    # aa = KCXPService.KCBP_R_410502('1611072169','3900124911', '0', '', '1611', 'Y7bQn7/4oEozjUM3CbA1Kw==')
    # aa = KCXPService.KCBP_R_410503('1916050015','1','3900149369', 'E047254828','600742 ', '1', '1', '0','1916','z90xRtiGZDEWggxK7AyTog==')
    aa=zs_del_stkasset(3900035380)
    print(aa)





