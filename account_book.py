#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
简易个人记账小工具
功能：添加收支记录、查看记录、统计收支、退出程序
"""

import sys
from datetime import datetime

# 初始化存储：列表 + 字典 临时存储记录
records = []

def add_record(record_type):
    """添加收入或支出记录"""
    print(f"\n--- 添加{record_type} ---")
    
    # 金额输入校验
    while True:
        amount_str = input("请输入金额：")
        try:
            amount = float(amount_str)
            if amount <= 0:
                print("金额必须为正数，请重新输入！")
                continue
            break
        except ValueError:
            print("输入无效，请输入数字！")
    
    note = input("请输入备注：")
    
    # 自动生成当前系统时间
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # 创建记录字典
    record = {
        "type": record_type,
        "amount": amount,
        "note": note,
        "time": current_time
    }
    
    # 添加到记录列表
    records.append(record)
    print(f"{record_type}记录添加成功！")

def show_records():
    """查看所有记录"""
    print("\n--- 所有收支记录 ---")
    if not records:
        print("暂无记录！")
        return
    
    for i, record in enumerate(records, 1):
        print(f"{i}. [{record['time']}] {record['type']}: ¥{record['amount']:.2f} | 备注：{record['note']}")

def show_statistics():
    """统计总收支和余额"""
    print("\n--- 收支统计 ---")
    if not records:
        print("暂无记录，无法统计！")
        return
    
    total_income = 0.0
    total_expense = 0.0
    
    for record in records:
        if record["type"] == "收入":
            total_income += record["amount"]
        else:
            total_expense += record["amount"]
    
    balance = total_income - total_expense
    
    print(f"总收入：¥{total_income:.2f}")
    print(f"总支出：¥{total_expense:.2f}")
    
    # Windows 控制台颜色支持
    if sys.platform == 'win32':
        import ctypes
        kernel32 = ctypes.windll.kernel32
        kernel32.SetConsoleMode(kernel32.GetStdHandle(-11), 7)
    
    # 余额彩色显示（ANSI 转义码）
    if balance >= 0:
        print(f"\033[92m余额：¥{balance:.2f}\033[0m")  # 绿色
    else:
        print(f"\033[91m余额：¥{balance:.2f}\033[0m")  # 红色

def print_menu():
    """打印主菜单"""
    print("\n" + "="*30)
    print("简易个人记账小工具")
    print("="*30)
    print("1. 添加收入记录")
    print("2. 添加支出记录")
    print("3. 查看所有记录")
    print("4. 统计总收支/余额")
    print("5. 退出程序")
    print("="*30)

def main():
    """主函数：程序入口"""
    print("欢迎使用简易个人记账小工具！")
    
    while True:
        print_menu()
        
        choice = input("请选择功能（输入数字）：")
        
        if choice == "1":
            add_record("收入")
        elif choice == "2":
            add_record("支出")
        elif choice == "3":
            show_records()
        elif choice == "4":
            show_statistics()
        elif choice == "5":
            print("\n感谢使用，再见！")
            break
        else:
            print("\n无效选择，请输入 1-5 之间的数字！")
        
        # 暂停一下，让用户看清结果
        input("\n按回车键继续...")

if __name__ == "__main__":
    main()
