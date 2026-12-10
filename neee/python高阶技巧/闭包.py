#闭包
"""
定义双层嵌套函数 内层函数可以访问外层函数的变量
将内层函数作为外层函数的返回 此内层函数就是闭包函数
def outer(logo):
    def inner(msg):   对于inner函数来说 logo就是外部变量 最终让内部函数inner能使用外部变量logo
        print(f'<{logo}>{msg}<{logo}>')
    return inner
fn1 = outer('hello')
fn1('world')

在函数outer中 fn1 = outer('hello') 给logo传入值hello
输出函数inner(msg) 而此时函数inner中 logo已经被赋值 且在内部函数不可随意修改
并将函数inner(msg)赋值给fn1 后续fn1('world')相当于inner(msg)

"""

def bb(a):
    def b(c):
        print(f"内层函数使用外部变量{a}\n且{a}定义后在内部函数不可随意修改\n内部函数{a}固定,但{c}可修改")
    return b
#定义一个变量 hh 承接函数b(c)
hh = bb(1207) #生成一个闭包 得到内部函数(闭包函数)
hh("内部函数形参")#内部函数可以正常使用 外部变量被记住 每次调用都能正常使用 但不能直接修改

print("------------------")
hh(45) #a对函数是内部临时变量 对于函数b(c)来说 是建包后可以随时调用的外部变量

#在闭包中修改外部函数变量的值
#关键字nonlocal
#需要使用nonlocal关键字修饰外部函数的变量才可以在内部函数中修改它 声明变量

def outer(num1):
    def inner(num2):
        nonlocal num1
        num1 += num2
        print(f"num1的值是{num1}")
    return inner

hh = outer(12)
hh(12)


#闭包实现ATM
def yue(b): #确保外部变量本质是外层函数的内部临时变量
    def cunkuan(a,ff = True):
        nonlocal b
        if ff:
            b += a
            print(f"存入{a}现余额为{b}")
        else:
            b -= a
            print(f"取出{a}现余额为{b}")
    return cunkuan
c = yue(0)
c(1)
c(100)
c(100,ff = False)

"""
优点 
不定义全局变量 也可以让函数持续访问和修改一个外部变量
闭包函数引用的外部变量 是外层函数的内部变量 作用域封闭难以被误操作修改

缺点
由于内部函数持续引用外部函数的值 所以会导致这一部分内存空间不被释放 一直占用内存
"""