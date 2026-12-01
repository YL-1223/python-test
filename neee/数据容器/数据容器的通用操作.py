#通用遍历
my_dict = {1:"蝴蝶",2:"月亮",3:"桃子"}
print(my_dict)
my_list = [1,"时间",3,4,5]
print(my_list)
my_tuple = (1,2,3,4,5)
print(my_tuple)
my_str = "世界好啊"
print(my_str)
my_set = {"胡桃","昔涟",1207,1112}
print(my_set)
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
print(f"字典{my_dict}转字符串{str(my_dict)}")
print(f"元组{my_tuple}转字符串{str(my_tuple)}")
print(f"字符串{my_str}转字符串{str(my_str)}")
print(f"集合{my_set}转字符串{str(my_set)}")

#给定容器转换成集合 set(容器)
print(f"列表{my_list}转集合{set(my_list)}")
print(f"字典{my_dict}转集合{set(my_dict)}") #只留下key
print(f"元组{my_tuple}转集合{set(my_tuple)}")
print(f"字符串{my_str}转集合{set(my_str)}")
print(f"集合{my_set}转集合{set(my_set)}")