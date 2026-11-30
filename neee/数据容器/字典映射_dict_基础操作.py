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

