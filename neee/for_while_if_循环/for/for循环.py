#基础语法
"""
while 循环条件自定义，自行控制循环条件
for 循环是一种"轮询"，是对一批内容"逐个处理",无法定义循环条件
"""
"""
格式:
for 临时变量 in 待处理数据集(序列):
    循环满足条件时执行的代码
"""
#for 循环把待处理的数据集挨个取出，并赋予临时变量
name = "胡桃"
for b in name:
    print(b)


#数一数有几个a
i = 0
name = input("请输入一段话")
name2 = input("请输入你想检索的字或字母")
for c in name:
    if c == name2 :
        i += 1
print(f"你输入的数据中有{i}个{name2}")


# range语句
#序列:for循环的待处理数据集
#序列类型:内容可以一个个依次取出的一种类型，如字符串，元组，列表
#for_while_if_循环：本质，序列类型
"""格式
range(num) 获取一个从0开始，到num结束的数字序列(不含num本身)
range(num1,num2) 获得一个从num1开始,num2结束的数字序列(不含num2本身)
range(num1,num2,step) 获得一个从num1开始,num2结束的数字序列(不含num2本身)
数字之间的步长（差），以step为准，step默认为1.
"""

for x in range(10,100,10):
    print(x)

for x in range(2):#x在这里不做输出，range(10)仅规定执行次数
    print("送玫瑰花")

# for i in range(12):
#     print(i)
# print(i)
#规范上不允许那个在for循环外面的print(i)存在
#for循环的作用域规范上限定为作用域内
#如果要访问，在循环外提前定义好
i = 0
for i in range(2):
    print(i)
print(i)
