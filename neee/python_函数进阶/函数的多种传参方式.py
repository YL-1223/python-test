# 位置参数
# 调用函数时根据函数定义的参数位置来传递参数
def weizhi(x,y,z):
    a = x + y + z
    b = "hello"
weizhi(1,2,3)
# 关键字参数
#函数调用的时候 通过"键 = 值"的形式传递参数
#更清晰更易使用 没有顺序需求
#位置参数与关键字参数混用的时候 位置参数必须在关键字参数前 但关键字参数不存在先后顺序
def guaniianzi(name,y,z):
    print(f"{name},{y},{z}")

guaniianzi(name="小宁",y=1,z=2)
guaniianzi(y=1,name="小宁",z=2)#关键字参数可以不用按顺序排
guaniianzi("小宁",y=1,z=2)#关键字参数可以和位置参数混用 但位置参数一定要在位置上

# 不定长参数
#可变参数 用于不确定调用的时候会传递多少个参数(不传参可以)的场景
#当调用函数时不确定参数个数时 可以使用不定长参数
#位置传递
"""
传进的所有参数都会被args变量收集 会根据传进参数的位置合并为一个元组 args是元组类型
def weizhi(*args):
    
    print(args)
    
weizhi("你好")
weizhi("你好",12)
"""
def weizhi(*args):
    print(f"内容是{args}类型是{type(args)}，另一个是{args}")


weizhi("你好")
weizhi("你好", 12)

#关键字传递
"""
参数是"键=值"的情况下 所有"键=值"都会被kwargs接收 同时根据"键=值"组成字典
def guanjianzi(**kwargs):
    print(kwargs)
    
guanjianzi(kwargs=12,kwargs="hello")
    """
def guanjianzi(**kwargs):
    print(f"内容是{kwargs}类型是{type(kwargs)}")

guanjianzi(kw=12, args="hello")
# 缺省参数
#也叫默认参数 为参数提供默认值 调用参数时可不传该默认参数的值
#所有位置参数必须出现在默认参数前 包括函数定义和调用
#当调用函数时没有传递参数 就会默认使用缺省参数对应的值
def bbb(name,age,gender = "男"): #默认参数放最后
    print(f"bbb中{name},{gender},{age}")
bbb("e",11)
bbb(age=0,name="你好",gender="无")
bbb("你好",age=0) #位置参数必须是放前面的
