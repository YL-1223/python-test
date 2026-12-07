#类的定义和使用
"""
class 类名称: class是关键字 表示要定义类了
     类的内容体
    类的属性 即定义在类中的变量 (成员变量)
    类的行为 及定义在类中的函数 (成员方法)
创建类对象的语法
对象 = 类名称()
"""

##成员变量和成员方法
#类中并不仅可以定义属性来记录数据
#也可以定义函数来记录行为

#类的中定义的属性(变量) 成员变量
#类中定义的行为(函数) 成员方法

"""
关键字self
def 方法名(self,形参1,....形参n)
    方法体
在方法内部 想要访问类的成员变量 必须用self
"""
class lei:
    name = None
    def lei_xinwei(self):
        print(f"大家好，我的名字是{self.name}")
    def l(self,nn):
        print(f"你好啊{nn}，{self.name}")#传参时可以不管self
lei_i = lei()
lei_i.name = "编号1"
lei_i.lei_xinwei()

#传参时可以不管self