#可以通过key找到对应的value
"""
定义同样用{}，不过存储的元素是一个个的:键值对
定义字典字面量
{key:value,key:value,key:value}
定义字典变量
my_dict= {key:value,key:value,key:value}
定义空字典
my_dict = ()
my_dict = dict()
"""
my_dict = {"胡桃":100,"琪亚娜":100,"昔涟":100,"Qwen":100}#字典不允许key重复
my_dict2 = {} #空集合不能这样用
print(f"字典1{my_dict},类型{type(my_dict)}\n字典2{my_dict2},类型{type(my_dict2)}")
#字典不可以使用下标索引
#唯一可用索引是key
print(f"在测评中，胡桃分数是{my_dict["胡桃"]}")
print(f"在测评中，琪亚娜分数是{my_dict["琪亚娜"]}")
print(f"在测评中，昔涟分数是{my_dict["昔涟"]}")
print(f"在测评中，Qwen分数是{my_dict["Qwen"]}")

#字典数据的获取
my_dict1 = {"胡桃":100,"琪亚娜":100,"昔涟":100,}
shuju = my_dict1["胡桃"]
print(shuju)

#字典的嵌套
#字典的key和value可以是任意数据类型(key不可以为字典)
my_dict1 = {
    "胡桃":{
        1:"春天的暖阳",
        2:"夏天的清凉"
    },"琪亚娜":{
        3:"冬天的雪人",
        4:"深夜的篝火"
    },"昔涟":{
        5:"晚间的饭香",
        4:"秋日的麦穗"
    }
}
shuju1 = my_dict1["胡桃"][1]
print(my_dict1)
print(shuju1)

#字典的常用操作
my_dict5 = {0:" ",1:"胡桃",2:"琪亚娜"}

#新增元素 字典[key] = value,结果:字典被修改，新增元素
my_dict5[3] = "昔涟"
print(my_dict5)

#更新元素 字典[key] = value,结果字典被修改,key原不存在就增加，存在就更新
my_dict5[0] = "爱莉希雅"
print(my_dict5)

#元素删除 字典pop(key) 字典被修改
my_dict5[4] = "[]"
print(my_dict5)
score = my_dict5.pop(4) #将4号元素取出
print(score)
print(my_dict5)

#清空元素 字典.clear()
my_dict5.clear()
print(my_dict5)

#获取全部key 字典.keys()
mm = {1:10,2:"bb",3:"v",4:"时间",5:"人类",6:27}
keys = mm.keys()
print(keys)

#字典遍历
m = {}
n = {}
for key in keys:
    if type(mm[key])==int:
        m[key] = mm[key]
    else:
        n[key] = mm[key]
print(f"在字典{mm}中\n整数字典为{m}\n非整数字典为{n}")

# 还可以用字典本身做遍历
m = {}
n = {}
for key in mm:
    if type(mm[key])==int:
        m[key] = mm[key]
    else:
        n[key] = mm[key]
print(f"2在字典{mm}中\n2整数字典为{m}\n2非整数字典为{n}")

#统计字典内的元素数量 len(字典)
p = len(mm)
print(p)