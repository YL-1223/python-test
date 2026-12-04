# i = 1
# while i <= 100:
#     print(f"今天是第{i}天，准备")
#     j = 1
#     while j <= 10:#靠空格缩进来确定嵌套
#         print(f"每天送{j}支玫瑰花")
#         j+=1
#     print("说好话")
#     i += 1
# print(f"坚持到第{i -1},成功")


#知识补充
print("Hello",end='')
print("World",)

#\t,效果等于tab键，让字符对齐
print("Hello\tWorld")
print("you\tcan\tplease\thelpme")
print("胡桃\t琪亚娜")

#用while循环打印九九乘法表
#控制行的循环 i<=9
# 控制每一行输出的循环j<=i
#每一行内容 j*i

#定义外层循环的控制变量
i = 1
while i <= 9:
    #定义内层循环的控制变量
    j = 1
    while j <= i:
        #内层循环的print语句，不要换行，通过\t字表符进行对齐
        print(f"{j} * {i} = {j * i}\t",end = '')
        j += 1
    i += 1
    print()#print语句空内容，就是输出一个换行





