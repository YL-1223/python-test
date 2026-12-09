"""
pycharm可以通过类型注解来提示功能
在代码中涉及数据交互的地方 提供数据类型的注解

基础类型注解
var_1: int = 10
var_2: float = 2.2
var_3: str = 'hello'
var_4: bool = True

类对象数据类型注解
class Student:
    pass
stu: Student = student()

基础容器类型注解
my_list: list = []
mu_tuple: tuple = ()
my_set: set = set()
mu_dict: dict = ()
mu_str: str = 'hello'

容器类型详细注解
my_list: list[int] = [1，2，3]
my_tuple: tuple[int,str,float] = (1，十几件，1.2)
my_set: set[int] = {1, 2, 3}
my_dict: dict[str,int] = {'你好':666}
元组类型设置类型详细注解 需要将每一个元素都标记出来
字典类型设置类型详细注解 需要两个类型 第一个是key 第二个是value
"""
import json

#变量注解
var_1: int = 10 #表示在变量var_1里存储的类型是整数
#类注解
class var_2:
    pass
stu: var_2 = var_2()#表示类类型 stu对象是var_2类型 类对象为var_2()
#数据容器注解
my_list: list[int] = [1, 2, 3] #表示my_list为list类型 里面存储的数据类型为int

#注释注解
##type:类型

class bb:
    var_3 = "你好" #type:str  #表示数据类型为str
    var_4 = json.loads('{"hello":"world"}') #type:dict[str,str] #将字符串转化为字典

#类型注解 在午饭直接看出变量注释时会添加变量的类型注解
#是提示性的 非决定性的

"""
函数(方法)形参 返回值 进行类型注解
def 函数方法名(形参名:类型，形参名:类型...) -> 返回值类型:
    pass
    return
"""
def hello(x:int,y:int) -> int:
    return x + y
print(f"{hello(10,20)}")

"""
Union类型
my_list: list[int] = [1, 2, 3]

可以描述混合的类型
如 my_list = [1,2,'hello','world']
语法
from typing import Union
my_list: list[Union[int,str]] = [1, 2, 3，'hello', 'world'] 表示里面存储的数据要么是int要么是str
my_dict: dict[str,Union[int,str]] = {'hello':'world','你好':123} 表示key value
"""
from typing import Union

def faunc(data: Union[str,int]) -> Union[str,int]:
    return data
print(f"{faunc(10)}")
print(f"{faunc("你好")}")