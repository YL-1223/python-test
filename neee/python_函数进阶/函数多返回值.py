"""
如果一个函数
def return_num():
    return1
    return2
那么只会执行return1
"""

"""
如果一个函数 要有多个返回值
变量之间用逗号隔开 
按照返回值顺序 写对应顺序的的多个变量接收
支持不同类型的数据return

def test_return()
    return1,2
    
x,y = test_return()
print(x) #x接受1
print(y) #y接受2
"""

def num():
    a = 1
    b = "hello"
    c = 1.2
    return a,b,c
x,y,z = num()
print(x)
print(y)
print(z)