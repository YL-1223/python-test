"""
复写
子类继承父类的属性和成员方法后 如果对其不满意 那么可以进行复写
直接在子类中重新定义同名的属性方法就行
"""
class pp:
    name = "HelloWorld"
    def b(self):
        print("胡桃真可爱")
c = pp()
c.b()
print(f"{c.name}")

print("---------复写---------")
#复写
class pp1(pp):
    name = "你好世界"
    def b(self):
        print("千问真可爱")
cc = pp1()
cc.b()
print(f"{cc.name}")

# 调用父类同名成员
"""
复写后类对象调用成员时 会直接调用复写后的新成员
如果需要使用被复写的父类成员
方法1
使用成员变量 父类名.成员变量
使用成员方法 父类名.成员方法(self)
方式2
使用super()调用父类成员
使用成员变量 super().成员变量
使用成员方法 super().成员方法()
"""
class nat:
    byt = 12
    def berit(self):
        print("调用父类成员方法")
        print(self.byt)
        print("父类成员方法")
class nat1(nat):
    byt = 23
    def berit(self):
        print(f"父类成员变量{nat.byt}\n子类成员变量{self.byt}")
        nat.berit(self) #输出的是23 所以父类中书写的逻辑在子类中调用时用的数据是父类复写后的成员变量
        print("新功能")
nat1 = nat1()
nat1.berit()
#只可以在子类内部调用父类的同名成员 子类的实体对象调用默认是调用子类复写
print("------------super()-------------")
class nat2(nat):
    bytb = 22
    def berit(self):
        print("父类成员变量")
class nat3(nat2):
    bytb = 25
    def berit(self):
        print(f"初始父类成员变量{super().byt}\n父类成员{super().bytb}\n子类成员变量{self.byt}")
        super().berit()
        print("子类成员变量")
natt = nat3()
natt.berit()