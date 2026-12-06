#json是一种轻量级的数据交互格式 可以按照指定格式去组织和封装数据
#本质是一个带有特定格式的字符串
#负责不同编程语言中数据的传递与交互 编程通用语

#json数据 python字典
{"name":"admin","age":18}
#也可以是 列表嵌套字典
[{"name":"admin","age":18},{"name":"root","age":16},{"name":"小王","age":16}]
#将其变成字符串



"""
#导入json模块
import json
准备符合格式json格式要求的python数据
data = {"name":"可乐","age":18}

通过json.dumps(data)方法把python数据转化为json数据
data = json.dumps(data)

通过json.loads(data)方法把json数据转化成python数据
data = json.loads(data)
"""

import json
data = [{"name":"admin","age":18},{"name":"root","age":16},{"name":"小王","age":16}]
json_str = json.dumps(data,ensure_ascii=False) #如果内容包含中文 要用ensure_ascil=False 告诉程序不要用码表翻译中文原样输出
print(json_str)
print(type(json_str))

#字典也行
#字符串转python数据
bb = '[{"name": "admin", "age": 18}, {"name": "root", "age": 16}, {"name": "小王", "age": 16}]'
b = json.loads(bb)
print(b)
print(type(b))