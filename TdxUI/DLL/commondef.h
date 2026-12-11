#ifndef COMMON_DEF_H_
#define COMMON_DEF_H_
//-----------------------------------------------------------------------------
//Debug Control Var
//-----------------------------------------------------------------------------
//#define TRADE_SERVICE_DEBUG	1
//#define TRADE_CTRL_SERVICE_DEBUG	1
//#define QUOT_SERVICE_DEBUG	1
//#define MMDB_SERVICE_DEBUG	1
//#define TECH_CTRL_SERVICE_DEBUG	1
//-----------------------------------------------------------------------------
#define BUFFER_SIZE_LARGE	1024
#define BUFFER_SIZE_MEDIAN	512
#define BUFFER_SIZE_SMALL	128
#define BUFFER_SIZE_LITTLE	32
//-----------------------------------------------------------------------------
//用8个字节的包头表示发送的总大小，必要时候扩大
//-----------------------------------------------------------------------------
#define PACKAGE_LENGTH_HEADER 8
//-----------------------------------------------------------------------------
#define  TradeServiceFuncError   100000000
#define  TradeCtrlServiceFuncError   100000001
#define  QuotServiceFuncError   100000002
#define  MMDBServiceFuncError   100000003
#define  TechCtrlServiceFuncError   100000004
#define  Level2ServiceFuncError   100000005
#define  ClientServiceFuncError   100000006
#define  XSpeedLevel2ServiceFuncError   100000007
#define  RunV6ServiceFuncError   100000008
//-----------------------------------------------------------------------------
#define SUCCESS		0
#define FAIL	-1
//-----------------------------------------------------------------------------
//<<<--- added by Zhang.Yingnan @ 20140507
#ifndef _STRCPY_
#define _STRCPY_( bytearray, strinput )                         \
do{                                                             \
    strncpy(bytearray.buf,strinput,bytearray.Length() - 1);     \
}while(0)
#endif
//-----------------------------------------------------------------------------
#endif//COMMON_DEF_H_
