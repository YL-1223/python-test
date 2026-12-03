#打开文件
"""
f = oepen('python.txt','w')
print(f)
"""
p = open("D:/文件写入.txt ","w") #当文件不存在 写入会创建文件

# 文件写入
#直接调用write 内容并未真正写入文件 而是会积攒在程序中 称为缓冲区
"""
f.writ('hello world')
"""
p.write('hello world')

# 内容刷新
#当调用flush的时候 内容会真正写入文件
#这样是为了避免频繁操作硬盘 导致效率下降 一次写满磁盘
"""
f.flush()
"""
p.flush()
# import time 用import调用time包
# time.sleep(10) 表示程序睡眠10秒
# print("睡眠结束")
p.close() #如果不调用flush 直接调用close 文件也会写入内容

f = open("D:/文件写入.txt","w")
f.write('胡桃') #当文件已经存在的时候 新的写入会覆盖旧写入
f.close()