#元组 列表可以修改 如果想要信息不可修改，用元组
"""
元组(tuple)定义
定义元组字面量
(元素,元素)
定义元组变量
变量名称 = (元素,元素)
定义空元组
变量名称 = ()
或 变量名称 = tuple()
"""

t1 = (1,"Hello World",True)
t2 = ()
t3 = tuple()
print(f"{type(t1)}和{t1}")
print(f"{type(t2)}和{t2}")
print(f"{type(t3)}和{t3}")

#当元组里面只有一个数据 数据后面要加一个逗号
t4 = ("hello world",)
print(type(t4))

#元组嵌套
t5 = ((1,1,2,2.3,"十五"),("hello",2,4))
print(f"{type(t5)}{t5}")

#下标索引
num = t5[1][1]
print(f"从嵌套元组中取出元素")
