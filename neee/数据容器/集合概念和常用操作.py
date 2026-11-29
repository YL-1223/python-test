#集合的定义格式
#不支持元素重复 且内容无序
"""
集合字面量
{元素,元素,元素}
集合变量
变量名称 = {元素,元素,元素}
定义空集合
集合名称 = set{}
"""
my_set = {1,"胡桃","琪亚娜",1,"胡桃","琪亚娜",1,"胡桃","琪亚娜"}
my_set_set = set()
print(my_set_set)
print(f"my_set的内容为{my_set}，类型是{type(my_set)}\nmy_set_set的内容是{my_set_set}，类型是{type(my_set_set)}")

#集合的特点
#不能重复 无序 不支持下标索引
#允许修改

#集合常用方法
# 添加新元素 集合.add(元素)
my_set.add("昔涟")
my_set.add(1)
print(f"my_set的内容为{my_set}，类型是{type(my_set)}")

#移除元素 集合.remove()
my_set.remove(1)
print(my_set)

# 随机取出元素 集合.pop()
e = my_set.pop()
print(f"随机取出元素的值为{e}，类型为{type(e)}")

#清空集合 集合.clear()
my_set.clear()
print(f"清空集合后值为{my_set}类型为{type(my_set)}")

#取两个集合的差集 集合1.difference(集合2)
#取出集合1与集合2的不同之处 集合1有但集合2没有的
#得到两个新集合
set1 = {"胡桃","琪亚娜","昔涟"}
set2 = {"昔涟","琪亚娜","胡桃","爱莉希雅","雷电将军","流萤"}
set3 = set1.difference(set2)
print(f"集合set1和set2的差集为{set3}")

#消除差集 集合1.difference_update(集合2)
#在集合1的内部删除和集合2相同的元素
#集合1修改，但集合2不变
set1.difference_update(set2)
print(f"set1消除差集后的值为{set1}")
print(f"set2消除差集后的值为{set2}")

#两个集合合并 集合1,union(集合2)
#得到新的集合 集合1和集合2不变
bbb1 = {"胡桃"}
bbb2 = {"昔涟"}
bbb3 = {"琪亚娜"}
bbb4 = bbb1.union(bbb2).union(bbb3)
print(f"三集合合并结果是{bbb4}")

#统计集合中的元素
#集合是去重的，有重复元素也是统计为一个
bb = len(bbb4)
print(f"集合{bbb4}中元素的数量为{bb}")

#集合的遍历
#因为集合不支持下标索引 所以不能用while 但可以用for循环
aa = {"胡桃","琪亚娜","昔涟",1207,715,1112}
b = []
c = []
for i in aa:
    if type(i) == int:
        b.append(i)
    elif type(i) == str:
        c.append(i)
print(f"在集合aa内，为整数的元素为{b}，为字符串的元素为{c}")



