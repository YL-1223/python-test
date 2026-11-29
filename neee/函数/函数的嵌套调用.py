def b1():
    print("b2")
def b2():
    print("b1")
    b1()#在b2中调用了b1
    print("b3")
b2()

#变量的作用域
#局部变量
"""
定义在函数体内部的变量，只在函数体内部生效
def testA():
    num = 100
    print(num)
testA()
print(num) 这里的num不识别 print不执行
"""
#全局变量 在函数体内外都能使用
"""
变量在函数外
num = 200

def f1():
    print(num)
def f2():
    print(num)

f1()
f2()
print(num)
"""

#关键字global
num = 200

def f1():
    print(num)
def f2():
    global num #将外面的num一并改了
    num = 500 #局部变量变全局变量
    print(num)

f1()
f2()
print(num) #受global影响改变



