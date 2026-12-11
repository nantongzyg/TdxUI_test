#encoding: utf-8
import datetime
import logging, time, os
# from config.conf import *
from config.configInfo import LOG_PATH
import sys


# # # 保存控制台print日志信息
# # class Logger(object):
# #     def __init__(self, filename='default.log', stream=sys.stdout):
# #         self.terminal = stream
# #         self.log = open(filename, 'w')
# #
# #     def write(self, message):
# #         self.terminal.write(message)
# #         self.log.write(message)
# #
# #     def flush(self):
# #         pass
#
# # 将控制台的结果输出到tdx.log文件，可以改成tdx.txt
# sys.stdout = Logger('tdx.log', sys.stdout)
# sys.stderr = Logger('tdx.log_file', sys.stderr)
class Logger:

      # logger信息
    def __init__(self):
        # self.logname = os.path.join(LOG_PATH, "H5-{}.log".format(time.strftime("%Y%m%d")))
        self.logname = os.path.join(LOG_PATH, "TDX.log")
        self.logger = logging.getLogger("log")
        self.logger.setLevel(logging.DEBUG)

        self.formater = logging.Formatter(
            '[%(asctime)s][%(filename)s %(lineno)d][%(levelname)s]: %(message)s')

        self.filelogger = logging.FileHandler(self.logname, mode='a', encoding="UTF-8")
        self.console = logging.StreamHandler()
        self.level = self.console.setLevel(logging.INFO)
        self.filelogger.setLevel(logging.INFO)
        self.filelogger.setFormatter(self.formater)
        self.console.setFormatter(self.formater)
        self.logger.addHandler(self.filelogger)
        self.logger.addHandler(self.console)


logger = Logger().logger


def info(param):
    return None