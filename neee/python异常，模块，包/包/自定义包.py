#如果python模块太多了 就有可能造成一定的混乱 这时候就需要包去管理它
#物理而言 包就是文件夹 在该文件夹下包含一个__init__.py文件
#该文件夹可用于包含多个模块文件 可以称为一个大模块

#__init__.py.py文件 有它就是包 没有就是文件夹
#这个文件控制着包的导入行为
"""
导入方式
一
import 包名.模块名
包名.模块名.目标
"""
import my_package.my_module
import my_package.my_module1

my_package.my_module.bb() #在包的管理下 哪怕功能重复也能正常使用
my_package.my_module1.bb()



#还可以from导入
from my_package import my_module as m1
m1.bb()
from my_package import my_module1 as m2
m2.bb()

#使用__all__
from my_package.my_module import *
# bb() __all__ 和函数位置无关 无论是在上或在下 只要不在列表里 *就无法调用
aa()
cc(1,2)


#在包中也有与__all__功能类似的文件
#在__all__.py中 用__all__写入模块名 未写入的模块 *无法调用
from my_package import *
my_module.cc(3,4)
#my_module1.bb()

from my_package import my_module1
my_module1.bb()