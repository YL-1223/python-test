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
my_package.my_module1.bb() #在包的管理下 哪怕功能重复也能正常使用
