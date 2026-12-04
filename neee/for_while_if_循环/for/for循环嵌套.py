i = 1
for i in range(1,101):
    print(f"今天是第{i}天")
    b = 1
    for b in range(1,10):
        b += 1
    print(f"今天送{b}朵玫瑰")
print(f"坚持到第{i}天")

#for循环嵌套，while循环嵌套，运算符，布尔值，数据拼接，if语句

# i = 0
# a1 = int(input("请输入数字"))
# a2 = int(input("请输入你要算的数字"))
# while a1:
#     for x in range(1,a1):
#         print()
#         if x == a1:
#              b =int(x * a2)
#             print(f"恭喜，你现在的数字是{b}")

#for语言九九乘法表
#内层循环
for x in range(1,10):
    # 外层循环
    for y in range(1,x + 1):
        #\t 让字符首端对齐  end = '' 换行
        print(f"{y} * {x} = {y * x}\t",end = '')
    print()#规定当前层级换行
