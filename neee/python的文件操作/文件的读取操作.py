#在内存中存放的数据在计算机关机后就会消失
#要长久保存数据 就要使用硬盘,光盘,U盘等设备
#为了便于数据和检索 引入文件概念
#操作系统以文件为单位管理磁盘中的数据
#一般来说 文件可分为文本文件 视频文件 音频文件 图像文件 可执行文件等多种类型

#文件操作
#打开,关闭,读,写

#文件操作步骤
#打开文件 open()打开函数
#可以打开一个已经存在的文件 或者创建一个新文件
"""
open(name,mode,encoding)
name 是要打开的目标文件名的字符串(可包含文件所在的具体路径)
mode 设置打开文件的模式(访问模式): 只读'r' 写入'w' 追加等'a'
encoding 编码格式(推荐使用UTF-8)

f = open('python.txt','r',encoding= "UTF-8")
#encoding的顺序不是第三位 所以不能用位置参数 用关键字参数直接肯定

此时'f'是open函数的文件对象 对象是python中一种特殊的数据类型 拥有属性和方法
可以使用对象,属性,或对象.方法对其进行访问

只读'r'
以只读方式打开文件 文件指针会放在文件开头

写入'w'
打开一个文件只用于写入 如果文件已存在则打开文件 并从头开始编辑 原有内容会被删除
如果该文件不存在 创建一个新文件

追加等'a'
打开一个文件用于追加 如果文件已存在 新的内容将会被写入到已有内容之后
如果该文件不存在 创建文件进行写入
"""
#打开文件
f = open("D:/test.txt","r",encoding="UTF-8")
#encoding不是第三位，所以UTF-8要用encoding关键字参数
print(type(f))

#读取文件 文件对象.read(num)
#num表示要从文件中读取的数据长度(单位是字节)
#如果没有传入num 那么就表示读取文件中所有的数据
print(f"文件读取内容为:{f.read(1)}") #在文档中写完内容记得按ctrl + s 保存
print(f"多次调动read，下一个read会从下一个read结尾处开始:{f.read(2)}")

#readlines()方法
#readlines可以按照行的方式把整个文件中的内容进行一次性读取
#返回一个列表 每一行数据为一个元素
#lines = f.readlines()#读取文件的全部行 将其封装到列表之中
#print(f"lines对象的类型:{type(lines)}")
#print(f"lines列表中的内容:{lines}")#文件内容为空 因为上一个read把指针挪到最后了 哪怕不同方法 指针也一样
# 这个列表中的元素会把特殊符号也取出

#readline()方法
#一次只读一行
line = f.readline()
line1 = f.readline()
line2 = f.readline()
print(f"第一行内容:{line}")
print(f"第二行内容{line1}")
print(f"第三行内容{line2}")

#for循环读取文件行
"""
for line in open("python.txt","r"):
    print(line)
#每一个line临时变量 就记录了文件的一行数据
"""
f = open("D:/test.txt","r",encoding="UTF-8")
for line in f:
    print(line)

# 读写文件

# 关闭文件
#close()方法 关闭文件对象
"""
f = open("python.txt","r")
f.close()
通过close 关闭文件对象 也就是关闭对文件的占用
如果不调用close 同时程序没有停止运行 那么这个文件将一直被python程序占用
"""
#time.sleep(30) #让程序在这里暂停30秒
print("暂停结束")
f.close()

#with open
"""
with open("python.txt","r")as f:
   f.readlines()
   
#通过在with open的语句块中进行操作
#可以在操作完成后自动关闭close文件 避免遗忘掉close方法
"""
with open("D:/test.txt","r",encoding="UTF-8") as f: #as f 一定要加
    for line in f:
        print(line)

b = open("D:/你好.txt","r",encoding="UTF-8")
print(f"在文件b中，read方法两字节为{b.read(2)}")