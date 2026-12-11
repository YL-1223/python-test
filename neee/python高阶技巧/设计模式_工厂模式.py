"""
当需要大量创建一个类的实例的时候 可以使用工厂模式
即 从原生的使用类的构造去创建对象的形式
迁移到，基于工厂提供的方法去创建对象的形式
"""

class A:
    pass
class B:
    pass
class C:
    pass

class D_Factory:
    def gongchang(self,biaoji):
        if biaoji == 'a':
            return A
        elif biaoji == 'b':
            return B
        else:
            return C

duixiang = D_Factory()

A_duixiang = duixiang.gongchang('a')
B_duixiang = duixiang.gongchang('b')
C_duixiang = duixiang.gongchang('hello')

"""
优点
大批量创建对象的时候有统一的入口 易于代码维护
当发生修改 仅修改工厂类的创建方法即可
符合现实世界的模式 既由工厂来制作产品(对象)
"""