#include "kcxp.h"
#include<iostream>

#include "kcbpcli.h"
#pragma comment(lib,"KCBPCli.lib")


CKCBPWrapper::CKCBPWrapper()
{
	isLogged = false;
	memset(&stKCBPConnection, 0, sizeof(stKCBPConnection));
}

CKCBPWrapper::~CKCBPWrapper()
{

}

int CKCBPWrapper::LoginFunc(const char* ip, int port, const char* reqQ, const char* ansQ,
	const char* kcxpUserName, const char* kcxpUserPwd, const char* kcbpName, int timeOut, const char* cmdContent)
{
	cout << "登录" << endl;
	if (isLogged != true)
	{
		printf(cmdContent);
		int nRet;

		strcpy_s(szUserName, kcxpUserName);
		strcpy_s(szPassword, kcxpUserPwd);

		strcpy_s(stKCBPConnection.szServerName, kcbpName);
		stKCBPConnection.nProtocal = 0;
		strcpy_s(stKCBPConnection.szAddress, ip);
		stKCBPConnection.nPort = port;
		strcpy_s(stKCBPConnection.szSendQName, reqQ);
		strcpy_s(stKCBPConnection.szReceiveQName, ansQ);

		/*新建KCBP实例*/
		if ((nRet = KCBPCLI_Init(&hHandle)) != 0)
		{
			printf("KCBPCLI_Init error\n");
			return nRet;
		}

		/*连接KCBP服务器*/
		if ((nRet = KCBPCLI_SetConnectOption(hHandle, stKCBPConnection)) != 0)
		{
			printf("KCBPCLI_SetConnectOption error\n");
			KCBPCLI_Exit(hHandle);
			return nRet;
		}

		if ((nRet = KCBPCLI_SetCliTimeOut(hHandle, timeOut)) != 0)
		{
			printf("KCBPCLI_SetCliTimeOut Error\n");
			KCBPCLI_Exit(hHandle);
			return nRet;
		}

		printf("Connecting %s:%d, ReqQ:%s, AnsQ:%s ... ...\n",
			stKCBPConnection.szAddress, stKCBPConnection.nPort,
			stKCBPConnection.szSendQName, stKCBPConnection.szReceiveQName);

		nRet = KCBPCLI_SQLConnect(hHandle, stKCBPConnection.szServerName, szUserName, szPassword);
		cout <<  "连接状态：" << nRet << endl;
		if (nRet)
		{
			printf("Connect Failure ErrCode= %d\n", nRet);
			return nRet;
		}
		printf("Connect success!\n\n");
		isLogged = true;
		return SUCCESS;
	}
	else
	{
		return SUCCESS;
	}
}


//-----------------------------------------------------------------------------
/**
* @brief
* @param
* @return
*/
//-----------------------------------------------------------------------------
int CKCBPWrapper::CommonCmdFunc(const char* FuncNo, const char* Para, const char* cmdContent)
{
	//printf(cmdContent);
	cout << "cmdContent: " << cmdContent << endl;
	vector<string> key_tmp;
	vector<string> value_tmp;
	char szErrMsg[BUFFER_SIZE_SMALL] = "";
	char szTmpbuf[BUFFER_SIZE_LARGE] = "";
	int  nErrCode = 0;
	int nRet = 0;
	int nCol = 0;
	int nRows = 0;
	retMsg.clear();
	errMsg.clear();

	//解析入参
	if (!SplitPara(Para, key_tmp, value_tmp)) {
		printf("Para is error\n");
		return -11111;
	}
	/*初始化传入参数缓冲区*/
	if (hHandle == 0) {
		printf("KCBP is not connection error\n");
		return -22222;
	}
	nRet = KCBPCLI_BeginWrite(hHandle);
	cout << "nRet: " << nRet << endl;
	if (nRet != 0)
	{
		printf("KCBPCLI_BeginWrite error\n");
		return nRet;
	}

	for (unsigned int i = 0; i < key_tmp.size(); i++)
	{
		cout << "循环" << i << endl;
		cout << "key_tmp[i]:" << key_tmp[i].c_str() << endl;

		if (strcmp(key_tmp[i].c_str(), "orgid") == 0)
		{
			if (KCBPCLI_SetSystemParam(hHandle, KCBP_PARAM_RESERVED, (char*)value_tmp[i].c_str()))   //设置营业部代码
			{
				//printf("KCBPCLI_SetSystemParam error\n");
				cout << "KCBPCLI_SetSystemParam error\n" << endl;
				cout << "nRet: " << nRet << endl;
				return nRet;
			}
		}

		cout << "入参的K的值:" << value_tmp[i].c_str() << endl;
		KCBPCLI_SetValue(hHandle, (char*)key_tmp[i].c_str(), (char*)value_tmp[i].c_str());
	}

	/*客户端向服务器提交请求*/
	cout << "请求前nRet: " << nRet << endl;
	cout << "请求前hHandle: " << hHandle << endl;
	cout << "请求前(char*)FuncNo: " << (char*)FuncNo << endl;
	cout << "请求前(char*)Para: " << (char*)Para << endl;

	nRet = KCBPCLI_SQLExecute(hHandle, (char*)FuncNo);
	cout << "客户端向服务器提交请求nRet: " << nRet << endl;

	//nRet = KCBPCLI_CallProgramAndCommit(hHandle, (char*)FuncNo);
	//cout << "客户端向服务器提交请求nRet: " << nRet << endl;
	if (nRet != 0)
	{
		printf("SqlExecute Program %s Failure ErrCode=%d\n", FuncNo, nRet);
		printf("KCBP错误返回码一般小于2000\n");
		if (nRet == 1002)
		{
			printf("被调用的LBM在KCBP Server端未定义\n");
		}
		if (nRet == 1004)
		{
			printf("被调用的LBM不能加载，可能是路径错误\n");
		}
		if (nRet == 1006)
		{
			printf("被调用的LBM入口函数定义错误，在动态库中找不到该入口\n");
		}
		printf("KCXP的错误返回码一般大于2000\n");
		if (nRet == 2003 || nRet == 2004
			|| nRet == 2055 || nRet == 2054)
		{
			KCBPCLI_SQLDisconnect(hHandle);
			nRet = KCBPCLI_SQLConnect(hHandle, stKCBPConnection.szServerName, szUserName, szPassword);
			//nRet = KCBPCLI_ConnectServer(hHandle, stKCBPConnection.szServerName, szUserName, szPassword);
		}
		return nRet;
	}

	printf("===============KCBPCLI_SQLExecute Success \n");

	nErrCode = 0;
	KCBPCLI_GetErrorCode(hHandle, &nErrCode);
	if (nErrCode != 0)
	{
		KCBPCLI_GetErrorMsg(hHandle, szErrMsg);
		printf("ErrCode:%d, ErrMsg:%s\n", nErrCode, szErrMsg);
		errMsg = szErrMsg;
		return nErrCode;
	}
	printf("===============KCBPCLI result has No Error \n");

	nErrCode = KCBPCLI_RsOpen(hHandle);
	if (nErrCode != 0 && nErrCode != 100)
	{
		printf("KCBPCLI_RsOpen ErrCode=%d\n", nErrCode);
		return nErrCode;
	}
	printf("===============KCBPCLI result RsOpen Success \n");

	int nErr = 0;
	nErr = KCBPCLI_SQLNumResultCols(hHandle, &nCol);
	if (nErr != 0)
	{
		printf("KCBPCLI_SQLNumResultCols fail\n");
		return nErr;
	}
	printf("===============KCBPCLI_SQLNumResultCols Success \n");
	int nErrFetch = 0;
	nErrFetch = KCBPCLI_SQLFetch(hHandle);
	//nErrFetch = KCBPCLI_RsFetchRow(hHandle);
	if (nErrFetch != 0)
	{
		printf("SQLFetch return %d\n", nErrFetch);
		return nErrFetch;
	}
	printf("===============KCBPCLI_SQLFetch Success \n");


	printf("=======  分割线  ======== \n");
	cout << "szTmpbuf:" << szTmpbuf << endl;
	//if (KCBPCLI_RsGetColByName(hHandle, "CUST_CODE", szTmpbuf))
	////if (KCBPCLI_RsGetColByName(hHandle, "CODE", szTmpbuf))
	//{
	//	printf("Get CODE Fail\n");
	//	return nErrCode;
	//}
	//printf("===============KCBPCLI_RsGetColByName Success \n");

	/*if (strcmp(szTmpbuf, "0") != 0)
	{
		printf("error code :%s ", szTmpbuf);
		nErrCode = atoi(szTmpbuf);
		KCBPCLI_RsGetColByName(hHandle, "LEVEL", szTmpbuf);
		printf("error level :%s ", szTmpbuf);
		KCBPCLI_RsGetColByName(hHandle, "MSG", szTmpbuf);
		printf("error msg :%s\n", szTmpbuf);
		errMsg = szTmpbuf;
		return nErrCode;
	}
	printf("===============KCBPCLI_SQLMoreResults szTmpbuf=%s \n", szTmpbuf);*/
	nRows = 0;
	if (KCBPCLI_SQLMoreResults(hHandle) == 0)
	{		/*0 有后续结果集，其它无*/
		printf("===============KCBPCLI_SQLMoreResults Success \n");
		KCBPCLI_SQLNumResultCols(hHandle, &nCol);
		printf("===============KCBPCLI_SQLNumResultCols nCol=%d \n", nCol);
		while (!KCBPCLI_RsFetchRow(hHandle))
		{
			for (int i = 1; i <= nCol; i++)
			{
				KCBPCLI_RsGetColName(hHandle, i, szTmpbuf, sizeof(szTmpbuf) - 1);
				printf("%s", szTmpbuf);
				retMsg.append(szTmpbuf);
				//ltrim(szTmpbuf);
				KCBPCLI_RsGetColByName(hHandle, szTmpbuf, szTmpbuf);
				printf("=%s;", szTmpbuf);
				retMsg.append("=");
				retMsg.append(szTmpbuf);
				retMsg.append(",");
			}
			//去除最后一个逗号
			retMsg.erase(retMsg.rfind(','));
			printf("\n");
			nRows++;
			retMsg.append(";");
		}
		printf("===============KCBPCLI_RsFetchRow Success \n");
		if (retMsg.rfind(';') != std::string::npos) {
			retMsg.erase(retMsg.rfind(';'));//去除最后一个分号
		}
	}

	printf("Rows = %d\n", nRows);
	KCBPCLI_SQLCloseCursor(hHandle);


	return SUCCESS;
}

//-----------------------------------------------------------------------------
/**
* @brief
* @param
* @return
*/
//-----------------------------------------------------------------------------
bool CKCBPWrapper::SplitPara(const char* FuncNo, vector<string>& key, vector<string>& value)
{
	string src = FuncNo;
	string one_key_value;
	size_t start_pos = 0;
	size_t end_pos = 0;

	size_t start_pos_sub = 0;
	size_t end_pos_sub = 0;

	if (src.at(0) == ',')
	{
		src = src.substr(1, src.length());
	}

	while ((end_pos = src.find(',', start_pos)) != string::npos)
	{
		one_key_value = src.substr(start_pos, end_pos - start_pos);
		end_pos_sub = one_key_value.find(':', 0);
		if (end_pos_sub != string::npos)
		{
			key.push_back(one_key_value.substr(start_pos_sub, end_pos_sub - start_pos_sub));
			value.push_back(one_key_value.substr(end_pos_sub + 1, one_key_value.size() - end_pos_sub));
			start_pos = end_pos + 1;
		}
		else
		{
			printf("param is error\n");
			return false;
		}
	}

	//最后一个参数没有,号
	one_key_value = src.substr(start_pos);
	end_pos_sub = one_key_value.find(':', 0);
	if (end_pos_sub != string::npos)
	{

		key.push_back(one_key_value.substr(start_pos_sub, end_pos_sub - start_pos_sub));
		value.push_back(one_key_value.substr(end_pos_sub + 1, one_key_value.size() - end_pos_sub));
		start_pos = end_pos + 1;

	}
	return true;
}
//
//int main()
//{
//
//	CKCBPWrapper* tmp = new CKCBPWrapper();
//
//	//连接融资融券
//	//tmp->LoginFunc("10.103.30.1", 21000, "req_app_rzrq38", "ans_app_rzrq38", "KCXP00", "888888", "KBSS", 60);
//	//股东查询
//	//tmp->CommonCmdFunc("410501", "custid:1644037303,custorgid:1644,trdpwd:oYbmAM6HDU+rGjIlN8ug7A==,netaddr:192.168.19.1,orgid:1644,operway:1,ext:0,custcert:,netaddr2:,ticket:,operid:,operpwd:,funcid:410501,fundid:3900068715,market:1,secuid:,qryflag:1,count:1,poststr:");
//	//固定入参：功能号funcid，客户代码custid，客户机构custorgid，交易密码trdpwd，操作站点netaddr，操作机构orgid，操作方式operway，扩展ext，客户证书custcert，柜员代码operid，柜员密码operpwd，统一认证票据ticket
//	//请求数据：资金账户fundid:3900068715,交易市场market:1,股东代码secuid:,查询方向qryflag:1,请求行数count:1,定位串poststr:
//	//用户登录
//	//tmp->CommonCmdFunc("410301", "custid:1644037303,custorgid:1644,trdpwd:oYbmAM6HDU+rGjIlN8ug7A==,netaddr:192.168.19.1,orgid:1644,operway:1,ext:0,custcert:,netaddr2:,ticket:,operid:,operpwd:,inputtype:Z,inputid:1644037303");
//	//请求数据：登录类型inputtype，登录标识inputid
//
//	//集中交易
//	//tmp->LoginFunc("10.103.30.1", 21000, "req_app_jzjy15", "ans_app_jzjy15", "KCXP00", "888888", "", 60);
//
//	// 股票期权
//	tmp->LoginFunc("10.102.20.53", 21000, "req_app_gpqq40_s", "ans_app_gpqq40_s", "KCXP00", "888888", "testkcxp", 30);
//	//tmp->CommonCmdFunc("L2934000", "F_FUNCTION:L2934000,F_OP_USER:999999,F_OP_ROLE:2,F_CHANNEL:2,F_SESSION:0,INT_ORG:2114,F_RUNTIME:9294354,OPER_TYPE:0,F_OP_SITE:IIP@3D192.168.0.1@3DIIP@3D192.168.0.1 IIP@3D192.168.0.1,CUST_CODE:000001", "clienttest");
//	//tmp->CommonCmdFunc("L2934000", "CUST_CODE:000001");
//
//	//可用资金查询
//	tmp->CommonCmdFunc("L2934000", "F_OP_ROLE:1,F_OP_SITE:IIP@3D192.168.0.1@3DIIP@3D192.168.0.1 IIP@3D192.168.0.1,F_CHANNEL:2,F_SESSION:0,F_FUNCTION:L2934000,F_RUNTIME:9294354,F_OP_ORG:2114,CUST_CODE:000001");
//	//请求包：操作用户角色F_OP_ROLE，操作站点F_OP_SITE，操作渠道F_CHANNEL，会话凭证F_SESSION，功能代码F_FUNCTION，调用时间F_RUNTIME，操作机构F_OP_ORG
//	//
//
//	return 0;
//}