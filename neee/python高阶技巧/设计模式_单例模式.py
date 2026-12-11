#设计模式是一种编程套路 可以极大地方便程序的开发
#最常见最经典的设计模式 就是面向对象
#设计模式很多

class Tool:
    pass

t1 = Tool()
t2 = Tool()
print(t1) #这样只会输出内存地址 可以看见 t1和t2不一样
print(t2)

#单例模式
"""
是一种常用的软件设计模式 该模式的主要目的是确保一个类只有一个实例存在
在整个系统中 某个类只能出现一个实例时 就要用上单例对象

保证一个类只有一个实例 并提供一个访问它的全局访问点
当一个类只能有一个实例 而客户可以从一个众所周知的访问点访问它时
"""
class StrTools:
    pass

str_tool = StrTools()

#然后可以在里一个文件中导入对象 也可以直接用
# from test import str_tool

s1 = str_tool
s2 = str_tool
print(s1)
print(s2) #这样就创建的都是同一个对象


