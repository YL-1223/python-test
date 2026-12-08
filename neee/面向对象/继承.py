#继承
#如果一个类要增加新的功能 那在原类上修修改改就叫继承
"""
单继承
class 子类名(父类名):
    新内容
将从父类那里继承(复制)来成员变量和成员方法(不含私有)
"""

class Phone1:
    diyi = None
    def jia(self):
        print("旧型号")
# phone1 = Phone1()
# phone1.diyi = 11
# phone1.jia()

class Phone2(Phone1):
    __dd = None
    diyi2 = None
    def xin(self):
        print("新功能")
    def nn(self):
        print(f"输出{self.__dd}")
phone2 = Phone2()
phone2.diyi = 11
phone2.diyi2 = 12
phone2.jia()
phone2.xin()

"""
多继承
一个子类继承多个父类 可以继承很多功能
class 类名(父类1,父类2,父类3)
    类内容体
"""
class Ba:
    def ss(self):
        print("父类12")

class Phone3(Ba,Phone2 ):
    name = None
    def bbbbb(self):
        print("你好，世界")
ccc = Phone3()
ccc.name = 123
ccc.diyi = 1
print(f"{ccc.name}和{ccc.diyi}")
ccc.jia()
ccc.xin()
ccc.bbbbb()
ccc.ss() #父类排布顺序不用管


print("-------pass关键字--------")
class pp(Ba,Phone2):
    pass #pass关键字 表示这里面没有内容跳过 可以用来继承功能又不相加新功能时用
c = pp()
c.jia()
c.xin()

# 多继承中 如果有同名成员 那默认以从左到右为优先级
#先继承的保留 后继承的被覆盖
class ppp:
    def jia(self):
        print("同名继承")

print("----------同名成员----------")
class bp(ppp,Phone1):
    pass

c = bp()
c.jia()

print("-----------反方向------------")
class bp(Phone1,ppp):
    pass

c = bp()
c.jia()