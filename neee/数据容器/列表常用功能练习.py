#列表 记录学生年龄
age = [21,20,23,22,21,21,20,19,24]
#定义列表 并用变量接收它
print(age)
print(type(age))
#追加数字 31 在列表末尾
age.append(31)
print(age)
#追加新列表 extend
age.extend([1,1,2])
print(age)
#取出第一个元素 pop(真取出) age[](取出单列表里面还有)
b = age[0]
print(age)
print(b)
#统计有的多少个元素 len()
a = len(age)
print(a)
#取出最后一个元素n - 1 或者从-1算起  pop
c = age.pop(-1)
print(age)
print(c)
#查找元素 31 index
d = age.index(31)
print(d)