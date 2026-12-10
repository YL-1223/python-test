#多态
"""
多态 多种状态 即完成某个行为时 使用不同的对象会得到不同的状态
同样的行为(函数) 传入不同的对象 得到不同的状态
多态常作用在继承关系上

比如说造空调 造空调是一个父类 是空调标准 子类方法执行一定符合标准 但具体功能怎么实现则不同 就是多态
"""

class Animal:
    def speak(self):
        pass
class Dog(Animal):
    def speak(self):
        print("dog")
class Cat(Animal):
    def speak(self):
        print("cat")

def make(a):#以父类做声明定义以子类做实际工作
    print("函数make()中承载多态所要输出的功能")
    a.speak() #该函数提供一个统一指令speak() 变量a接收子类对象


cat = Cat() #子类对象
dog = Dog()
make(dog)
make(cat)# 函数接收子类对象 统一调用方法speak()


"""
咕咕嘎嘎 我领悟了多态的核心

父类提供的方法名是所有子类能通过函数接口的钥匙
就是这个方法名能让子类可以通过同样的行为输出不同的状态
"""

"""
抽象类
class Animal:
    def speak(self):
    pass
抽象方法 方法体是空实现的(pass)称之为抽象方法
抽象类 含有抽象方法的类称之为抽象类

配合多态 完成
抽象的父类设计 (设计标准) 顶层抽象 顶层设计 但不直接使用 配合多态完成多种功能
具体的子类实现 (实现标准)
"""

class Ac:
    def speak(self):
        print("hello")
        pass
    def ac(self):
        pass
    def be(self):
        pass

class Do(Ac):
    def speak(self):
        print("a")
    def be(self):
        print("b")
    def ac(self):
        super().speak() #这玩意好像不用特地放在对应的被复写的父类方法下
        print("c")

def mm(bb:Ac):
    bb.speak()
    # bb.be()
    bb.ac()

cc = Do()

# cc.speak()
# cc.be()     mm(cc)会输出在函数中记录的方法 没写就没有
# cc.ac()

mm(cc)