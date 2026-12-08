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