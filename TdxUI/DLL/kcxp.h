//-----------------------------------------------------------------------------
#ifndef KCBP_WRAPPER_H_
#define KCBP_WRAPPER_H_
//-----------------------------------------------------------------------------
#include <string>
#include <vector>
#include "windows.h"
//-----------------------------------------------------------------------------
using namespace std;
#include "commondef.h"
#include "kcbpcli.h"
//-----------------------------------------------------------------------------

//-----------------------------------------------------------------------------
class CKCBPWrapper
{
public:
	virtual ~CKCBPWrapper();
	CKCBPWrapper();

public:
	int LoginFunc(const char* ip, int port, const char* reqQ, const char* ansQ,
		const char* kcxpUserName, const char* kcxpUserPwd, const char* kcbpName, int timeOut, const char* cmdContent = "");

	int CommonCmdFunc(const char* FuncNo, const char* Para, const char* cmdContent = "");
public:
	//KCBP 连接选项
	tagKCBPConnectOption stKCBPConnection;
	KCBPCLIHANDLE hHandle;
	bool isLogged;
	char szUserName[BUFFER_SIZE_SMALL];
	char szPassword[BUFFER_SIZE_SMALL];
	string retMsg;
	string errMsg;
private:
	bool SplitPara(const char* FuncNo, vector<string>& key, vector<string>& value);
};


#ifdef __cplusplus
extern "C"
{
#endif /* __cplusplus */

	CKCBPWrapper obj;
	__declspec(dllexport) int LoginFunc(const char* ip, int port, const char* reqQ, const char* ansQ,
		const char* kcxpUserName, const char* kcxpUserPwd, const char* kcbpName, int timeOut, const char* cmdContent = "")
	{
		//obj.LoginFunc(ip, port);
		return { obj.LoginFunc(ip, port, reqQ, ansQ, kcxpUserName, kcxpUserPwd, kcbpName, timeOut, cmdContent = "") };
	}

	__declspec(dllexport) int CommonCmdFunc(const char* FuncNo, const char* Para, const char* cmdContent = "")
	{
		return { obj.CommonCmdFunc(FuncNo, Para, cmdContent = "") };
	}

#ifdef __cplusplus
}
#endif
#endif
