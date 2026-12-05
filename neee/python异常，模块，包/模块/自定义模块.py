#自定义模块
#新建一个python文件 命名为.py 并定义函数
from my_module import ttt
ttt(2,3)

#如果定义了两个模块 两个模块中有同名的功能 那么按顺序 下面的会把上面的覆盖掉
from my_module import ttt
from my_module1 import ttt
ttt(1,2)

#测试模块
#在模块中 如果你写完了一个功能 并在模块中调用了它 那么在模块外调用模块的时候 该功能会自动执行一遍
# 如果要解决 可以通过main 变量解决
"""
整个python文件 内置有一个变量叫__name__ 运行时变量名称标记为__main__
而在模块外调用时 变量名称不为main 就不会执行
"""
#不使用main
from my_module import tt
#这里因为上面调用过ttt 初次调用时模块会直接整个执行一遍 tt的值跑ttt那了

#使用main
from my_module1 import t1

#__all__变量
#当时使用from __all__ import *时 只能调用__all__列表中的元素
from __all__ import *
test_A()
#test_B() #手动导入可以用