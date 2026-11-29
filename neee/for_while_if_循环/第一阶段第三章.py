#判断句

#布尔类型和比较运算符
#表示真和假
#布尔(bool)表示真假
#本质 Ture(1) 真  False(0) 假
"""
不仅可以自行定义，同时也可以通过计算来得出
也就是使用比较运算符进行比较运算
"""
#格式 变量名称 = 布尔类型字面量

#比较运算符和比较运算
result = 10 > 5
print(f"10 > 5 的结果是:{result},类型是:{type(result)}")


#比较运算符
"""
==(判断是否相等，满足为ture,不满足为false.),
!=(和==相反),
>（是否大于右边）,<（是否小于右边）,
>=（大于等于），<=（小于等于）
"""

#定义变量储存布尔类型数据
bool_1 = True
bool_2 = False
print(f"bool_1的内容是{bool_1}，它的类型是{type(bool_1)}")

#比较运算
num1 = 10
num2 = 10
num3 = 12
num4 = 13

print(f"10 == 10的结果是{num1 == num2}")
print(f"10 != 10的结果是{num1 != num2}")
print(f"12 < 10的结果是{num3 < num2}")
print(f"13 > 12的结果是{num4 > num3}")
print(f"13 >= 12的结果是{num4 >= num3}")
print(f"13 <= 12的结果是{num4 <= num3}")

print("--------------------判断语句")

#if语句
#基本格式
"""|if 要判断的条件:
   |0000条件成立时候要做的事情"""
age = 127
if age >= 18:
    print("大于")
#尝试input()语句与if语句结合
day = int(input("你好，请问你今年多少岁"))
day_type = type(day)
#if 如果就怎么样
if day >= 18:
    print("哦哦，那你今年成年了")
    print("时间过得真快啊")
#else 不然就怎么样 elif是else if 缩写
elif 15 <= day < 18:
    h = (18 - day) * 1 / 1 // 1 ** 1 + 0 #纯炫技
    print(f"那你还有{int(h)}年就上大学了")
    p = input(f"那你现在过的怎么样，回答{'还不错', '不太好'}")
    if p == "还不错":
        print("那就好")
    elif p == "不太好":
        print("没事，那你就休息休息")

elif day < 15:
    print("那你现在在什么学校吧")

#判断是否要买票
bit = int(input("请问您今年多少岁"))
if bit >= 18:
    print("您已经成年了，需要买票")
else:
    print("您未成年，不需要买票")

#if else elif 语句组合使用
#if 条件1 满足做什么
#elif 条件2 满足做什么
#else 都不满足作什么

# height =int(input("请输入你的身高"))
# vip_level =
if (height := int(input("请输入你的身高"))) <= 120:
    print(f"您的身高与120差{120 - height}您可以免费游玩")
elif int(input("请输入您的VIP级别")) > 3:
    print("您也可以免费游玩")
else:
    print("你需要买票")
print("祝您游玩愉快")

import random
num = random.randint(1,10)

guess_num = int(input("请输入你要猜测的数字"))

if guess_num == num:
    print("恭喜，第一次就猜对了")
else:
    if guess_num > num:
        print("你猜的数字大了")
    else:
        print("你才的数字小了")

    guess_num = int(input("请再次输入你要猜测的数字"))




