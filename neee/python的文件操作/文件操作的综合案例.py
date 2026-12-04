#文件备份操作
from traceback import print_tb

#读取文件
#将文件写出到bill.txt.bak文件作为备份
#同时 将文件内标记为测试的数据行丢弃

# wenjian1 = open("D:/文件操作的综合案例.txt","r",encoding="UTF-8")
# #这里如果用read()读一遍 那么指针到末尾 下面for遍历时为空
#
# with open("D:/bill.txt.bak","w",encoding="utf-8") as wenjian2:
#     for line in wenjian1:
#         if line.count("测试") == 0:
#             wenjian2.write(line)
# with open("D:/bill.txt.bak", "r", encoding="UTF-8") as wenjian2:
#     print(f"被写入wenjian2的元素有{wenjian2.read()}")

#方法二
#用for 开始跳出
fr = open("D:/文件操作的综合案例.txt","r",encoding="UTF-8")
fw = open("D:/bill.txt.bak","w",encoding="UTF-8")

for b in fr:
    strip = b.strip()
    if strip.split(",")[-1] == " 测试":
        continue
    fw.write(strip)
    fw.write("\n")

fr.close()
fw.close()