from io import StringIO
import sys

print("=== 简易记账工具功能测试 ===")
print()

test_input = StringIO('1000\n工资\n')
original_stdin = sys.stdin
sys.stdin = test_input

from account_book import records, add_record, show_records, show_statistics
records.clear()

print("1. 测试添加收入记录:")
add_record('收入')
print("记录数:", len(records))
print()

test_input = StringIO('500\n买菜\n')
sys.stdin = test_input

print("2. 测试添加支出记录:")
add_record('支出')
print("记录数:", len(records))
print()

sys.stdin = original_stdin

print("3. 查看所有记录:")
show_records()
print()

print("4. 统计收支:")
show_statistics()
print()

print("=== 测试完成！ ===")
