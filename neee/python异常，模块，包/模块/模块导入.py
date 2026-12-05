#模块导入
"""
python模块(module) 是一个python文件 以.py结尾 模块能定义函数 类和变量
模块里也包含可执行的代码
每个模块就是一个工具包 每个工具包都有不同的功能
"""
#模块就是一个python文件 里面有类，函数 变量等 可以直接导入过来用
"""
模块的导入方式
模块在使用前需要先导入
模块语法
[form 模块名] import [模块 | 类 | 变量 | 函数 | *] [as 别名]
常见使用方法
import 模块名
form 模块名 import 类，变量，方法等
form 模块名 import *
import 模块名 as 别名
form 模块名 import 功能名 as 别名
"""

"""
import 模块名
import 模块名1，模块名2

模块名.功能名()
"""
#使用import导入time模块使用sleep功能 sleep是time模块中的一个函数
import time # 导入time模块 CTRL+鼠标点击 可以查看它的代码
print("第一次输入")
time.sleep(1) #调动time模块中sleep功能 程序到此处会暂停输入的秒数 "."用来确认层级关系
print("十秒后第二次输入")

print("--------------from 模块名 import *--------------")
"""
from 模块名 import功能名
功能名()

from 模块名 import *
'*'号代表所有的意思
此语法表示调动模块中所有功能
"""
from time import sleep
print("在form下使用功能可以直接写功能名()")
sleep(1)
print("5秒后功能实现")

from time import *
print("导入全部功能")
sleep(1)
print("导入成功")

print("------------------as 别名----------------------")
"""
as 别名 改个简单点的名字
模块定义别名
import 模块名 as 别名
功能定义别名
from 模块名 import 功能 as 别名
"""
import time as t
print("定义别名t")
t.sleep(1)
print("定义效果和time一样")
t.sleep(2)

from time import sleep as t
print("给sleep功能定义别名为t")
t(1)
print("将sleep功能定义别名为t后功能无变化")


#一般导入模块会直接写在开头 下面再是功能代码