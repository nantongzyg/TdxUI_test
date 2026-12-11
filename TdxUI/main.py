# -*- coding: utf-8 -*-
import datetime
import pytest

if __name__ == '__main__':
    starttime = datetime.datetime.now()
    # pytest.main()
    pytest.main(['./tdx/jzjy'])
    endtime = datetime.datetime.now()
    print("总运行时间：" + str((endtime - starttime).seconds) + " 秒")
