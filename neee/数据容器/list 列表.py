#列表的定义格式
"""
格式
#字面量
[元素1，元素2，元素3，元素4，...]
#定义变量
变量名称 = [元素1，元素2，元素3，元素4，...]
#定义空列表
变量名称 = [] 或 变量名称 = list()
"""

name = ['胡桃','琪亚娜','昔涟']
print(name)
print(type(name))
print(type(name[0]))

# 列表里面可以一次存入多个数据，且可以为不同的数据类型，支持嵌套
name2 = [5.5,6666,True,"梅花"]
print(name2)
print(type(name2))
print(type(name2[2]))
# 元素也可以是列表
name3 = [[12,'七十三',],['BB','3',True]]
print(name3)
print(type(name3))

print("-------------列表的下标索引--------------")
# 列表中的每一个元素，都有编号称为下标索引
# 下标索引 从前往后 从0往后递增 n - 1,0,1,2,3
name2 = [5.5,6666,True,"梅花"]
print(name2[2])
print(type(name2[2]))

# 反向索引 从后往前 从-1往后递减 (-1，-2，-3...)
name2 = [5.5,6666,True,"梅花"]
print(name2[2])
print(type(name2[-2]))

# 嵌套列表的下标索引
#里面的嵌套列表做一个元素来下标索引，嵌套列表里面的元素再次索引
bbb = [["你好",False],["明天见",11,True]]
print(bbb[0][0])

print("-----------------列表的常用操作（方法）和特点------------------")
# 列表方法
"""
定义 使用下标索引获取值 插入元素 删除元素 清空列表 修改元素 统计元素类型等
而列表中内置了很多方法(函数)，
"""
"""
如果将函数定义为class(类)的成员，那么函数会被称为方法
class Student
    def add():
        函数体
        
函数的使用:
num = add()
方法的使用:
student = Student()
num = student.add() #通过一个点来使用
"""
name_list = [12,"胡桃","琪亚娜"]

#查找元素的下标索引 列表.index(元素)
index = name_list.index("胡桃")
print(f"胡桃在列表的下标索引值是{index}")

# 修改特定位置（索引）的元素值 列表[下标] = 值
name_list[0] = "昔涟"
print(name_list[0])

#插入元素 列表.insert(下标，元素)
name_list.insert(1,"数学")
print(name_list)

#追加元素 列表.append(元素)
name_list.append("英语")
print(name_list)#追加元素会被放在最后

#在列表追加一批元素 列表.extend(其他数据容器)
name_list.extend([3,4,5,])
print(name_list)

#删除指定下标索引的元素 del列表[下标] 列表.pop(下标)
#pop是把元素取出并输出出去，可以被变量接收
del name_list[0]
bbb = name_list.pop(3)
print(name_list)
print(bbb)

#指定元素内容进行删除 列表.remove(元素)
name_list.remove("数学")#从前到后去搜索这个元素，把找到的第一个删除
print(name_list)

#清空列表内容 列表.clear()
name_list.clear()
print(name_list)

#统计元素在列表中的数量 列表.count(元素)
bbbb = [1,1,1,2,2,2,3,3,3]
b = bbbb.count(1)
print(b)

#统计列表中有多少个元素 len(列表)
c = len(bbbb)
print(c)
d = len(name_list)
print(d)

#列表容纳的元素上是2**63 - 1