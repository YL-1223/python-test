#通用遍历
my_dict = {1:"蝴蝶",2:"月亮",3:"桃子"}
my_list = [1,"时间",3,4,5]
my_tuple = (1,2,3,4,5)
my_str = "世界好啊"
my_set = {"胡桃","昔涟",1207,1112}

#len(容器) 统计容器元素个数
len = len(my_dict)
print(len)

#max(容器) 统计容器的最大元素
#字符串和字典
max = max(my_dict)
print(max)

#min(容器) 统计容器的最小元素
min = min(my_dict)
print(min)

#容器的通用转换功能

#将所有容器转换成列表 list(容器)
print(f"列表{my_list}转列表{list(my_list)}")
print(f"字典{my_dict}转列表{list(my_dict)}") #只留下key
print(f"元组{my_tuple}转列表{list(my_tuple)}")
print(f"字符串{my_str}转列表{list(my_str)}")
print(f"集合{my_set}转列表{list(my_set)}")

#给定容器转换为元组 tuple(容器)
print(f"列表{my_list}转元组{tuple(my_list)}")
print(f"字典{my_dict}转元组{tuple(my_dict)}") #只留下key
print(f"元组{my_tuple}转元组{tuple(my_tuple)}")
print(f"字符串{my_str}转元组{tuple(my_str)}")
print(f"集合{my_set}转元组{tuple(my_set)}")

#给定容器转换为字符串 str(容器)
#在原容器外加"" 输出结果中不会显示
print(f"列表{my_list}转字符串{str(my_list)}")
print(f"字典{my_dict}转字符串{str(my_dict)}")#字符串中会保留
print(f"元组{my_tuple}转字符串{str(my_tuple)}")
print(f"字符串{my_str}转字符串{str(my_str)}")
print(f"集合{my_set}转字符串{str(my_set)}")

#给定容器转换成集合 set(容器)
print(f"列表{my_list}转集合{set(my_list)}")
print(f"字典{my_dict}转集合{set(my_dict)}") #只留下key
print(f"元组{my_tuple}转集合{set(my_tuple)}")
print(f"字符串{my_str}转集合{set(my_str)}")
print(f"集合{my_set}转集合{set(my_set)}")

#容器通用排序功能
#将给定容器进行排序 sorted(容器,[reversed=True])
my_dict = {1:"蝴蝶",2:"月亮",3:"桃子"}
my_list = [1,"时间",3,4,5]
my_tuple = (3,2,4,5,1)
my_str = "世界好啊"
my_set = {"胡桃","昔涟",1207,1112}

# print(f"列表{my_list}对象的排序结果:{sorted(my_list)}")
# print(f"字典{my_dict}对象的排序结果:{sorted(my_dict)}") #要纯数据 如果字面量和数字混杂 那排不了序
print(f"元组{my_tuple}对象的排序结果:{sorted(my_tuple)}")
print(f"元组{my_tuple}对象的反向排序结果:{sorted(my_tuple,reverse=True)}")
# print(f"字面量{my_str}对象的排序结果:{sorted(my_str)}")
# print(f"集合{my_set}对象的排序结果:{sorted(my_set)}")