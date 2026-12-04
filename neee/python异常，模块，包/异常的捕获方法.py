#世界上没有完美的程序
#异常处理 在力所能及的范围内 对可能出现的bug 进行提前准备 提前处理

"""
BUG分为两种形式
整个程序因为一个bug直接停止运行
对bug进行提醒 整个程序继续运行  这个需要捕获异常

捕获异常的作用
提前假设某处会出现异常 做好提前准备 当真的出现异常时 可以有后续手段
"""
"""
基本语法
try:
    可能发生错误的代码
except:
    如果出现异常执行的代码
"""

#通过open打开一个不存在的文件
try:
    f = open("D:/test2.txt","r")
except:
    print("出现异常了，因为文件不存在，我将用'w'模式打开文件")
    f = open("D:/test2.txt","w")


"""
捕获指定异常
try:
    print(name)
except NameError as e: #NameError是异常类型 e是异常对象
    print("name 出现变量未定义异常")
"""
#捕获指定异常
try:
    print(name)
except NameError as e:
    print(e)
    print("出现变量未定义异常")

#捕获多个异常
#当捕获多个异常 可以把要捕获的异常类型的名字 放到except后 并使用元组的方式进行书写
"""
try:
    print(1/0)
except (NameError,ZeroDivisionError) as e:
    print("ZeroDivisionError错误...")
"""
