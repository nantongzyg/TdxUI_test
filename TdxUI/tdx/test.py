import requests
import json


#def CZpasswordB(self, fundid, password):

fundid = "1653021888"
sno = '314214'
#password = '135246'
url = "http://192.168.177.183:8080/bigdata-build/auto/runBuildData"
#重置密码
# params = {
#     "runMode": 0,
#     "systemNo": "JZJY",
#     "EnvNo": "AUTO-ZQ",
#     "dataStr": "修改交易密码",
#     "dtoStr": json.dumps([{"fund_acc": fundid}])
# }

params = {
    "runMode": 0,
    "systemNo": "APPAUTO",
    "EnvNo": "AUTO-ZQ",
    "dataStr": "集中交易_获取当日委托",
    "dtoStr": json.dumps([{"custid": fundid}, {"sno": sno}])
}
headers = {
    "Content-Type": "application/json"
}
resp = requests.get(url, headers=headers, params=params)

print("完整请求地址：", resp.url)
print("返回结果：", resp.text)