import os
import sys

import pytest
# from config.configInfo import ROOT_DIR
# from common.read_xlsx import list_to_xlsx


sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

# par = {}
# @pytest.fixture(scope="module")
# def tdx_case_data(request):
#     par['市场'] = request.param['市场']
#     par['成交策略'] = request.param['成交策略']
#     par['交易类型'] = request.param['交易类型']
#     par['证券类型'] = request.param['证券类型']
#     par['品种'] = request.param['品种']
#     par['委托方式'] = request.param['委托方式']
#     par['价格'] = request.param['价格']
#     par['委托数量'] = request.param['委托数量']
#
#     return par


# @pytest.hookimpl(hookwrapper=True, tryfirst=True)
# def pytest_runtest_makereport(item, call):
#     print("------------------------Start---------------------------")
#     out = yield  # 钩子函数的调用结果
#     report = out.get_result()  # 获取用例执行结果
#
#     if report.when == "call":
#         print('测试报告：%s' % report)
#         print('步骤：%s' % report.when)
#         print('nodeid：%s' % report.nodeid)
#         print('description:%s' % str(item.function.__doc__))
#         print(('运行结果: %s' % report.outcome))
#     print("------------------------End---------------------------")
#     # casedate = os.path.join(ROOT_DIR, 'report', 'report_1.xlsx')
#     # result = report.outcome
#     # list_to_xlsx(result[12], casedate)


# def pytest_runtest_makereport(item):
#     """
#     当测试失败的时候，自动截图，展示到html报告中
#     :param item:
#     """
#     pytest_html = item.config.pluginmanager.getplugin('html')
#     outcome = yield
#     report = outcome.get_result()
#     extra = getattr(report, 'extra', [])
#
#     if report.when == 'call' or report.when == "setup":
#         xfail = hasattr(report, 'wasxfail')
#         if (report.skipped and xfail) or (report.failed and not xfail):
#             file_name = report.nodeid.replace("::", "_")+".png"
#             screen_img = _capture_screenshot()
#             if file_name:
#                 html = '<div><img src="data:image/png;base64,%s" alt="screenshot" style="width:600px;height:300px;" ' \
#                        'οnclick="window.open(this.src)" align="right"/></div>' % screen_img
#                 extra.append(pytest_html.extras.html(html))
#         report.extra = extra

#
# def _capture_screenshot():
#     '''
#     截图保存为base64，展示到html中
#     :return:
#     '''
#     driver = None
#     # return driver.get_screenshot_as_base64()
#
