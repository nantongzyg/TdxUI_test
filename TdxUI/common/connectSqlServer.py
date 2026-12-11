# -*- coding: utf-8 -*-

import pyodbc
from config.configInfo import JZJY_DbName, JZJY_DbUser, JZJY_DbPwd, JZJY_DbPort, JZJY_DbIp, RZRQ_DbIp, RZRQ_DbUser, \
    RZRQ_DbPwd, RZRQ_DbPort, RZRQ_DbName ,JZJYB_DbName, JZJYB_DbUser, JZJYB_DbPwd, JZJYB_DbPort, JZJYB_DbIp


class SqlServerDb:

    def sql_select(self, sql, db_type):
        """
        执行select语句
        """
        if db_type == 'JZJY':
            # print("开始连接JZJY数据库")
            connect_string = "Driver={SQL Server};UID=%s;PWD=%s;Server=%s;Port=%s;Database=%s" % (
                JZJY_DbUser, JZJY_DbPwd, JZJY_DbIp, JZJY_DbPort, JZJY_DbName)
            self.conn = pyodbc.connect(connect_string)

        elif db_type == 'JZJYB':
            # print("开始连接JZJY数据库")
            connect_string = "Driver={SQL Server};UID=%s;PWD=%s;Server=%s;Port=%s;Database=%s" % (
                JZJYB_DbUser, JZJYB_DbPwd, JZJYB_DbIp, JZJYB_DbPort, JZJYB_DbName)
            self.conn = pyodbc.connect(connect_string)

        elif db_type == 'RZRQ':
            # print("开始连接RZRQ数据库")
            connect_string = "Driver={SQL Server};UID=%s;PWD=%s;Server=%s;Port=%s;Database=%s" % (
                RZRQ_DbUser, RZRQ_DbPwd, RZRQ_DbIp, RZRQ_DbPort, RZRQ_DbName)
            self.conn = pyodbc.connect(connect_string)

        else:
            print('参数错误')

        # if self.conn:
        #     print("------连接数据库成功！------")
        # 创建游标
        self.cur = self.conn.cursor()
        # 执行SQL语句
        self.cur.execute(sql)
        # 使用 fetchall() 获取查询结果
        data = self.cur.fetchall()
        # print(data)
        # 关闭游标
        self.cur.close()
        # 关闭数据库连接
        self.conn.close()
        return data

    def sql_dml(self, sql, db_type):
        """
        执行增删改
        """
        if db_type == 'JZJY':
            # print("开始连接JZJY数据库")
            connect_string = "Driver={SQL Server};UID=%s;PWD=%s;Server=%s;Port=%s;Database=%s" % (
                JZJY_DbUser, JZJY_DbPwd, JZJY_DbIp, JZJY_DbPort, JZJY_DbName)
            self.conn = pyodbc.connect(connect_string)

        elif db_type == 'RZRQ':
            # print("开始连接RZRQ数据库")
            connect_string = "Driver={SQL Server};UID=%s;PWD=%s;Server=%s;Port=%s;Database=%s" % (
                RZRQ_DbUser, RZRQ_DbPwd, RZRQ_DbIp, RZRQ_DbPort, RZRQ_DbName)
            self.conn = pyodbc.connect(connect_string)
        else:
            print('参数错误')

        # if self.conn:
        #     print("------连接数据库成功！------")
        # 创建游标
        self.cur = self.conn.cursor()

        try:
            # 执行SQL语句
            self.cur.execute(sql)
            # 提交到数据库执行
            self.conn.commit()
        except Exception as e:
            print(e)
            # 发生错误时回滚
            self.conn.rollback()
        # 关闭游标
        self.cur.close()
        # 关闭数据库连接
        self.conn.close()

#
# if __name__ == '__main__':
#     SqlServerDb().sql_dml("update secuid set securight='0N,2i,2h,2j' where custid='1653032985' and secuid='0000055555'",'JZJY')
