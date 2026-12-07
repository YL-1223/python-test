"""
单纯的属性赋值效率太低了
对象名()
像函数(方法)那样 通过传参对属性赋值
需要__init__构造方法

在创建类对象的时候 会自动执行
创建对象的时候 将传入参数自动传递给__init__方法使用
"""

class bb :
    name = None
    age = None
    def __init__(self,name,age):
        self.name = name
        self.age = age
        print("对属性进行赋值")

i = bb("世界",12)
print(i.name)
print(i.age)