#作用
# 返回结果
#返回值，程序在完成事情后，最后给调用者的一个结果
def add(a,b):
    r = a+b
    return r #将r的结果返回给调用者
r1 = add(1,2)#r1为调用者
print(r1)

#格式
# def 函数():
#     函数体
#     return 返回值
#     print() 在def中return后面的语句是不会输出的
# 变量 = 函数(参数)  #变量就能接收到函数的返回值


#返回值的None类型
"""
如果函数没有使用return语句返回数据，仍会有返回值
无返回值结果，实际就是返回了None这个字面量
表示返回值没有意义，空值
类型为<class 'NoneType'>
"""
def add(a,b):
    r = a+b
r1 = add(1,2)
print(f"无return返回结果是{r1}")


#None的应用价值
"""
用在函数没有返回值上
在if语句中None等同于False，可在函数中主动返回None，配合if做相关处理
定义变量 但暂时不需要变量有具体数字，可以用None来代替
"""
def check_age(age):
    if age >= 18:
        return "TURE"
    else:
        return None
age = int(input("请输入你的年龄"))
b = check_age(age)
print(f"你的年龄是{age},{b}")

if not b:#b = None
    print("你还未成年")
else:
    print("你已成年")


#暂时顶替数据，占位置
name = None
print(type(name))
print(name)