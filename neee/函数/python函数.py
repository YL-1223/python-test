#函数，组织好的，可重复使用的，用来实现特定功能的代码块
# name = "itheima"  len()是python的内置函数，可重复使用，实现特定功能
# length = len(name)
# print(length)

#函数的使用
# 统计字符串长度，不使用内置函数len()
str1 = "itheima"
str2 = "hutao"
str3 = "python"

count1 = 0
for i in str1:
    count1 += 1
print(f"字符长度itheima的长度是{count1}")

count2 = 0
for i in str2:
    count2 += 1
print(f"字符长度hutao的长度是{count2}")

count3 = 0
for i in str3:
    count3 += 1
print(f"字符长度python的长度是{count3}")

#转换成函数形式
print("转换成函数形式")

def my_len(date):
    count = 0
    for i in date:
        count += 1
    print(f"字符长度{date}的长度是{count}")
my_len(str1)
my_len(str2)
my_len(str3)

#函数
"""
def my_len(date):  #
    count = 0
    for i in date:
        count += 1
    print(f"字符长度{date}的长度是{count}")
"""



