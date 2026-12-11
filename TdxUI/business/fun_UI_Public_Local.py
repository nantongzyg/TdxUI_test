# -*- coding: utf-8 -*-
"""
fun_UI_Public_Local.py — 本地扩展方法（r232 合并产物 2026-11-03）
由 fun_UI_Public.py 末尾 import 触发，setattr 挂载到 UIFunction。
覆盖方法 click_classic_sr_repay 为本地平铺版——上游若更新该方法需人工同步本文件。
"""
import autoit
from pywinauto import keyboard
import re
import time
import uiautomation as uiauto
from business.fun_UI_Public import UIFunction

def _get_batch_subscribe_sno(self, timeout=10):
    """批量申购确认后取提示框原文（批量逐笔结果含成功/失败明细）。

    结果"提示"框是页面内 HTML 悬浮面板，不是 Win32 窗口（2026-10-15 探针实证：
    弹框开着时 TDX 无标题"提示"的窗口，autoit 标题通道必然失败）；正文在批量
    申购页 Internet Explorer_Server 子树的 TextControl 中，走 UIA 读取。
    另保留 autoit "提示"窗回退，兼容原生提示窗链路。
    """
    hit_keys = ('委托已提交', '委托失败', '委托编号')

    def _find_ie(ctrl, depth):
        if depth > 12:
            return None
        try:
            if ctrl.ClassName == 'Internet Explorer_Server':
                return ctrl
        except Exception:
            return None
        try:
            children = ctrl.GetChildren()
        except Exception:
            return None
        for child in children:
            found = _find_ie(child, depth + 1)
            if found is not None:
                return found
        return None

    def _collect_text(ctrl, depth, out):
        if depth > 6:
            return
        try:
            if ctrl.ControlTypeName == 'TextControl':
                name = ctrl.Name
                if name and any(k in name for k in hit_keys):
                    out.append(name.strip())
        except Exception:
            pass
        try:
            children = ctrl.GetChildren()
        except Exception:
            return
        for child in children:
            _collect_text(child, depth + 1, out)

    deadline = time.time() + timeout
    while time.time() < deadline:
        # 通道1：HTML 提示面板（批量页 IE_Server 子树）
        try:
            ie = _find_ie(self.AutoMainWin, 0)
            if ie is not None:
                lines = []
                _collect_text(ie, 0, lines)
                if lines:
                    return '\n'.join(lines)
        except Exception:
            pass
        # 通道2：原生"提示"窗口回退
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('提示'):
            prompt = autoit.win_get_text('提示')
            rows = [ln.strip() for ln in prompt.split('\n')
                    if ln.strip() and ln.strip() not in ('确认', '取消', '放弃', 'Button3')]
            if rows:
                return '\n'.join(rows)
        time.sleep(0.5)
    raise Exception(f'批量申购确认后 {timeout}s 内未取到提示内容，取不到委托信息')

def open_new_stock_batch_page(self):
    """打开新股批量申购页，全选后提交并确认。"""
    # 点击经典交易，方法内会执行最大化
    self.clickbuysell()
    # 子菜单不可见时先展开父菜单
    menu = self.AutoMainWin.TreeItemControl(Name='新股批量申购')
    if not menu.Exists(1):
        parent = self.AutoMainWin.TreeItemControl(Name='新股新债申购')
        if not parent.Exists(3):
            raise Exception("左侧菜单 新股新债申购 未出现，请检查经典交易页面是否加载成功")
        parent.Click()
        time.sleep(0.5)

    # 点击新股批量申购
    menu = self.AutoMainWin.TreeItemControl(Name='新股批量申购')
    menu.Click()
    time.sleep(0.5)

    # 等待全选按钮，作为页面加载完成标志
    select_all = self.AutoMainWin.ButtonControl(Name='全选')

    # 点击全选
    select_all.Click()
    time.sleep(0.5)

    # 点击批量申购
    submit = self.AutoMainWin.ButtonControl(Name='批量申购')
    if not submit.Exists(3):
        raise Exception("批量申购按钮未出现")
    submit.Click()
    time.sleep(0.5)

    # 等待 HTML 申购确认弹窗
    confirm_dialog = self.AutoMainWin.PaneControl(Name='新股申购确认')
    if not confirm_dialog.Exists(3):
        confirm_dialog = self.AutoMainWin.PaneControl(Name='批量申购')
    if not confirm_dialog.Exists(3):
        raise Exception("新股批量申购确认弹窗未出现")

    # 在确认弹窗内点击确定
    confirm = confirm_dialog.ButtonControl(Name='确定')
    if not confirm.Exists(3):
        raise Exception("新股批量申购确认弹窗内未找到确定按钮")
    confirm.Click()
    time.sleep(0.5)
    sno = self._get_batch_subscribe_sno()
    return {'confirm_clicked': True, 'sno': sno}

def apply_new_bond(self):
    """打开新债批量申购页，申购并确认完成弹框。"""
    # 点击经典交易，公共方法内会执行最大化
    self.clickbuysell()
    # 子菜单不可见时先展开父菜单
    menu = self.AutoMainWin.TreeItemControl(Name='新债批量申购')
    if not menu.Exists(1):
        parent = self.AutoMainWin.TreeItemControl(Name='新股新债申购')
        if not parent.Exists(3):
            raise Exception("左侧菜单 新股新债申购 未出现，请检查经典交易页面是否加载成功")
        parent.Click()
        time.sleep(0.5)

    # 点击新债批量申购
    menu = self.AutoMainWin.TreeItemControl(Name='新债批量申购')
    menu.Click()
    time.sleep(0.5)

    # 等待申购按钮，作为页面加载完成标志
    apply_button = self.AutoMainWin.ButtonControl(Name='申 购')

    # 点击申购
    apply_button.Click()
    time.sleep(0.5)

    # 点击申购确认弹窗
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(3):
        raise Exception("新债申购确认弹窗未出现")
    confirm.Click()
    time.sleep(1)

    # 确认后出现的 7015 弹框即结果提示框，直接读取；
    # 原"等待申购完成弹框并再次点击"会把待读内容点掉，已删除
    sno = self._get_batch_subscribe_sno()
    return {'confirm_clicked': True, 'finish_confirmed': True, 'sno': sno}

def apply_new_stock(self, stkcode, price, qty):
    """打开新股申购页，输入代码、价格、数量并确认结果。"""
    # 点击经典交易，公共方法内会执行最大化
    self.clickbuysell()
    # 子菜单不可见时先展开父菜单
    menu = self.AutoMainWin.TreeItemControl(Name='新股申购')
    if not menu.Exists(1):
        parent = self.AutoMainWin.TreeItemControl(Name='新股新债申购')
        if not parent.Exists(3):
            raise Exception("左侧菜单 新股新债申购 未出现，请检查经典交易页面是否加载成功")
        parent.Click()
        time.sleep(0.5)

    # 点击新股申购
    menu = self.AutoMainWin.TreeItemControl(Name='新股申购')
    menu.Click()
    time.sleep(0.5)

    # 定位新股代码输入框并输入代码
    code_input = self.AutoMainWin.EditControl(AutomationId='12023')
    if not code_input.Exists(5):
        raise Exception("新股代码输入框 12023 未出现")
    code_input.Click()
    time.sleep(0.2)
    uiauto.SendKeys(str(stkcode), charMode=False)
    time.sleep(0.5)

    # 定位申购价格输入框；先清空默认值再输入
    price_input = self.AutoMainWin.EditControl(AutomationId='12024')
    price_input.Click()
    time.sleep(0.2)
    price_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(price), charMode=False)
    time.sleep(0.3)

    # 定位申购数量输入框并输入数量
    qty_input = self.AutoMainWin.EditControl(AutomationId='12025')
    qty_input.Click()
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 点击申购按钮
    apply_button = self.AutoMainWin.ButtonControl(Name='申 购')
    apply_button.Click()
    time.sleep(0.5)

    # 点击申购确认弹框
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("新股申购确认弹框未出现")
    confirm.Click()
    time.sleep(1)

    # 点击结果框确认
    result_confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not result_confirm.Exists(5):
        raise Exception("新股申购结果框未出现")
    sno = self.setPromptSno()
    result_confirm.Click()
    time.sleep(0.5)
    return {
        'stkcode': str(stkcode),
        'price': str(price),
        'qty': str(qty),
        'confirm_clicked': True,
        'result_confirmed': True,
        'sno': str(sno).strip(),
    }

def tdx_classic_banktrsec(self, trtype, moneytype, price):
    """
    经典交易-银证转账。

    :param trtype: 业务类型，'银行转证券' / '证券转银行'
    :param moneytype: 币种，'人民币' / '美元' / '港币'
    :param price: 转账金额
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易并最大化
    self.clickbuysell()

    # 2. 左侧菜单：银证业务；子菜单不可见时先展开父菜单
    submenu = self.AutoMainWin.TreeItemControl(Name='银证转账')
    if not submenu.Exists(1):
        menu = self.AutoMainWin.TreeItemControl(Name='银证业务')
        if not menu.Exists(3):
            raise Exception("左侧菜单 银证业务 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 子菜单：银证转账
    submenu = self.AutoMainWin.TreeItemControl(Name='银证转账')
    if not submenu.Exists(3):
        raise Exception("左侧子菜单 银证转账 未出现")
    submenu.Click()
    time.sleep(1)

    # 4. 转账方式：按业务类型选择
    transfer_type_map = {
        '银行转证券': '银行转证券(转入)',
        '证券转银行': '证券转银行(转出)',
    }
    if trtype not in transfer_type_map:
        raise Exception(f"业务类型 {trtype} 不支持")
    combo = self.AutoMainWin.ComboBoxControl(AutomationId='1127')
    if not combo.Exists(3):
        raise Exception("转账方式选择框 1127 未出现")
    combo.Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(Name=transfer_type_map[trtype]).Click()
    time.sleep(0.5)

    # 4.1 银行密码（默认 123123）
    # 密码框是 AfxWnd42 自定义控件，pywinauto 按键不生效，用 uiautomation
    bank_pwd = self.AutoMainWin.PaneControl(AutomationId='1104')
    bank_pwd.Click()
    time.sleep(0.3)
    uiauto.SendKeys('123123', charMode=False)
    time.sleep(0.2)

    # 4.2 资金密码（默认 123123）
    fund_pwd = self.AutoMainWin.PaneControl(AutomationId='1218')
    fund_pwd.Click()
    time.sleep(0.3)
    uiauto.SendKeys('123123', charMode=False)
    time.sleep(0.2)

    # 5. 币种：按 moneytype 选择
    if moneytype not in ('人民币', '美元', '港币'):
        raise Exception(f"币种 {moneytype} 不支持")
    self.AutoMainWin.ComboBoxControl(AutomationId='1762').Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(Name=moneytype).Click()
    time.sleep(0.5)

    # 6. 转账金额：输入 price
    if str(price).strip() == '':
        raise Exception("转账金额为空")
    amount_input = self.AutoMainWin.EditControl(AutomationId='1618')
    amount_input.Click()
    time.sleep(0.2)
    amount_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(price), charMode=False)
    time.sleep(0.5)

    # 7. 点击转账按钮
    submit = self.AutoMainWin.ButtonControl(AutomationId='2010')
    submit.Click()
    time.sleep(1)

    # 8. 确认提示弹框：点击确认
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("转账确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 9. 读取结果提示框流水号，并关闭提示框
    sno = self.setPromptSno()
    confirm = self.AutoMainWin.ButtonControl(Name='确认')
    if not confirm.Exists(3):
        raise Exception("转账结果提示框的确认按钮未出现")
    confirm.Click()
    time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}

def tdx_classic_multi_banktransfer(self, direction, price):
    """
    经典交易-多银行主辅转账。

    :param direction: 转账方向，'主转辅' / '辅转主'（模板中位于“币种”列）
    :param price: 转账金额
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易并最大化
    self.clickbuysell()

    # 2. 左侧菜单：银证业务；子菜单不可见时先展开父菜单
    submenu = self.AutoMainWin.TreeItemControl(Name='多银行主辅转账')
    if not submenu.Exists(1):
        menu = self.AutoMainWin.TreeItemControl(Name='银证业务')
        if not menu.Exists(3):
            raise Exception("左侧菜单 银证业务 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 子菜单：多银行主辅转账
    submenu = self.AutoMainWin.TreeItemControl(Name='多银行主辅转账')
    if not submenu.Exists(3):
        raise Exception("左侧子菜单 多银行主辅转账 未出现")
    submenu.Click()
    time.sleep(1)

    # 4. 转出账号选择框
    out_account = self.AutoMainWin.ComboBoxControl(AutomationId='8274')
    if not out_account.Exists(3):
        raise Exception("转出账号选择框 8274 未出现")
    out_account.Click()
    time.sleep(0.5)

    # 5. 按转账方向确定转出/转入账号：主转辅=主→辅，辅转主=辅→主
    main_account = '(主)1653000235浦发存管[人民币]'
    aux_account = '(辅)1653100491建行存管[人民币]'
    if direction == '主转辅':
        out_name, in_name = main_account, aux_account
    elif direction == '辅转主':
        out_name, in_name = aux_account, main_account
    else:
        raise Exception(f"转账方向 {direction} 不支持")

    # 5.1 转出账号
    item = self.AutoMainWin.ListItemControl(Name=out_name)
    item.Click()
    time.sleep(0.5)

    # 6. 转入账号：与转出账号相反
    in_combo = self.AutoMainWin.ComboBoxControl(AutomationId='8275')
    in_combo.Click()
    time.sleep(0.5)
    item = self.AutoMainWin.ListItemControl(Name=in_name)
    item.Click()
    time.sleep(0.5)

    # 7. 转入金额：输入 price
    if str(price).strip() == '':
        raise Exception("转账金额为空")
    amount_input = self.AutoMainWin.EditControl(AutomationId='8276')
    amount_input.Click()
    time.sleep(0.2)
    amount_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(price), charMode=False)
    time.sleep(0.5)

    # 8. 点击转账按钮
    submit = self.AutoMainWin.ButtonControl(AutomationId='8278')
    submit.Click()
    time.sleep(1)

    # 9. 二次确认弹框：点击确认
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("二次确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 10. 读取结果提示框内容，解析金额与转出流水号，并关闭提示框
    autoit.auto_it_set_option('WinDetectHiddenText', 1)
    if not autoit.win_exists('提示'):
        raise Exception("多银行转账结果提示框未出现")
    prompt_text = autoit.win_get_text('提示')
    amount_match = re.search(r'转[帐账]金额\s*[:：]\s*(?:\[[^\]]*\])?\s*([\d.]+)', prompt_text)
    out_sno_match = re.search(r'转出流水号\s*[:：]\s*(\d+)', prompt_text)
    in_sno_match = re.search(r'转入流水号\s*[:：]\s*(\d+)', prompt_text)
    if not out_sno_match:
        raise Exception(f"多银行转账结果未取到转出流水号，提示内容：{prompt_text}")
    out_sno = out_sno_match.group(1)
    in_sno = in_sno_match.group(1) if in_sno_match else ''
    prompt_amount = amount_match.group(1) if amount_match else ''

    confirm = self.AutoMainWin.ButtonControl(Name='确认')
    if not confirm.Exists(3):
        raise Exception("转账结果提示框的确认按钮未出现")
    confirm.Click()
    time.sleep(0.5)
    return {
        'confirm_clicked': True,
        'sno': out_sno,
        'out_sno': out_sno,
        'in_sno': in_sno,
        'amount': prompt_amount,
        'prompt_text': prompt_text,
    }

def tdx_classic_fund_subscribe(self, stkcode, qty, market='1'):
    """
    经典交易-场内基金认购。

    :param stkcode: 基金代码
    :param qty: 认购份额（用例「数量」列；价格字段默认 1，无需填写）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A），决定股东代码选择
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易并最大化
    self.clickbuysell()

    # 2. 左侧菜单：场内开放式基金；子菜单不可见时先展开
    submenu = self.AutoMainWin.TreeItemControl(Name='基金认购')
    if not submenu.Exists(1):
        menu = self.AutoMainWin.TreeItemControl(Name='场内开放式基金')
        if not menu.Exists(3):
            raise Exception("左侧菜单 场内开放式基金 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 子菜单：基金认购
    submenu = self.AutoMainWin.TreeItemControl(Name='基金认购')
    if not submenu.Exists(3):
        raise Exception("左侧子菜单 基金认购 未出现")
    submenu.Click()
    time.sleep(1)

    # 4. 股东代码：按市场选沪A/深A
    market_name = '沪A' if market == '1' else '深A'
    secuid_combo = self.AutoMainWin.ComboBoxControl(AutomationId='1776')
    if not secuid_combo.Exists(3):
        raise Exception("股东代码选择框 1776 未出现")
    secuid_combo.Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
    time.sleep(0.5)

    # 5. 基金代码
    code_input = self.AutoMainWin.EditControl(AutomationId='12005')
    code_input.Click()
    time.sleep(0.2)
    code_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(stkcode), charMode=False)
    time.sleep(0.5)

    # 6. 认购份额（价格字段默认 1，跳过）
    amount_input = self.AutoMainWin.EditControl(AutomationId='12007')
    amount_input.Click()
    time.sleep(0.2)
    amount_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.5)

    # 7. 点击确定
    self.AutoMainWin.ButtonControl(AutomationId='11454').Click()
    time.sleep(1)

    # 8. 基金披露弹框：已阅读
    self.AutoMainWin.CheckBoxControl(AutomationId='9091').Click()
    time.sleep(0.5)

    # 9. 基金披露弹框：确认
    self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
    time.sleep(1)

   # 7. 点击二次确认弹框
    self.AutoMainWin.ButtonControl(AutomationId='7015').Click()
    time.sleep(1)

    # 10. 等待结果提示框出现后取合同号，并关闭提示框
    autoit.auto_it_set_option('WinDetectHiddenText', 1)
    for _ in range(10):
        if autoit.win_exists('提示'):
            break
        time.sleep(0.5)
    sno = self.setPromptSno()
    if not sno:
        raise Exception("基金认购未取到委托编号/合同号")
    # 关闭结果提示框（7015），否则提示框残留会阻塞后续撤单流程
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(3):
        confirm = self.AutoMainWin.ButtonControl(Name='确认')
    if not confirm.Exists(3):
        raise Exception("基金认购结果提示框的确认按钮未出现")
    confirm.Click()
    time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}

def tdx_classic_fund_apply(self, stkcode, qty, market='1'):
    """
    经典交易-场内基金申购。

    :param stkcode: 基金代码
    :param qty: 申购交易单位（用例「数量」列）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A），决定股东代码选择
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易并最大化
    self.clickbuysell()

    # 2. 左侧菜单：场内开放式基金；子菜单不可见时先展开
    submenu = self.AutoMainWin.TreeItemControl(Name='基金申购')
    if not submenu.Exists(1):
        menu = self.AutoMainWin.TreeItemControl(Name='场内开放式基金')
        if not menu.Exists(3):
            raise Exception("左侧菜单 场内开放式基金 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 子菜单：基金申购
    submenu = self.AutoMainWin.TreeItemControl(Name='基金申购')
    if not submenu.Exists(3):
        raise Exception("左侧子菜单 基金申购 未出现")
    submenu.Click()
    time.sleep(1)

    # 4. 股东代码：按市场选沪A/深A（复用认购逻辑）
    market_name = '沪A' if market == '1' else '深A'
    secuid_combo = self.AutoMainWin.ComboBoxControl(AutomationId='1776')
    if not secuid_combo.Exists(3):
        raise Exception("股东代码选择框 1776 未出现")
    secuid_combo.Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
    time.sleep(0.5)

    # 5. 基金代码
    code_input = self.AutoMainWin.EditControl(AutomationId='12005')
    code_input.Click()
    time.sleep(0.2)
    code_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(stkcode), charMode=False)
    time.sleep(0.5)

    # 6. 交易单位
    amount_input = self.AutoMainWin.EditControl(AutomationId='12007')
    amount_input.Click()
    time.sleep(0.2)
    amount_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.5)

    # 7. 点击确定
    self.AutoMainWin.ButtonControl(AutomationId='11454').Click()
    time.sleep(1)

    # 8. 基金披露弹框：已阅读（复用）
    self.AutoMainWin.CheckBoxControl(AutomationId='9091').Click()
    time.sleep(0.5)

    # 9. 基金披露弹框：确认（复用）
    self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
    time.sleep(1)

    # 10. 适当性不匹配警告函：存在确认按钮(9032)则点击，不存在跳过
    if self.AutoMainWin.ButtonControl(AutomationId='9032').Exists(3):
        self.AutoMainWin.ButtonControl(AutomationId='9032').Click()
        time.sleep(1)

    # 11. 点击二次确认弹框（7015）
    self.AutoMainWin.ButtonControl(AutomationId='7015').Click()
    time.sleep(1)

    # 12. 等待结果提示框出现后取合同号，并关闭提示框
    autoit.auto_it_set_option('WinDetectHiddenText', 1)
    for _ in range(10):
        if autoit.win_exists('提示'):
            break
        time.sleep(0.5)
    sno = self.setPromptSno()
    if not sno:
        raise Exception("基金申购未取到委托编号/合同号")
    # 关闭结果提示框（7015），否则提示框残留会阻塞后续撤单流程
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(3):
        confirm = self.AutoMainWin.ButtonControl(Name='确认')
    if not confirm.Exists(3):
        raise Exception("基金申购结果提示框的确认按钮未出现")
    confirm.Click()
    time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}

def tdx_classic_fund_redeem(self, stkcode, qty, market='1'):
    """
    经典交易-场内基金赎回。

    与申购页一致，仅菜单为「基金赎回」，且无基金披露弹框、无适当性不匹配警告函。

    :param stkcode: 基金代码
    :param qty: 赎回份额（用例「数量」列）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A），决定股东代码选择
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易并最大化
    self.clickbuysell()

    # 2. 左侧菜单：场内开放式基金；子菜单不可见时先展开
    submenu = self.AutoMainWin.TreeItemControl(Name='基金赎回')
    if not submenu.Exists(1):
        menu = self.AutoMainWin.TreeItemControl(Name='场内开放式基金')
        if not menu.Exists(3):
            raise Exception("左侧菜单 场内开放式基金 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 子菜单：基金赎回
    submenu = self.AutoMainWin.TreeItemControl(Name='基金赎回')
    if not submenu.Exists(3):
        raise Exception("左侧子菜单 基金赎回 未出现")
    submenu.Click()
    time.sleep(1)

    # 4. 股东代码：按市场选沪A/深A（复用申购逻辑）
    market_name = '沪A' if market == '1' else '深A'
    secuid_combo = self.AutoMainWin.ComboBoxControl(AutomationId='1776')
    if not secuid_combo.Exists(3):
        raise Exception("股东代码选择框 1776 未出现")
    secuid_combo.Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
    time.sleep(0.5)

    # 5. 基金代码
    code_input = self.AutoMainWin.EditControl(AutomationId='12005')
    code_input.Click()
    time.sleep(0.2)
    code_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(stkcode), charMode=False)
    time.sleep(0.5)

    # 6. 赎回份额
    amount_input = self.AutoMainWin.EditControl(AutomationId='12007')
    amount_input.Click()
    time.sleep(0.2)
    amount_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.5)

    # 7. 点击确定（提交按钮，与申购一致）
    self.AutoMainWin.ButtonControl(AutomationId='11454').Click()
    time.sleep(1)

    # 注：赎回无基金披露弹框、无适当性不匹配警告函

    # 8. 点击二次确认弹框（7015）
    self.AutoMainWin.ButtonControl(AutomationId='7015').Click()
    time.sleep(1)

    # 9. 等待结果提示框出现后取合同号，并关闭提示框
    autoit.auto_it_set_option('WinDetectHiddenText', 1)
    for _ in range(10):
        if autoit.win_exists('提示'):
            break
        time.sleep(0.5)
    sno = self.setPromptSno()
    if not sno:
        raise Exception("基金赎回未取到委托编号/合同号")
    # 关闭结果提示框（7015），否则提示框残留会阻塞后续撤单流程
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(3):
        confirm = self.AutoMainWin.ButtonControl(Name='确认')
    if not confirm.Exists(3):
        raise Exception("基金赎回结果提示框的确认按钮未出现")
    confirm.Click()
    time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}

def click_classic_sr_repay(self, stkcode, ordertype, market, price, qty, bstype, securitytype, busniesstype):
    """
    经典交易页面-双融直接还款/直接还券下单
    覆盖业务: 直接还款(现金还款)、直接还券(现券还券)
    :param stkcode: 证券代码（现金还款可为空）
    :param ordertype: 委托方式
    :param market: 市场
    :param price: 委托价格
    :param qty: 委托数量
    :param bstype: 交易类型（直接还款/直接还券）
    :param securitytype: 证券类型
    :param busniesstype: 业务类型（融资/融券）
    :return: dict {'sno': 委托编号, 'confirm_info': 交易确认弹框内容dict或None}
    """
    # 1. 点击经典交易 + 全屏
    self.clickbuysell()
    # 2. 点击左侧菜单
    self._open_sr_menu(busniesstype, bstype, timeout=2)
    # 3. 判断有没有证券代码输入框，有就点击输入
    code_ctrl = self.AutoMainWin.EditControl(AutomationId='313')
    if code_ctrl.Exists(0.3) and stkcode:
        code_ctrl.Click()
        uiauto.SendKeys(stkcode, charMode=False)
        self.handle_dialog(market=market)
    # 4. 输入数量
    self.AutoMainWin.EditControl(AutomationId='315').Click()
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)
    # 5. 点击下单按钮
    self.trade_confirm_info = None
    self.AutoMainWin.ButtonControl(AutomationId='196').Click()
    time.sleep(0.3)
    # 6. 弹框判断并点击确认，遇到委托编号结果框则停止
    self.handle_dialog()
    # 7. 获取委托编号
    time.sleep(0.3)
    sno = self._get_sno_or_raise()
    # 8. 点击sno弹框确认
    self.click_if_exists(automation_id='7015', required=False)
    return {'sno': sno, 'confirm_info': self.trade_confirm_info}


def _get_contract_sno(self, timeout=10):
    """信用组合/双向自由委托 结果提示框取号。

    2026-11-10 双向自由委托页实测文案："卖出委托成功，委托编号为：459"
    （带"为"字——旧正则 委托编号[:：] 不匹配导致 14 条首验全超时）；
    旧信用组合页文案为"合同编号475"，保留该分支兼容旧页面。
    一个结果框含多个编号时 findall 全取后逗号合并（如 '459,460'）。
    超时错误带出提示窗末次原文，便于定位文案变化。
    """
    deadline = time.time() + timeout
    seen = False
    last_raw = ''
    while time.time() < deadline:
        autoit.auto_it_set_option('WinDetectHiddenText', 1)
        if autoit.win_exists('提示'):
            seen = True
            prompt = autoit.win_get_text('提示')
            last_raw = prompt
            nums = re.findall(r'委托编号为?[:：]?\s*(\d+)', prompt)
            if not nums:
                nums = re.findall(r'合同编号[:：]?\s*(\d+)', prompt)
            if nums:
                return ','.join(nums)
        # 提交后可能弹二次确认（"申报价格已达到或超过该债券估值2.00%"，确认/取消 按钮对）
        # 2026-11-17 用户授权写入：判据=确认+取消成对出现（结果框只有单按钮，不可能被误关；
        # 读编号优先于点按钮——编号一出现即 return，轮不到点按钮那步）→ 点掉后继续取号
        ok_btn = self.AutoMainWin.ButtonControl(Name='确认')
        cancel_btn = self.AutoMainWin.ButtonControl(Name='取消')
        if ok_btn.Exists(0.2) and cancel_btn.Exists(0.2):
            ok_btn.Click()
            time.sleep(0.3)
            continue
        time.sleep(0.5)
    raise Exception(f'{timeout}s 内未从提示框提取到委托编号'
                    f'（提示窗出现过={seen}，末次原文={last_raw!r}）')


def tdx_credit_sell_collateral_sell(self, stkcode, ordertype, market, price, qty, busniesstype=''):
    '''
    经典交易-信用组合卖出-担保品卖出（左腿）
    :param stkcode: 证券代码（初始化取数）
    :param ordertype: 委托方式（用例「委托方式」列，经 SR_ORDERTYPE_MAP 映射下拉选项）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A），决定股东代码下拉选项
    :param price: 委托价格（初始化取数）
    :param qty: 委托数量（初始化取数）
    :param busniesstype: 业务类型；'信用组合'时只填左腿不点按钮（先左后右，
                         由右腿方法统一点一键组合下单1366），返回 ''
    '''
    # 1. 点击经典交易，方法内会执行最大化（含登录失败重试）
    self.clickbuysell()
    # 2. 左侧菜单：信用组合卖出（树根级节点，与担保品/融资/融券平级，无需展开父菜单）
    menu = self.AutoMainWin.TreeItemControl(Name='信用组合卖出')
    if not menu.Exists(3):
        raise Exception("左侧菜单 信用组合卖出 未出现，请检查经典交易页面是否加载成功")
    menu.Click()
    time.sleep(0.5)

    # 3. 左腿股东代码：按市场选 沪A/深A/京A（该下拉框 UIA name 不可靠，用 autoId 1112 定位；
    #    同页面元素随页面一起出现，不做逐个 Exists 判断）
    market_name = {'1': '沪A', '0': '深A', 'B': '京A'}.get(market)
    if not market_name:
        raise Exception(f'不支持的市场码: {market}')
    self.AutoMainWin.ComboBoxControl(AutomationId='1112').Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
    time.sleep(0.5)

    # 4. 证券代码输入框（双击选中原值→删除→再输入，避免残留值拼接）
    code_input = self.AutoMainWin.EditControl(AutomationId='12023')
    code_input.Click()
    time.sleep(0.2)
    code_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(stkcode), charMode=False)
    time.sleep(0.3)
    # 输代码后可能弹"请选择"市场框（客户端无法判断该股票的市场类型）→ 复用 handle_dialog 现成分支（上海股票/深圳股票）
    self.handle_dialog(market=market)

    # 5. 报价方式下拉框：按用例「委托方式」经 SR_ORDERTYPE_MAP 选择（左腿 autoId=995）
    #    前提=可点击才执行选择，不可点跳过（同经典 click_classic_sr_buysell 口径，2026-11-12）
    ordertype_combo = self.AutoMainWin.ComboBoxControl(AutomationId='995')
    ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
    if not ui_names:
        raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
    combo_clickable = False
    try:
        if self.safe_exists(ordertype_combo):
            combo_clickable = ordertype_combo.IsEnabled
    except Exception:
        pass
    if combo_clickable:
        self.select_ordertype_from_combo(ordertype_combo, ui_names, click_sleep=0.3)
        time.sleep(0.3)
    else:
        print(f"[信用组合] 报价方式下拉不可点，跳过 ordertype={ordertype}（左腿 autoId=995）")

    # 6. 委托价格输入框（双击选中原值后覆盖输入；框不存在则跳过——市价类无价格框，
    #    2026-11-13 补双向 step2.5 同款守卫：Find Control Timeout(10s) {314} 根因）
    price_input = self.AutoMainWin.EditControl(AutomationId='314')
    if price_input.Exists(3):
        try:
            price_input.Click()
            time.sleep(0.2)
            price_input.DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)
        except Exception:
            pass
        time.sleep(0.3)
    else:
        print(f"[信用组合] 价格框不存在，跳过输价 | ordertype={ordertype}（左腿314）")

    # 7. 委托数量输入框
    qty_input = self.AutoMainWin.EditControl(AutomationId='12025')
    qty_input.Click()
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 8. 提交：信用组合时左腿只填不点按钮（先左后右，右腿方法统一点1366）
    if busniesstype == '信用组合':
        return ''
    self.trade_confirm_info = None
    self.AutoMainWin.ButtonControl(AutomationId='1365').Click()
    time.sleep(0.3)
    # 9. 交易确认弹框：提取内容并点击确认按钮
    self.handle_dialog()
    # 10. 提示弹框提取合同编号（该页文案为"合同编号"，共用 setPromptSno 不匹配，本地提取）
    time.sleep(0.3)
    sno = self._get_contract_sno()
    # 11. 关闭结果框，避免残留挡住后续流程（右腿/下一用例）
    self.click_if_exists(automation_id='7015', required=False)
    return sno
    




def tdx_credit_sell_collateral_sell_repay(self, stkcode, ordertype, market, price, qty, securitytype, busniesstype=''):
    '''
    经典交易-信用组合卖出-卖券还款（右腿）
    :param stkcode: 证券代码（初始化取数）
    :param ordertype: 委托方式（用例「委托方式」列，经 SR_ORDERTYPE_MAP 映射下拉选项）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A），决定股东代码下拉选项
    :param price: 委托价格（初始化取数）
    :param qty: 委托数量（初始化取数）
    :param securitytype: 证券类型（用例「证券类型」列，前置负债单用）
    :param busniesstype: 业务类型；'信用组合'时——①跳过步骤0负债单
                         （用例层已显式前置编排，避免导航冲掉左腿已填值）
                         ②跳过重开菜单（组合页已由左腿方法打开）
                         ③跳过右腿股东代码/证券代码（左腿输入后自动带入）
                         ④按钮改点一键组合下单1366，取双合同编号
    '''
    # 0. 前置负债单：融资买入创建负债（复用经典双融买卖卖券还款分支：
    #    debt_bstype=买入（融资经买入建负债）、限价委托、同代码同价同量；
    #    融资无需 init_repaysellbond——负债由该买单成交产生）
    #    信用组合时跳过：用例层已先于开组合页调用，此处再跑会二次下单+导航
    if busniesstype != '信用组合':
        debt_order = self.click_classic_sr_buysell(
            stkcode, '限价委托', market, price, qty, '买入', securitytype, '融资')
        debt_sno = debt_order['sno']
        print(f"[信用组合卖出] 前置负债单下单完成 | 前置单sno={debt_sno}")

    # 1. 点击经典交易，方法内会执行最大化（含登录失败重试）
    self.clickbuysell()
    # 2. 左侧菜单：信用组合卖出（树根级节点，无需展开父菜单）
    #    信用组合时跳过重点菜单——页面已由左腿方法打开，重开可能重置表单冲掉左腿值
    if busniesstype != '信用组合':
        menu = self.AutoMainWin.TreeItemControl(Name='信用组合卖出')
        if not menu.Exists(3):
            raise Exception("左侧菜单 信用组合卖出 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 右腿股东代码：按市场选 沪A/深A/京A（右腿 autoId=1113，UIA name 不可靠）
    #    信用组合时跳过——左腿输入后该字段自动带入
    if busniesstype != '信用组合':
        market_name = {'1': '沪A', '0': '深A', 'B': '京A'}.get(market)
        if not market_name:
            raise Exception(f'不支持的市场码: {market}')
        self.AutoMainWin.ComboBoxControl(AutomationId='1113').Click()
        time.sleep(0.5)
        self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
        time.sleep(0.5)

        # 4. 右腿证券代码输入框（autoId=12026，双击选中原值→删除→再输入，避免残留值拼接）
        code_input = self.AutoMainWin.EditControl(AutomationId='12026')
        code_input.Click()
        time.sleep(0.2)
        code_input.DoubleClick()
        keyboard.send_keys('{DEL}')
        time.sleep(0.2)
        uiauto.SendKeys(str(stkcode), charMode=False)
        time.sleep(0.3)
        # 输代码后可能弹"请选择"市场框（客户端无法判断该股票的市场类型）→ 复用 handle_dialog 现成分支（上海股票/深圳股票）
        self.handle_dialog(market=market)

    # 5. 右腿报价方式下拉框（autoId=997）：按用例「委托方式」经 SR_ORDERTYPE_MAP 选择
    #    前提=可点击才执行选择，不可点跳过（同经典 click_classic_sr_buysell 口径，2026-11-12）
    ordertype_combo = self.AutoMainWin.ComboBoxControl(AutomationId='997')
    ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
    if not ui_names:
        raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
    combo_clickable = False
    try:
        if self.safe_exists(ordertype_combo):
            combo_clickable = ordertype_combo.IsEnabled
    except Exception:
        pass
    if combo_clickable:
        self.select_ordertype_from_combo(ordertype_combo, ui_names, click_sleep=0.3)
        time.sleep(0.3)
    else:
        print(f"[信用组合] 报价方式下拉不可点，跳过 ordertype={ordertype}（右腿 autoId=997）")

    # 6. 右腿委托价格输入框（autoId=12027，双击选中原值后覆盖输入；框不存在则跳过——
    #    市价类无价格框，2026-11-13 补双向 step2.5 同款守卫：Find Control Timeout(10s) {12027} 根因）
    price_input = self.AutoMainWin.EditControl(AutomationId='12027')
    if price_input.Exists(3):
        try:
            price_input.Click()
            time.sleep(0.2)
            price_input.DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)
        except Exception:
            pass
        time.sleep(0.3)
    else:
        print(f"[信用组合] 价格框不存在，跳过输价 | ordertype={ordertype}（右腿12027）")

    # 7. 右腿委托数量输入框（autoId=12028）
    qty_input = self.AutoMainWin.EditControl(AutomationId='12028')
    qty_input.Click()
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 8. 提交按钮：信用组合点中间「一键组合下单」(1366)，否则右腿卖券还款(1383)
    self.trade_confirm_info = None
    submit_id = '1366' if busniesstype == '信用组合' else '1383'
    self.AutoMainWin.ButtonControl(AutomationId=submit_id).Click()
    time.sleep(0.3)
    # 9. 交易确认弹框（二次确认）：提取内容并点击确认按钮（信用组合为一个确认框）
    self.handle_dialog()
    # 10. 提示弹框提取合同编号（信用组合一个结果框双合同编号→'475,476' 合并）
    time.sleep(0.3)
    sno = self._get_contract_sno()
    # 11. 关闭结果框，避免残留挡住后续流程
    self.click_if_exists(automation_id='7015', required=False)
    # 12. return sno
    return sno


def tdx_credit_buy_collateral_buy(self, stkcode, ordertype, market, price, qty, busniesstype=''):
    '''
    经典交易-信用组合买入-担保品买入（左腿）
    :param stkcode: 证券代码（初始化取数）
    :param ordertype: 委托方式（用例「委托方式」列，经 SR_ORDERTYPE_MAP 映射下拉选项）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A / 'B'=京→京A），决定股东代码下拉选项
    :param price: 委托价格（初始化取数）
    :param qty: 委托数量（初始化取数）
    :param busniesstype: 业务类型；信用组合时只填左腿不点按钮（先左后右，
                         由右腿方法统一点一键组合下单1366），返回 ''
    控件来源：2026-11-05 标准探针实测「信用组合买入」页——字段 autoId 与卖出页
              完全一致，仅左腿提交按钮 1365→**1438**（name=担保品买入）。
    '''
    # 1. 点击经典交易，方法内会执行最大化（含登录失败重试）
    self.clickbuysell()
    # 2. 左侧菜单：信用组合买入（树根级节点，与担保品/融资/融券平级，无需展开父菜单）
    menu = self.AutoMainWin.TreeItemControl(Name='信用组合买入')
    if not menu.Exists(3):
        raise Exception("左侧菜单 信用组合买入 未出现，请检查经典交易页面是否加载成功")
    menu.Click()
    time.sleep(0.5)

    # 3. 左腿股东代码：按市场选 沪A/深A/京A（该下拉框 UIA name 不可靠，用 autoId 1112 定位）
    market_name = {'1': '沪A', '0': '深A', 'B': '京A'}.get(market)
    if not market_name:
        raise Exception(f'不支持的市场码: {market}')
    self.AutoMainWin.ComboBoxControl(AutomationId='1112').Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
    time.sleep(0.5)

    # 4. 证券代码输入框（双击选中原值→删除→再输入，避免残留值拼接）
    code_input = self.AutoMainWin.EditControl(AutomationId='12023')
    code_input.Click()
    time.sleep(0.2)
    code_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(stkcode), charMode=False)
    time.sleep(0.3)
    # 输代码后可能弹"请选择"市场框（客户端无法判断该股票的市场类型）→ 复用 handle_dialog 现成分支（上海股票/深圳股票）
    self.handle_dialog(market=market)

    # 5. 报价方式下拉框：按用例「委托方式」经 SR_ORDERTYPE_MAP 选择（左腿 autoId=995）
    #    前提=可点击才执行选择，不可点跳过（同经典 click_classic_sr_buysell 口径，2026-11-12）
    ordertype_combo = self.AutoMainWin.ComboBoxControl(AutomationId='995')
    ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
    if not ui_names:
        raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
    combo_clickable = False
    try:
        if self.safe_exists(ordertype_combo):
            combo_clickable = ordertype_combo.IsEnabled
    except Exception:
        pass
    if combo_clickable:
        self.select_ordertype_from_combo(ordertype_combo, ui_names, click_sleep=0.3)
        time.sleep(0.3)
    else:
        print(f"[信用组合] 报价方式下拉不可点，跳过 ordertype={ordertype}（左腿 autoId=995）")

    # 6. 委托价格输入框（双击选中原值后覆盖输入；框不存在则跳过——市价类无价格框，
    #    2026-11-13 补双向 step2.5 同款守卫：Find Control Timeout(10s) {314} 根因）
    price_input = self.AutoMainWin.EditControl(AutomationId='314')
    if price_input.Exists(3):
        try:
            price_input.Click()
            time.sleep(0.2)
            price_input.DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)
        except Exception:
            pass
        time.sleep(0.3)
    else:
        print(f"[信用组合] 价格框不存在，跳过输价 | ordertype={ordertype}（左腿314）")

    # 7. 委托数量输入框（autoId=12025）
    qty_input = self.AutoMainWin.EditControl(AutomationId='12025')
    qty_input.Click()
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 8. 提交：信用组合时左腿只填不点按钮（先左后右，右腿方法统一点1366）
    if busniesstype == '信用组合':
        return ''
    self.trade_confirm_info = None
    # 左腿担保品买入按钮（探针实测 autoId=1438；卖出页同位为 1365）
    self.AutoMainWin.ButtonControl(AutomationId='1438').Click()
    time.sleep(0.3)
    # 9. 交易确认弹框：提取内容并点击确认按钮
    self.handle_dialog()
    # 10. 提示弹框提取合同编号（该页文案为"合同编号"，共用 setPromptSno 不匹配，本地提取）
    time.sleep(0.3)
    sno = self._get_contract_sno()
    # 11. 关闭结果框，避免残留挡住后续流程（右腿/下一用例）
    self.click_if_exists(automation_id='7015', required=False)
    return sno


def tdx_credit_buy_finance_buy(self, stkcode, ordertype, market, price, qty, busniesstype=''):
    '''
    经典交易-信用组合买入-融资买入（右腿）
    :param stkcode: 证券代码（初始化取数）
    :param ordertype: 委托方式（用例「委托方式」列，经 SR_ORDERTYPE_MAP 映射下拉选项）
    :param market: 市场（'1'=上海→沪A / '0'=深圳→深A / 'B'=京→京A），决定股东代码下拉选项
    :param price: 委托价格（初始化取数）
    :param qty: 委托数量（初始化取数）
    :param busniesstype: 业务类型；信用组合时——①跳过重开菜单（组合页已由左腿方法打开）
                         ②跳过右腿股东代码/证券代码（左腿输入后自动带入）
                         ③按钮改点一键组合下单1366，取双合同编号
    与卖出右腿（tdx_credit_sell_collateral_sell_repay）的差异：
        **无前置负债单**——卖出的前置"融资买入"是给卖券还款造负债；
        买入两腿都朝买入方向、买入本身产生负债，不还债故无需前置（2026-11-05 拍板）。
    控件来源：2026-11-05 标准探针实测——字段 autoId 与卖出页完全一致，
              仅右腿提交按钮 1383→**1439**（name=融资买入），中间 1366 不变。
    '''
    # 1. 点击经典交易，方法内会执行最大化（含登录失败重试）
    self.clickbuysell()
    # 2. 左侧菜单：信用组合买入（树根级节点，无需展开父菜单）
    #    信用组合时跳过重点菜单——页面已由左腿方法打开，重开可能重置表单冲掉左腿值
    if busniesstype != '信用组合':
        menu = self.AutoMainWin.TreeItemControl(Name='信用组合买入')
        if not menu.Exists(3):
            raise Exception("左侧菜单 信用组合买入 未出现，请检查经典交易页面是否加载成功")
        menu.Click()
        time.sleep(0.5)

    # 3. 右腿股东代码：按市场选 沪A/深A/京A（右腿 autoId=1113，UIA name 不可靠）
    #    信用组合时跳过——左腿输入后该字段自动带入
    if busniesstype != '信用组合':
        market_name = {'1': '沪A', '0': '深A', 'B': '京A'}.get(market)
        if not market_name:
            raise Exception(f'不支持的市场码: {market}')
        self.AutoMainWin.ComboBoxControl(AutomationId='1113').Click()
        time.sleep(0.5)
        self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
        time.sleep(0.5)

        # 4. 右腿证券代码输入框（autoId=12026，双击选中原值→删除→再输入，避免残留值拼接）
        code_input = self.AutoMainWin.EditControl(AutomationId='12026')
        code_input.Click()
        time.sleep(0.2)
        code_input.DoubleClick()
        keyboard.send_keys('{DEL}')
        time.sleep(0.2)
        uiauto.SendKeys(str(stkcode), charMode=False)
        time.sleep(0.3)
        # 输代码后可能弹"请选择"市场框（客户端无法判断该股票的市场类型）→ 复用 handle_dialog 现成分支（上海股票/深圳股票）
        self.handle_dialog(market=market)

    # 5. 右腿报价方式下拉框（autoId=997）：按用例「委托方式」经 SR_ORDERTYPE_MAP 选择
    #    前提=可点击才执行选择，不可点跳过（同经典 click_classic_sr_buysell 口径，2026-11-12）
    ordertype_combo = self.AutoMainWin.ComboBoxControl(AutomationId='997')
    ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
    if not ui_names:
        raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
    combo_clickable = False
    try:
        if self.safe_exists(ordertype_combo):
            combo_clickable = ordertype_combo.IsEnabled
    except Exception:
        pass
    if combo_clickable:
        self.select_ordertype_from_combo(ordertype_combo, ui_names, click_sleep=0.3)
        time.sleep(0.3)
    else:
        print(f"[信用组合] 报价方式下拉不可点，跳过 ordertype={ordertype}（右腿 autoId=997）")

    # 6. 右腿委托价格输入框（autoId=12027，双击选中原值后覆盖输入；框不存在则跳过——
    #    市价类无价格框，2026-11-13 补双向 step2.5 同款守卫：Find Control Timeout(10s) {12027} 根因）
    price_input = self.AutoMainWin.EditControl(AutomationId='12027')
    if price_input.Exists(3):
        try:
            price_input.Click()
            time.sleep(0.2)
            price_input.DoubleClick()
            uiauto.SendKeys(str(price), charMode=False)
        except Exception:
            pass
        time.sleep(0.3)
    else:
        print(f"[信用组合] 价格框不存在，跳过输价 | ordertype={ordertype}（右腿12027）")

    # 7. 右腿委托数量输入框（autoId=12028）
    qty_input = self.AutoMainWin.EditControl(AutomationId='12028')
    qty_input.Click()
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 8. 提交按钮：信用组合点中间「一键组合下单」(1366)，否则右腿融资买入(1439)
    self.trade_confirm_info = None
    submit_id = '1366' if busniesstype == '信用组合' else '1439'
    self.AutoMainWin.ButtonControl(AutomationId=submit_id).Click()
    time.sleep(0.3)
    # 9. 交易确认弹框（二次确认）：提取内容并点击确认按钮（信用组合为一个确认框）
    self.handle_dialog()
    # 10. 提示弹框提取合同编号（信用组合一个结果框双合同编号→'475,476' 合并）
    time.sleep(0.3)
    sno = self._get_contract_sno()
    # 11. 关闭结果框，避免残留挡住后续流程
    self.click_if_exists(automation_id='7015', required=False)
    return sno


# ---- 信用双向自由委托页（2026-11-10 标准探针实测 probe_tdx_20261110_*）----
# 菜单=经典交易左侧树根级「信用双向自由委托」；单腿/组合是同一页面，
# 类型由左右腿「委托模式」下拉切换：左腿(信用买入)3选项 担保品买入/融资买入/买券还券，
# 右腿(信用卖出)3选项 担保品卖出/融券卖出/卖券还款；组合=两腿各选模式后点「同时买卖」。
# (业务类型, 交易类型) → 填单腿序 [(腿, 委托模式选项)]；长度2=组合（点同时买卖）
DUAL_ORDER_MAP = {
    ('担保品', '买入'): [('L', '担保品买入')],
    ('融资', '买入'): [('L', '融资买入')],
    ('融券', '买券还券'): [('L', '买券还券')],
    ('担保品', '卖出'): [('R', '担保品卖出')],
    ('融券', '卖出'): [('R', '融券卖出')],
    ('融资', '卖券还款'): [('R', '卖券还款')],
    ('信用组合担保品', '买卖'): [('L', '担保品买入'), ('R', '担保品卖出')],
    ('信用组合融资融券', '买卖'): [('L', '融资买入'), ('R', '融券卖出')],
    ('信用组合买券卖券', '买卖'): [('L', '买券还券'), ('R', '卖券还款')],
}
# 腿字段控件 autoId（探针实测）：模式/股东/代码/报价/价格/数量/该腿下单按钮
DUAL_LEG_CTRL = {
    'L': {'mode': '1242', 'secuid': '1130', 'code': '1132', 'ordertype': '1131',
          'price': '1051', 'qty': '1053', 'submit': '1144'},
    'R': {'mode': '1244', 'secuid': '1145', 'code': '1147', 'ordertype': '1175',
          'price': '1050', 'qty': '1052', 'submit': '1159'},
}
DUAL_COMBO_SUBMIT = '1149'   # 中间「同时买卖」（组合一次点击产生两个合同）
# 同页撤单按钮行：all/buy/sell=常规撤单；last/same=撤销变体（独立入口互不影响）
DUAL_CANCEL_BTN = {'all': '1105', 'buy': '1106', 'sell': '1107',
                   'last': '1108', 'same': '1109'}
# 撤单结果提示文案白名单（2026-11-10 口述"撤单请求也提交"，疑为"撤单请求已提交"；
# 兼容经典撤单的"撤单已提交"——首验以实测文案收口）
DUAL_CANCEL_PROMPT_KEYS = ('撤单请求已提交', '撤单请求也提交', '撤单已提交')


def tdx_credit_dual_order(self, stkcode, ordertype, market, price, qty, busniesstype, bstype):
    '''
    经典交易-信用双向自由委托-下单（单腿/组合统一入口，2026-11-10 标准探针实测）
    :param stkcode: 证券代码（初始化取数；组合两腿同代码同价同量）
    :param ordertype: 委托方式（用例「委托方式」列，经 SR_ORDERTYPE_MAP 映射报价方式下拉）
    :param market: '1'=上海→沪A / '0'=深圳→深A / 'B'=京→京A，决定股东代码下拉选项
    :param price: 委托价格（初始化取数）
    :param qty: 委托数量（初始化取数）
    :param busniesstype: 担保品/融资/融券（单腿）；信用组合担保品/信用组合融资融券/
                         信用组合买券卖券（组合）
    :param bstype: 买入/卖出/卖券还款/买券还券（单腿）；买卖（组合）
    :return: 单合同编号（单腿）；双合同编号合并 '475,476'（组合）
    分发：DUAL_ORDER_MAP[(业务, 交易)] 决定填哪条腿——单腿只填一条并点该腿下单按钮
          （左1144/右1159），组合两腿都填并点「同时买卖」1149。
    风险口径（同经典 click_classic_sr_buysell）：报价方式下拉不可点→跳过；
          价格框不存在/禁用→跳过（市价类），其余字段必填。
    '''
    legs = DUAL_ORDER_MAP.get((busniesstype, bstype))
    if not legs:
        raise Exception(f'双向自由委托不支持的类型：业务={busniesstype}, 交易={bstype}')
    # 组合（同时买卖）右腿：证券代码/股东代码由「买卖代码联动」从左腿带出——按页面设计跳过不填
    # （2026-11-11 用户口径；单腿右腿无联动必须照填。附带消除右腿录码二次触发行情回填的竞态面）
    is_combo = len(legs) > 1
    market_name = {'1': '沪A', '0': '深A', 'B': '京A'}.get(market)
    if not market_name:
        raise Exception(f'不支持的市场码: {market}')
    ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
    if not ui_names:
        raise Exception(f"未找到报价方式映射：委托方式={ordertype}")

    # 1. 点击经典交易 + 打开 信用双向自由委托 菜单（树根级，与信用组合买入/卖出平级）
    self.clickbuysell()
    menu = self.AutoMainWin.TreeItemControl(Name='信用双向自由委托')
    if not menu.Exists(3):
        raise Exception("左侧菜单 信用双向自由委托 未出现，请检查经典交易页面是否加载成功")
    # 2026-11-11：Exists 过≠已布局——盘中冷渲染节点可能 rect=(0,0,0,0)（隐藏/未渲染），
    # 直接点会报"Can not move cursor"；等矩形非0再点（最多5秒，超时报错带 rect）
    menu_rect_deadline = time.time() + 5
    while True:
        r = menu.BoundingRectangle
        if r.right > r.left and r.bottom > r.top:
            break
        if time.time() > menu_rect_deadline:
            raise Exception(f"左侧菜单 信用双向自由委托 5秒内未渲染出矩形（rect={r}），经典页可能未打开成功")
        time.sleep(0.3)
    menu.Click()
    time.sleep(0.5)

    # 2. 逐腿填单（单腿只填一条；组合先左后右；价格/数量随填——2026-11-11 按执行逻辑回退
    # 为原时序，行情回填竞态的轮询等待已移除（本机回填慢导致价格输入延迟，服务器回填快无此问题））
    for leg, mode_name in legs:
        c = DUAL_LEG_CTRL[leg]

        # 2.2 股东代码：按市场选 沪A/深A/京A（该下拉 UIA name 不可靠，用 autoId 定位）
        # 组合右腿跳过：联动带出（见 is_combo 注释）
        if not (is_combo and leg == 'R'):
            self.AutoMainWin.ComboBoxControl(AutomationId=c['secuid']).Click()
            time.sleep(0.5)
            self.AutoMainWin.ListItemControl(RegexName=f'^{market_name}').Click()
            time.sleep(0.5)

        # 2.3 证券代码（双击选中原值→删除→再输入，避免残留值拼接）
        # 组合右腿跳过：联动带出（见 is_combo 注释）
        if not (is_combo and leg == 'R'):
            code_input = self.AutoMainWin.EditControl(AutomationId=c['code'])
            code_input.Click()
            time.sleep(0.2)
            code_input.DoubleClick()
            keyboard.send_keys('{DEL}')
            time.sleep(0.2)
            uiauto.SendKeys(str(stkcode), charMode=False)
            time.sleep(0.3)
            # 输代码后可能弹"请选择"市场框（客户端无法判断该股票的市场类型）
            # 保护性判断（2026-11-13 用户口径）：下一步 mode_combo 能点开=没有弹框 → 不调
            # handle_dialog 直接往下执行；点不开（有弹框遮罩）→ 才调 handle_dialog 处理
            try:
                probe_combo = self.AutoMainWin.ComboBoxControl(AutomationId=c['mode'])
                probe_combo.Click()
                time.sleep(0.3)
                if self.safe_exists(self.AutoMainWin.ListItemControl(Name=mode_name), timeout=1):
                    keyboard.send_keys('{ESC}')  # 探针开的下拉收起，恢复原态交给 2.1 步
                else:
                    self.handle_dialog(market=market)
            except Exception:
                self.handle_dialog(market=market)

        # 2.1   
        mode_combo = self.AutoMainWin.ComboBoxControl(AutomationId=c['mode'])
        mode_combo.Click()
        time.sleep(0.3)
        mode_item = self.AutoMainWin.ListItemControl(Name=mode_name)
        if not self.safe_exists(mode_item):
            raise Exception(f"委托模式下拉未找到选项：{mode_name}（腿={leg}）")
        mode_item.Click()
        time.sleep(0.3)

        # 5. 报价方式下拉框：前提=可点击才执行选择，不可点跳过（docstring 风险口径落地，
        #    同经典 click_classic_sr_buysell，2026-11-12）
        ordertype_combo = self.AutoMainWin.ComboBoxControl(AutomationId=c['ordertype'])
        ui_names = self.SR_ORDERTYPE_MAP.get(ordertype)
        if not ui_names:
            raise Exception(f"未找到报价方式映射：委托方式={ordertype}")
        ot_clickable = False
        try:
            if self.safe_exists(ordertype_combo):
                ot_clickable = ordertype_combo.IsEnabled
        except Exception:
            pass
        if ot_clickable:
            self.select_ordertype_from_combo(ordertype_combo, ui_names, click_sleep=0.3)
            time.sleep(0.3)
        else:
            print(f"[双向自由委托] 报价方式下拉不可点，跳过 ordertype={ordertype}（腿={leg}）")


        # 2.5 委托价格（双击选中后覆盖输入；控件不存在/禁用则跳过——市价类无价格框）
        price_input = self.AutoMainWin.EditControl(AutomationId=c['price'])
        if price_input.Exists(1):
            try:
                price_input.Click()
                time.sleep(0.2)
                price_input.DoubleClick()
                uiauto.SendKeys(str(price), charMode=False)
            except Exception:
                pass
            time.sleep(0.3)

        # 2.6 委托数量（双击选中后覆盖输入，防「委托后不清空」残留值拼接）
        qty_input = self.AutoMainWin.EditControl(AutomationId=c['qty'])
        qty_input.Click()
        time.sleep(0.2)
        qty_input.DoubleClick()
        uiauto.SendKeys(str(qty), charMode=False)
        time.sleep(0.3)
    # 3. 提交：单腿=该腿下单按钮；组合=中间「同时买卖」（一次点击出两个合同）
    submit_id = DUAL_COMBO_SUBMIT if len(legs) > 1 else DUAL_LEG_CTRL[legs[0][0]]['submit']
    self.trade_confirm_info = None
    self.AutoMainWin.ButtonControl(AutomationId=submit_id).Click()
    time.sleep(0.3)
    # 4. 交易确认弹框 → 结果框取合同编号（组合双合同→'475,476' 合并）→ 关结果框防残留
    self.handle_dialog()
    time.sleep(0.3)
    sno = self._get_contract_sno()
    self.click_if_exists(automation_id='7015', required=False)
    return sno


def _dual_cancel_confirm(self, timeout=10):
    '''
    撤单类公共收尾（2026-11-10 口述定稿 + 2026-11-10 晚真机取证修订）：
    两条路径（均为 #32770 弹框，取证实测）：
    ① 撤买/撤卖/全撤：撤按钮 → 主窗 UIA 子树内「撤单」列表窗 → 有行点「确 定」(autoId=1)
       即提交（无需选行，首行默认生效）；空列表只有取消/刷新（空态行「无可撤XX委托!」）→ 报错。
       实测该窗【无 7015】——旧实现直接找 7015 必然超时（tdx75/107/400 根因）。
    ② 撤最后一笔/撤相同代码：撤按钮 → 二级确认弹框（标题"提示"，正文含"操作类别: 撤单…合同编号"，
       确认=7015）→ 点确认后才出结果提示。
    收尾统一：轮询顶层「提示」窗 → 【先读正文再点确认(7015)】——实测教训：先点7015 会把唯一
    弹框关掉、读到空文案（tdx561/564 根因）。正文命中白名单→点确认关闭；含"操作类别"→点确认
    推进；其它（如无可撤）→ 关掉留文案给断言。
    文案白名单 DUAL_CANCEL_PROMPT_KEYS（口述"撤单请求也提交"，实测"撤单请求已提交！"，经典"撤单已提交"）。
    :return: True；未命中文案则断言失败并带出实际弹框文本（供校准）
    '''
    # 1. 撤买类：撤单列表窗 → 确定(1)；（撤变体无此窗，直接进提示轮询）
    win = self.AutoMainWin.WindowControl(Name='撤单')
    if win.Exists(2):
        ok = win.ButtonControl(AutomationId='1')
        if not ok.Exists(1):
            raise Exception('撤单窗无「确 定」按钮：无可撤委托（列表为空）')
        ok.Click()
        time.sleep(0.3)
    # 2. 轮询「提示」窗（顶层#32770）：先读正文再点确认——
    #    实测教训：先点7015 会把唯一弹框关掉、读到空文案（tdx561/564 首验根因）。
    #    读取统一走 win32：EnumWindows(标题=提示)→子窗口 WM_GETTEXT——
    #    2026-11-10 对二级确认框/结果框/撤单窗三种正文实证全量可读（不依赖 autoit 隐藏文本选项）。
    #    分派：命中白名单→点确认关闭结束；含"操作类别"（撤变体二级确认）→点确认推进；
    #    其它（如无可撤）→关掉留文案给断言。
    import ctypes
    import win32gui

    def _read_prompt():
        u32 = ctypes.windll.user32
        texts = []
        target = []

        def _cbw(h, _):
            try:
                if win32gui.GetClassName(h) == '#32770' and win32gui.GetWindowText(h) == '提示':
                    target.append(h)
            except Exception:
                pass
            return True

        win32gui.EnumWindows(_cbw, None)
        for ph in target:
            def _cbk(h, _):
                buf = ctypes.create_unicode_buffer(512)
                u32.SendMessageTimeoutW(h, 0x000D, 512, buf, 0x0002, 500, ctypes.c_void_p())
                if buf.value:
                    texts.append(buf.value)
                return True

            win32gui.EnumChildWindows(ph, _cbk, None)
        return '\n'.join(texts)

    deadline = time.time() + timeout
    prompt_text = ''
    done = False
    while time.time() < deadline and not done:
        got = _read_prompt()
        if got:
            prompt_text = got  # 只在读到内容时更新：弹框被点掉后的空读不覆盖证据（回归教训）
            if any(k in prompt_text for k in DUAL_CANCEL_PROMPT_KEYS):
                done = True
            else:
                self.click_if_exists(automation_id='7015', required=False)
                time.sleep(0.3)
        else:
            # 提示窗未出：撤变体二级确认若以其它标题出现 → 点7015 推进
            self.click_if_exists(automation_id='7015', timeout=0.5, required=False)
            time.sleep(0.3)
    leftovers = []
    if not done:
        # 失败诊断：列出现存顶层 #32770 窗口，区分"无弹框"与"标题不匹配"
        def _cbt(h, _):
            try:
                if win32gui.GetClassName(h) == '#32770':
                    leftovers.append(win32gui.GetWindowText(h))
            except Exception:
                pass
            return True

        win32gui.EnumWindows(_cbt, None)
    assert done, (f"提示弹框文案未命中撤单提交白名单{DUAL_CANCEL_PROMPT_KEYS}，"
                  f"实际：{prompt_text} | 现存#32770窗：{leftovers}")
    # 3. 关闭结果框（固定 7015），避免残留挡住后续用例
    self.click_if_exists(automation_id='7015', required=False)
    time.sleep(0.3)
    return True


def tdx_credit_dual_withdraw(self, btn='all'):
    '''
    经典交易-信用双向自由委托-撤单按钮（2026-11-10 探针实测：与下单同页的撤单按钮行）
    :param btn: 'all'=全撤1105 / 'buy'=撤买1106 / 'sell'=撤卖1107
    :return: True（点按钮 → 二级弹框确认 → 提示弹框断言 → 关框，收尾见 _dual_cancel_confirm）
    用例层口径：单腿撤单按方向 买入类→buy、卖出类→sell ×1；
              组合撤单→all ×1（全撤一次撤两合同，不连撤两次）。
    '''
    btn_id = DUAL_CANCEL_BTN.get(btn)
    if not btn_id:
        raise Exception(f'未支持的撤单按钮: {btn}（可选 all/buy/sell/last/same）')
    # 1. 点击经典交易 + 打开 信用双向自由委托 菜单（撤单按钮与下单同页）
    self.clickbuysell()
    menu = self.AutoMainWin.TreeItemControl(Name='信用双向自由委托')
    if not menu.Exists(3):
        raise Exception("左侧菜单 信用双向自由委托 未出现，请检查经典交易页面是否加载成功")
    # 2026-11-11：Exists 过≠已布局——盘中冷渲染节点可能 rect=(0,0,0,0)（隐藏/未渲染），
    # 直接点会报"Can not move cursor"；等矩形非0再点（最多5秒，超时报错带 rect）
    menu_rect_deadline = time.time() + 5
    while True:
        r = menu.BoundingRectangle
        if r.right > r.left and r.bottom > r.top:
            break
        if time.time() > menu_rect_deadline:
            raise Exception(f"左侧菜单 信用双向自由委托 5秒内未渲染出矩形（rect={r}），经典页可能未打开成功")
        time.sleep(0.3)
    menu.Click()
    time.sleep(0.5)
    # 2. 点击撤单按钮（全撤/撤买/撤卖）
    self.AutoMainWin.ButtonControl(AutomationId=btn_id).Click()
    time.sleep(0.3)
    # 3. 二级弹框确认 → 提示弹框断言"撤单请求*提交" → 关框（口述流程①）
    return self._dual_cancel_confirm()


def tdx_credit_dual_cancel(self, mode='last'):
    '''
    经典交易-信用双向自由委托-撤销变体按钮（与常规撤单互不影响的独立入口，2026-11-10 探针实测）
    :param mode: 'last'=撤最后一笔1108 / 'same'=撤相同代码1109
    :return: True（二次弹框确认 → 提示弹框断言 → 关框，收尾见 _dual_cancel_confirm）
    用例层编排（前置下单在用例层，同前置负债单模式）：
              撤最后一笔→先 tdx_credit_dual_order 下 1 笔组合单；
              撤相同代码→先循环 tdx_credit_dual_order 下 2 笔同代码组合单
              （2026-11-10 口述：循环两次下单做初始化）。
    '''
    if mode not in ('last', 'same'):
        raise Exception(f'未支持的撤销变体: {mode}（可选 last/same）')
    btn_id = DUAL_CANCEL_BTN[mode]
    # 1. 点击经典交易 + 打开 信用双向自由委托 菜单
    self.clickbuysell()
    menu = self.AutoMainWin.TreeItemControl(Name='信用双向自由委托')
    if not menu.Exists(3):
        raise Exception("左侧菜单 信用双向自由委托 未出现，请检查经典交易页面是否加载成功")
    # 2026-11-11：Exists 过≠已布局——盘中冷渲染节点可能 rect=(0,0,0,0)（隐藏/未渲染），
    # 直接点会报"Can not move cursor"；等矩形非0再点（最多5秒，超时报错带 rect）
    menu_rect_deadline = time.time() + 5
    while True:
        r = menu.BoundingRectangle
        if r.right > r.left and r.bottom > r.top:
            break
        if time.time() > menu_rect_deadline:
            raise Exception(f"左侧菜单 信用双向自由委托 5秒内未渲染出矩形（rect={r}），经典页可能未打开成功")
        time.sleep(0.3)
    menu.Click()
    time.sleep(0.5)
    # 2. 撤相同代码：点右侧「可撤委托」页签 → 点第一行（口述流程③；其余模式不选行）
    if mode == 'same':
        tab = self.AutoMainWin.TabItemControl(Name='可撤委托')
        if not tab.Exists(3):
            raise Exception("右侧页签 可撤委托 未出现，请检查信用双向自由委托页面是否加载成功")
        tab.Click()
        time.sleep(0.5)
        # 列表载入有延迟：轮询等首行（前置组合单已报入才会有行）
        # 空态行「没有相应的查询信息!」也是 ListItem——必须排除，否则列表瞬时为空时
        # 会被当成真行立即 break → 点空态行无选中 → 服务端报"请选择要撤单的代码"（tdx564 实证）
        rows = []
        row_deadline = time.time() + 5
        while time.time() < row_deadline:
            lst = self.AutoMainWin.ListControl(AutomationId='100')
            rows = [c for c in lst.GetChildren()
                    if c.ControlTypeName == 'ListItemControl'
                    and '没有相应的查询信息' not in (c.Name or '')]
            if rows:
                break
            time.sleep(0.3)
        if not rows:
            raise Exception('可撤委托列表无数据行（前置单未报入/已成交，或列表未刷新）')
        rows[0].Click()
        time.sleep(0.3)
    # 3. 点击 撤最后一笔/撤相同代码 按钮
    self.AutoMainWin.ButtonControl(AutomationId=btn_id).Click()
    time.sleep(0.3)
    # 4. 二次弹框确认 → 提示弹框断言"撤单请求*提交" → 关框（口述流程②③）
    return self._dual_cancel_confirm()


def apply_new_stock_sr(self, stkcode, price, qty):
    """
    经典交易-双融 新股申购（批量与单只同一入口，全选→批量申购→取 sno）。

    :param stkcode: 申购代码（写报告用）
    :param price:   申购价格（页面只读）
    :param qty:     申购数量（写报告用）
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易
    self.clickbuysell()

    # 2. 菜单：新股申购(父) → 新股申购(子)
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    parent = _child_by_name(tree, '新股申购')
    if parent is None:
        raise Exception("左侧菜单 新股申购 未出现，请检查经典交易页面是否加载成功")
    child = _child_by_name(parent, '新股申购')
    # 子项不可见才点父菜单
    if not _visible(child):
        parent.Click()
        time.sleep(0.5)
        child = _child_by_name(parent, '新股申购')
    if not _visible(child):
        raise Exception("左侧子菜单 新股申购 未出现（展开父菜单后仍不可见）")
    child.Click()
    time.sleep(1.5)

    # 3. 等页面加载（全选按钮）
    select_all = self.AutoMainWin.ButtonControl(Name='全选')   # btn_all
    if not select_all.Exists(10):
        raise Exception("新股申购页加载失败：全选按钮未出现")
    # 4. 全选
    select_all.Click()
    time.sleep(0.5)

    # 5. 批量申购
    submit = self.AutoMainWin.ButtonControl(AutomationId='btn_sg')
    if not submit.Exists(3):
        submit = self.AutoMainWin.ButtonControl(Name='批量申购')
    if not submit.Exists(3):
        raise Exception("批量申购按钮未出现")
    submit.Click()
    time.sleep(0.5)

    # 6. 确认弹窗
    confirm_dialog = self.AutoMainWin.PaneControl(Name='新股申购确认')
    if not confirm_dialog.Exists(3):
        confirm_dialog = self.AutoMainWin.PaneControl(Name='批量申购')
    if not confirm_dialog.Exists(3):
        raise Exception("新股申购确认弹窗未出现")
    confirm = confirm_dialog.ButtonControl(Name='确定')
    if not confirm.Exists(3):
        raise Exception("新股申购确认弹窗内未找到确定按钮")
    confirm.Click()
    time.sleep(0.5)

    # 7. 取 sno
    sno = self._get_batch_subscribe_sno()
    return {'confirm_clicked': True, 'sno': str(sno).strip()}


def apply_new_bond_sr(self, market, qty):
    """
    经典交易-双融 新债申购（输代码-数量-申 购→取 sno）。

    :param market: '上海'/'深圳'，按右侧列表「交易市场」挑对应市场新债
    :param qty:    申购数量
    :return: {'confirm_clicked': bool, 'sno': str, 'stkcode': str, 'price': str}
    """
    # 1. 进入经典交易
    self.clickbuysell()

    # 2. 菜单：新股申购(父) → 新债申购(子)
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    parent = _child_by_name(tree, '新股申购')
    if parent is None:
        raise Exception("左侧菜单 新股申购 未出现，请检查经典交易页面是否加载成功")
    child = _child_by_name(parent, '新债申购')
    # 子项不可见才点父菜单
    if not _visible(child):
        parent.Click()
        time.sleep(0.5)
        child = _child_by_name(parent, '新债申购')
    if not _visible(child):
        raise Exception("左侧子菜单 新债申购 未出现（展开父菜单后仍不可见）")
    child.Click()
    time.sleep(0.5)

    # 3. 等页面加载（代码框 12023）
    code_input = self.AutoMainWin.EditControl(AutomationId='12023')
    if not code_input.Exists(10):
        raise Exception("新债申购页加载失败：债券代码输入框 12023 未出现")

    # 4. 列表按市场挑首只，读代码和价格
    if market not in ('上海', '深圳'):
        raise Exception(f"市场 {market} 不支持")
    bond_list = self.AutoMainWin.ListControl(AutomationId='100')
    rows = []
    row_deadline = time.time() + 10
    while time.time() < row_deadline:
        if bond_list.Exists(1):
            rows = [c for c in bond_list.GetChildren()
                    if c.ControlTypeName == 'ListItemControl']
        if rows:
            break
        time.sleep(0.3)
    if not rows:
        raise Exception("新债列表无数据行（当日无新债造数？）")
    code, bond_price = '', ''
    for row in rows:
        try:
            texts = [c.Name or '' for c in row.GetChildren()
                     if c.ControlTypeName == 'TextControl']
        except Exception:
            continue
        # 列序：0=代码 2=委托价格，交易市场以市场名开头
        if any(t.startswith(market) for t in texts) and texts:
            code = texts[0].strip()
            bond_price = texts[2].strip() if len(texts) > 2 else ''
            break
    if not code:
        raise Exception(f"新债列表未找到 {market} 市场的债券行")

    # 5. 输债券代码
    code_input.Click()
    time.sleep(0.2)
    code_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(code), charMode=False)
    time.sleep(0.5)

    # 6. 输申购数量
    qty_input = self.AutoMainWin.EditControl(AutomationId='12025')
    if not qty_input.Exists(3):
        raise Exception("申购数量输入框 12025 未出现")
    qty_input.Click()
    time.sleep(0.2)
    qty_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 7. 申 购 → 7015 确认
    submit = self.AutoMainWin.ButtonControl(AutomationId='11786')
    if not submit.Exists(3):
        raise Exception("申 购 按钮 11786 未出现")
    submit.Click()
    time.sleep(0.5)
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("新债申购确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 8. 取 sno 并关框
    sno = self.setPromptSno()
    close = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if close.Exists(3):
        close.Click()
        time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip(),
            'stkcode': str(code).strip(), 'price': str(bond_price).strip()}


# ---- 北交所（双融经典树 北交所新股申购 菜单）----

def apply_bjs_new_stock_sr(self, stkcode, price, qty):
    """
    经典交易-双融 北交所新股申购（2026-11-16 探针+口述：点列表行带出→手输价格/数量→下单）。

    :param stkcode: 申购代码（点右侧列表行带出）
    :param price:   委托价格（手动输入）
    :param qty:     委托数量（手动输入）
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易
    self.clickbuysell()

    # 2. 菜单：北交所新股申购(父) → 新股申购(子)
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    parent = _child_by_name(tree, '北交所新股申购')
    if parent is None:
        raise Exception("左侧菜单 北交所新股申购 未出现，请检查经典交易页面是否加载成功")
    child = _child_by_name(parent, '新股申购')
    # 子项不可见才点父菜单
    if not _visible(child):
        parent.Click()
        time.sleep(0.5)
        child = _child_by_name(parent, '新股申购')
    if not _visible(child):
        raise Exception("左侧子菜单 新股申购 未出现（展开父菜单后仍不可见）")
    child.Click()
    time.sleep(0.5)

    # 3. 等页面加载（代码框 12023）
    code_input = self.AutoMainWin.EditControl(AutomationId='12023')
    if not code_input.Exists(10):
        raise Exception("北交所新股申购页加载失败：证券代码输入框 12023 未出现")

    # 4. 点列表行带出数据（按代码匹配行）
    stk_list = self.AutoMainWin.ListControl(AutomationId='100')
    rows = []
    row_deadline = time.time() + 10
    while time.time() < row_deadline:
        if stk_list.Exists(1):
            rows = [c for c in stk_list.GetChildren()
                    if c.ControlTypeName == 'ListItemControl']
        if rows:
            break
        time.sleep(0.3)
    if not rows:
        raise Exception("新股列表无数据行（当日无新券造数？）")
    target = None
    for row in rows:
        if (row.Name or '').strip() == str(stkcode).strip():
            target = row
            break
    if target is None:
        raise Exception(f"新股列表未找到行 stkcode={stkcode}")
    target.DoubleClick()
    time.sleep(0.5)

    # 5. 输委托价格 12024
    price_input = self.AutoMainWin.EditControl(AutomationId='12024')
    if not price_input.Exists(3):
        raise Exception("委托价格输入框 12024 未出现")
    price_input.Click()
    time.sleep(0.2)
    price_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(price), charMode=False)
    time.sleep(0.3)

    # 6. 输委托数量 12025
    qty_input = self.AutoMainWin.EditControl(AutomationId='12025')
    if not qty_input.Exists(3):
        raise Exception("委托数量输入框 12025 未出现")
    qty_input.Click()
    time.sleep(0.2)
    qty_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 7. 下单 9704 → 7015 确认
    submit = self.AutoMainWin.ButtonControl(AutomationId='9704')
    if not submit.Exists(3):
        raise Exception("下单按钮 9704 未出现")
    submit.Click()
    time.sleep(0.5)
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("新股申购确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 8. 取 sno 并关框
    sno = self.setPromptSno()
    close = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if close.Exists(3):
        close.Click()
        time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}


def apply_bjs_new_stock_batch_sr(self, qty):
    """
    经典交易-双融 北交所新股批量申购（2026-11-16 口述：全选→逐行输价/量→申购）。

    :param qty: 委托数量（用例传入，逐行输入）
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易
    self.clickbuysell()

    # 2. 菜单：北交所新股申购(父) → 新股批量申购(子)
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    parent = _child_by_name(tree, '北交所新股申购')
    if parent is None:
        raise Exception("左侧菜单 北交所新股申购 未出现，请检查经典交易页面是否加载成功")
    child = _child_by_name(parent, '新股批量申购')
    # 子项不可见才点父菜单
    if not _visible(child):
        parent.Click()
        time.sleep(0.5)
        child = _child_by_name(parent, '新股批量申购')
    if not _visible(child):
        raise Exception("左侧子菜单 新股批量申购 未出现（展开父菜单后仍不可见）")
    child.Click()
    time.sleep(0.5)

    # 3. 等页面加载（全选 997）
    select_all = self.AutoMainWin.ButtonControl(AutomationId='997')
    if not select_all.Exists(10):
        raise Exception("北交所新股批量申购页加载失败：全选按钮 997 未出现")

    # 4. 全选
    select_all.Click()
    time.sleep(0.5)

    # 5. 表头相对坐标逐行输价/量（行不被 UIA 暴露：列界=表头项 rect，行位=表头底部+行高×序）
    stk_list = self.AutoMainWin.ListControl(AutomationId='1165')
    if not stk_list.Exists(5):
        raise Exception("批量列表 1165 未出现")
    list_rect = stk_list.BoundingRectangle
    header = stk_list.HeaderControl()
    if not header.Exists(5):
        raise Exception("批量列表表头未出现")
    h_rect = header.BoundingRectangle
    row_h = h_rect.bottom - h_rect.top
    if row_h <= 0:
        raise Exception("表头高度异常")
    col_items = [c for c in header.GetChildren()
                 if c.ControlTypeName == 'HeaderItemControl']

    def _col_center(name):
        for it in col_items:
            if (it.Name or '').strip() == name:
                r = it.BoundingRectangle
                return (r.left + r.right) // 2
        raise Exception(f"表头列 {name} 未找到")

    price_x = _col_center('委托价格')
    qty_x = _col_center('委托数量')

    # 行数：共 N 条（1042）；解析不到按可视范围估算
    count = 0
    cnt_text = self.AutoMainWin.TextControl(AutomationId='1042')
    if cnt_text.Exists(3):
        m = re.search(r'共\s*(\d+)\s*条', cnt_text.Name or '')
        if m:
            count = int(m.group(1))
    if count <= 0:
        count = int((list_rect.bottom - h_rect.bottom) // row_h)
    if count <= 0:
        raise Exception("新股批量列表无数据行")

    # 行价格：暂按行序固定（2026-11-16 拍板：第1行3.21 / 第2行1.00；
    # 行文本读不到、下限列不可编辑，DB 取价需逐行代码——待批量取码 SQL 报批后再规范化）
    row_prices = ['3.21', '1.00']

    def _dblclick(x, y):
        uiauto.Click(x, y, waitTime=0.05)
        uiauto.Click(x, y, waitTime=0.3)

    for i in range(count):
        y = h_rect.bottom + i * row_h + row_h // 2
        if y + row_h // 2 > list_rect.bottom:
            break
        price = row_prices[i] if i < len(row_prices) else row_prices[-1]
        # 双击委托价格格 → 输价 → 回车
        _dblclick(price_x, y)
        time.sleep(0.2)
        uiauto.SendKeys(str(price), charMode=False)
        time.sleep(0.2)
        uiauto.SendKeys('{Enter}')
        time.sleep(0.3)
        # 双击委托数量格 → 清除 → 输量 → 回车
        _dblclick(qty_x, y)
        time.sleep(0.2)
        keyboard.send_keys('{DEL}')
        time.sleep(0.2)
        uiauto.SendKeys(str(qty), charMode=False)
        time.sleep(0.2)
        uiauto.SendKeys('{Enter}')
        time.sleep(0.3)

    # 6. 申 购 39004 → 7015 确认
    submit = self.AutoMainWin.ButtonControl(AutomationId='39004')
    if not submit.Exists(3):
        raise Exception("申购按钮 39004 未出现")
    submit.Click()
    time.sleep(0.5)
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("新股批量申购确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 7. 取 sno 并关框
    sno = self.setPromptSno()
    close = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if close.Exists(3):
        close.Click()
        time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}


def apply_bjs_inquiry_sr(self, stkcode, price, qty):
    """
    经典交易-双融 北交所询价委托（2026-11-16 探针+口述：与新股页同构，独立实现不共用）。

    :param stkcode: 询价代码（点右侧列表行双击带出）
    :param price:   委托价格（手动输入）
    :param qty:     委托数量（手动输入）
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易
    self.clickbuysell()

    # 2. 菜单：北交所新股申购(父) → 询价委托(子)
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    parent = _child_by_name(tree, '北交所新股申购')
    if parent is None:
        raise Exception("左侧菜单 北交所新股申购 未出现，请检查经典交易页面是否加载成功")
    child = _child_by_name(parent, '询价委托')
    # 子项不可见才点父菜单
    if not _visible(child):
        parent.Click()
        time.sleep(0.5)
        child = _child_by_name(parent, '询价委托')
    if not _visible(child):
        raise Exception("左侧子菜单 询价委托 未出现（展开父菜单后仍不可见）")
    child.Click()
    time.sleep(0.5)

    # 3. 等页面加载（代码框 12023）
    code_input = self.AutoMainWin.EditControl(AutomationId='12023')
    if not code_input.Exists(10):
        raise Exception("北交所询价委托页加载失败：证券代码输入框 12023 未出现")

    # 4. 点列表行带出数据（按代码匹配行，双击）
    stk_list = self.AutoMainWin.ListControl(AutomationId='100')
    rows = []
    row_deadline = time.time() + 10
    while time.time() < row_deadline:
        if stk_list.Exists(1):
            rows = [c for c in stk_list.GetChildren()
                    if c.ControlTypeName == 'ListItemControl']
        if rows:
            break
        time.sleep(0.3)
    if not rows:
        raise Exception("询价列表无数据行（当日无询价造数？）")
    target = None
    for row in rows:
        if (row.Name or '').strip() == str(stkcode).strip():
            target = row
            break
    if target is None:
        raise Exception(f"询价列表未找到行 stkcode={stkcode}")
    target.DoubleClick()
    time.sleep(0.5)

    # 5. 输委托价格 12024
    price_input = self.AutoMainWin.EditControl(AutomationId='12024')
    if not price_input.Exists(3):
        raise Exception("委托价格输入框 12024 未出现")
    price_input.Click()
    time.sleep(0.2)
    price_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(price), charMode=False)
    time.sleep(0.3)

    # 6. 输委托数量 12025
    qty_input = self.AutoMainWin.EditControl(AutomationId='12025')
    if not qty_input.Exists(3):
        raise Exception("委托数量输入框 12025 未出现")
    qty_input.Click()
    time.sleep(0.2)
    qty_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(qty), charMode=False)
    time.sleep(0.3)

    # 7. 下单 9704 → 7015 确认
    submit = self.AutoMainWin.ButtonControl(AutomationId='9704')
    if not submit.Exists(3):
        raise Exception("下单按钮 9704 未出现")
    submit.Click()
    time.sleep(0.5)
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("询价委托确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 8. 取 sno 并关框
    sno = self.setPromptSno()
    close = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if close.Exists(3):
        close.Click()
        time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}


def apply_bjs_inquiry_batch_sr(self, qty):
    """
    经典交易-双融 北交所询价批量委托（2026-11-16 探针+口述：与新股批量同构，独立实现）。

    :param qty: 委托数量（用例传入，逐行输入）
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    # 1. 进入经典交易
    self.clickbuysell()

    # 2. 菜单：北交所新股申购(父) → 询价批量委托(子)
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    parent = _child_by_name(tree, '北交所新股申购')
    if parent is None:
        raise Exception("左侧菜单 北交所新股申购 未出现，请检查经典交易页面是否加载成功")
    child = _child_by_name(parent, '询价批量委托')
    # 子项不可见才点父菜单
    if not _visible(child):
        parent.Click()
        time.sleep(0.5)
        child = _child_by_name(parent, '询价批量委托')
    if not _visible(child):
        raise Exception("左侧子菜单 询价批量委托 未出现（展开父菜单后仍不可见）")
    child.Click()
    time.sleep(0.5)

    # 3. 等页面加载（全选 997）
    select_all = self.AutoMainWin.ButtonControl(AutomationId='997')
    if not select_all.Exists(10):
        raise Exception("北交所询价批量委托页加载失败：全选按钮 997 未出现")

    # 4. 全选
    select_all.Click()
    time.sleep(0.5)

    # 5. 表头相对坐标逐行输价/量（列界=表头项 rect，行位=表头底部+行高×序）
    stk_list = self.AutoMainWin.ListControl(AutomationId='1165')
    if not stk_list.Exists(5):
        raise Exception("批量列表 1165 未出现")
    list_rect = stk_list.BoundingRectangle
    header = stk_list.HeaderControl()
    if not header.Exists(5):
        raise Exception("批量列表表头未出现")
    h_rect = header.BoundingRectangle
    row_h = h_rect.bottom - h_rect.top
    if row_h <= 0:
        raise Exception("表头高度异常")
    col_items = [c for c in header.GetChildren()
                 if c.ControlTypeName == 'HeaderItemControl']

    def _col_center(name):
        for it in col_items:
            if (it.Name or '').strip() == name:
                r = it.BoundingRectangle
                return (r.left + r.right) // 2
        raise Exception(f"表头列 {name} 未找到")

    price_x = _col_center('委托价格')
    qty_x = _col_center('委托数量')

    # 行数：共 N 条（1042）；解析不到按可视范围估算
    count = 0
    cnt_text = self.AutoMainWin.TextControl(AutomationId='1042')
    if cnt_text.Exists(3):
        m = re.search(r'共\s*(\d+)\s*条', cnt_text.Name or '')
        if m:
            count = int(m.group(1))
    if count <= 0:
        count = int((list_rect.bottom - h_rect.bottom) // row_h)
    if count <= 0:
        raise Exception("询价批量列表无数据行")

    # 行价格：固定 1（2026-11-16 拍板）
    row_prices = ['1']

    def _dblclick(x, y):
        uiauto.Click(x, y, waitTime=0.05)
        uiauto.Click(x, y, waitTime=0.3)

    for i in range(count):
        y = h_rect.bottom + i * row_h + row_h // 2
        if y + row_h // 2 > list_rect.bottom:
            break
        price = row_prices[i] if i < len(row_prices) else row_prices[-1]
        # 双击委托价格格 → 输价 → 回车
        _dblclick(price_x, y)
        time.sleep(0.2)
        uiauto.SendKeys(str(price), charMode=False)
        time.sleep(0.2)
        uiauto.SendKeys('{Enter}')
        time.sleep(0.3)
        # 双击委托数量格 → 清除 → 输量 → 回车
        _dblclick(qty_x, y)
        time.sleep(0.2)
        keyboard.send_keys('{DEL}')
        time.sleep(0.2)
        uiauto.SendKeys(str(qty), charMode=False)
        time.sleep(0.2)
        uiauto.SendKeys('{Enter}')
        time.sleep(0.3)

    # 6. 询价 39004 → 处理弹框（可能直接出结果提示，也可能先有确认框）
    submit = self.AutoMainWin.ButtonControl(AutomationId='39004')
    if not submit.Exists(3):
        raise Exception("询价按钮 39004 未出现")
    submit.Click()
    autoit.auto_it_set_option('WinDetectHiddenText', 1)
    prompt_text = ''
    clicked_confirm = False
    deadline = time.time() + 6
    while time.time() < deadline:
        if autoit.win_exists('提示'):
            text = autoit.win_get_text('提示').strip()
            # 正文含"笔"=结果提示（已发送询价委托N笔，成功N笔）；否则视为确认框
            if '笔' in text:
                prompt_text = text
                break
        if not clicked_confirm:
            confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
            if confirm.Exists(1):
                confirm.Click()
                clicked_confirm = True
                time.sleep(0.5)
        time.sleep(0.3)

    # 7. 结果正文（询价无委托编号，仅"成功N笔"），读后关框
    sno = str(prompt_text).strip()
    success = bool(re.search(r'成功\s*[1-9]\d*\s*笔', sno))
    if autoit.win_exists('提示'):
        btn = self.AutoMainWin.ButtonControl(AutomationId='7015')
        if btn.Exists(2):
            btn.Click()
        else:
            btn2 = self.AutoMainWin.ButtonControl(Name='确认')
            if btn2.Exists(2):
                btn2.Click()
        time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': sno, 'success': success}


def tdx_classic_banktrsec_sr(self, trtype, moneytype, price):
    """
    经典交易-双融 银证转账（2026-11-17 探针+口述落盘）。

    页面点击逻辑（口述）：经典交易 → 关掉默认展开的「查询」菜单（会遮挡银证转账页）
    → 银证业务 → 银证转账。
    页面操作逻辑（口述）：选转账方式 → 不选银行（用默认绑定银行）→ 输密码
    → 输转账金额 → 转账 → 二次确认弹框 → 交易结果弹框取流水号。
    密码实测：资金密码=银行密码=123123；密码框随方向切换（11-17 16:06 探针实测：
    银行转证券=银行密码 Pane 1104，证券转银行=资金密码 Pane 1218，同位置互斥）。

    :param trtype:    业务类型，'银行转证券' / '证券转银行'
    :param moneytype: 币种；sheet 均为人民币，页面默认人民币（暂不点选 1762）
    :param price:     转账金额
    :return: {'confirm_clicked': bool, 'sno': str}
    """
    if trtype not in ('银行转证券', '证券转银行'):
        raise Exception(f"业务类型 {trtype} 不支持")
    if moneytype != '人民币':
        raise Exception(f"币种 {moneytype} 暂不支持（页面默认人民币，非人民币需补 1762 选币种步骤）")
    if str(price).strip() == '':
        raise Exception("转账金额为空")

    # 1. 进入经典交易（公共方法内会执行最大化）
    self.clickbuysell()

    # 2. 左侧菜单树（探针实测 autoId=59653）
    tree = self.AutoMainWin.TreeControl(AutomationId='59653')
    if not tree.Exists(3):
        raise Exception("左侧菜单树 59653 未出现，请检查经典交易页面是否加载成功")

    def _child_by_name(parent, name):
        for child in parent.GetChildren():
            try:
                if child.ControlTypeName == 'TreeItemControl' and child.Name == name:
                    return child
            except Exception:
                continue
        return None

    def _visible(item):
        if item is None:
            return False
        r = item.BoundingRectangle
        return r.right > r.left and r.bottom > r.top

    # 3. 「查询」默认展开会遮挡银证转账页 → 有可见子项就点一下收起（口述：点击关闭掉）
    query_node = _child_by_name(tree, '查询')
    if query_node is None:
        raise Exception("左侧菜单 查询 未出现，请检查经典交易页面是否加载成功")
    expanded_kids = [c for c in query_node.GetChildren()
                     if getattr(c, 'ControlTypeName', '') == 'TreeItemControl' and _visible(c)]
    if expanded_kids:
        query_node.Click()
        time.sleep(0.5)

    # 4. 银证业务 → 银证转账（子项不可见才点父菜单，防重复点击把菜单收起）
    biz = _child_by_name(tree, '银证业务')
    if biz is None:
        raise Exception("左侧菜单 银证业务 未出现，请检查经典交易页面是否加载成功")
    item = _child_by_name(biz, '银证转账')
    if not _visible(item):
        biz.Click()
        time.sleep(0.5)
        item = _child_by_name(biz, '银证转账')
    if not _visible(item):
        raise Exception("左侧子菜单 银证转账 未出现（展开银证业务后仍不可见）")
    item.Click()
    time.sleep(1)

    # 5. 页面加载标志：转账方式下拉 1127（探针 2026-11-17）
    combo_type = self.AutoMainWin.ComboBoxControl(AutomationId='1127')
    if not combo_type.Exists(5):
        raise Exception("双融银证转账页未加载（转账方式下拉 1127 未出现）")

    # 6. 选择转账方式（与集中版同名选项）
    transfer_type_map = {
        '银行转证券': '银行转证券(转入)',
        '证券转银行': '证券转银行(转出)',
    }
    combo_type.Click()
    time.sleep(0.5)
    self.AutoMainWin.ListItemControl(Name=transfer_type_map[trtype]).Click()
    time.sleep(0.5)

    # 7. 不选银行（1125 下拉保持默认绑定银行）；密码框按方向切换（2026-11-17 16:06 探针实测：
    #    银行转证券=银行密码 Pane 1104（标签 11492）；证券转银行=资金密码 Pane 1218（标签 11491）；
    #    两框同位置互斥，密码均 123123）
    pwd_auto_id = '1104' if trtype == '银行转证券' else '1218'
    pwd_label = '银行密码' if trtype == '银行转证券' else '资金密码'
    pwd_pane = self.AutoMainWin.PaneControl(AutomationId=pwd_auto_id)
    if not pwd_pane.Exists(3):
        raise Exception(f"{pwd_label}框 {pwd_auto_id} 未出现（转账方向={trtype}）")
    pwd_pane.Click()
    time.sleep(0.3)
    uiauto.SendKeys('123123', charMode=False)
    time.sleep(0.2)

    # 8. 转账金额 1618（先清默认值再输）
    amount_input = self.AutoMainWin.EditControl(AutomationId='1618')
    if not amount_input.Exists(3):
        raise Exception("转账金额输入框 1618 未出现")
    amount_input.Click()
    time.sleep(0.2)
    amount_input.DoubleClick()
    keyboard.send_keys('{DEL}')
    time.sleep(0.2)
    uiauto.SendKeys(str(price), charMode=False)
    time.sleep(0.5)

    # 9. 转账按钮 2010 → 二次确认弹框 7015
    submit = self.AutoMainWin.ButtonControl(AutomationId='2010')
    if not submit.Exists(3):
        raise Exception("转账按钮 2010 未出现")
    submit.Click()
    time.sleep(1)
    confirm = self.AutoMainWin.ButtonControl(AutomationId='7015')
    if not confirm.Exists(5):
        raise Exception("银证转账二次确认弹框 7015 未出现")
    confirm.Click()
    time.sleep(1)

    # 10. 交易结果弹框取流水号并关闭
    sno = self.setPromptSno()
    close = self.AutoMainWin.ButtonControl(Name='确认')
    if not close.Exists(3):
        raise Exception("银证转账结果提示框的确认按钮未出现")
    close.Click()
    time.sleep(0.5)
    return {'confirm_clicked': True, 'sno': str(sno).strip()}


# ---- 挂载 ----
_METHODS = [
            '_get_batch_subscribe_sno', 'open_new_stock_batch_page', 'apply_new_bond', 'apply_new_stock',
            'apply_new_stock_sr', 'apply_new_bond_sr',
            'apply_bjs_new_stock_sr', 'apply_bjs_new_stock_batch_sr',
            'apply_bjs_inquiry_sr', 'apply_bjs_inquiry_batch_sr',
            'tdx_classic_banktrsec', 'tdx_classic_banktrsec_sr', 'tdx_classic_multi_banktransfer', 'tdx_classic_fund_subscribe', 'tdx_classic_fund_apply',
            'tdx_classic_fund_redeem', 'click_classic_sr_repay',
            'tdx_credit_sell_collateral_sell', 'tdx_credit_sell_collateral_sell_repay',
            'tdx_credit_buy_collateral_buy', 'tdx_credit_buy_finance_buy',
            'tdx_credit_dual_order', 'tdx_credit_dual_withdraw', 'tdx_credit_dual_cancel',
            '_dual_cancel_confirm',
            '_get_contract_sno'
]
for _n in _METHODS:
    setattr(UIFunction, _n, globals()[_n])
del _n, _METHODS
