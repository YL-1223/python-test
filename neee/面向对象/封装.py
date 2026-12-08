#面向对象 基于模板(类)去创建实体(对象) 使用对象完成功能开发
#封装
"""
将现实世界的属性和方法描述为成员变量和成员方法
完成程序对现实世界的描述
现实世界中的事物的属性和行为 不一定对用户开放 有开放的也有隐藏的
类也支持
在类中 提供了私有成员的形式来支持
私有的成员变量
私有的成员方法

定义 在名称前面以__为开头就可以完成设置
"""

class Phone:
    init = None
    pro = None
    __voitage = None #私有成员变量
    def bb(self):
        print(self.init)
        print(self.pro)
    def __keep(self): #私有成员方法
        print(self.init)
        print(self.pro)
phone = Phone()
phone.init = "名字"
phone.pro = 12
phone.bb()

phone.__voitage = "你好" #不报错 但无效
phone.__keep() #报错