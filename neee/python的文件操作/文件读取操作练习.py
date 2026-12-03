#在D盘创立了一个文件 "文件读取.txt"
"""
hello world
计算机
人工智能时代
ros2操作
具身智能
"""
# 通过文件读取操作 读取此文件 统计能字出现次数

bb = open("D:/文件读取操作练习.txt","r",encoding="UTF-8")
readlines = bb.readlines()
bb.close()
print(readlines)
# 统计列表中某一元素的数量 列表.count
# readlines.count("能")
print(f"在文件'文件读取操作练习.txt'中，提取内容{readlines}存入readlines列表")
b = 0
for line in readlines:
    b += line.count("能")
print(f"在列表readlines中，'能'字有{b}个")

#方法二
hh = open("D:/文件读取操作练习.txt","r",encoding="UTF-8")
#在read方法中 读取出的内容为字符串 可以直接用count统计
print(f"在列表readlines中，'能'字有{hh.read().count("能")}个")
hh.close()
