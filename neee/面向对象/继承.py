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
phone1 = Phone1()
phone1.diyi = 11
phone1.jia()

class Phone2(Phone1):
    diyi2 = None
    def xin(self):
        print("新功能")
phone2 = Phone2()
phone2.diyi = 11
phone2.diyi2 = 12
phone2.jia()
phone2.xin()