#函数作为参数传递
#以往参数都是数据 但函数本身也可以作为参数传入另一个参数内
def test(com):
    bb = com(1,2)
    print(bb)
def com(x,y):
    return x + y
#com作为参数 传入了test函数使用
#计算逻辑的传递 而非数据的传递
#数据可以确定 但传入逻辑不确定
test(com)

#lambda匿名函数
"""
def关键字 可以定义带名称的函数
有名称的函数 可以基于名称重复使用
def a()
lambda关键字 可以定义匿名函数
无名称的函数 只可以临时使用一次
"""

"""
lambda 传入参数:函数体(一行代码)
传入参数表示匿名函数的形式参数 如x,y表示接收两个形式参数
函数体 就是函数的执行逻辑 只能写一行 不可多行
"""
def test(com):
    bb = com(1,2)
    print(bb)
test(lambda x,y : x + y)



