#使用对象完成数据组织的思路
#在程序中 可以做到和生活中那样 设计表格 生产表格 填写表格的组织形式

"""
设计表格 设计类(class)
class 类名:
    定义变量 = None(待定)

打印生产表格 创建对象
基于类创建对象
对象名1 = 类名()   类名()这是一个照着类提供的模板打印的动作 对象名1是打印好的表格
对象名2 = 类名()

填写表格 对象属性赋值
对象名1.变量名 = 数据
"""
from 函数.函数的嵌套调用 import b2


#类是一个总数据仓库图纸 创建对象是造着类建仓库 对象属性赋值就是装东西 按图纸规划的房间装

#设计一个类
class bb:
    name = None# 姓名
    age = None #年龄
    gender = None #性别
    nationality = None #国籍
    native_pla =None #籍贯
#创建对象
b1 = bb()
#对象属性赋值
b1.name = "胡桃"
b1.age = 16
b1.gender = "male"
b1.nationality = "璃月"
b1.native_pla = "往生堂"

