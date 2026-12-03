#a模式 文件不存在会创建文件
#文件存在 会在最后 追加写入文件


#打开文件
"""
f = open('python.txt','a')
"""
p = open("D:/文件追加.txt","a") #文件追加这个写法启动几次 在文件中就会存入几次数据 数据会重复

# 文件写入
"""
f.write('hello world')
"""
p.write('\n文件追加') #如果想要换行写入 在前面加个换行符就行

# 内容刷新
"""
f.flush()
"""
# p.flush()
p.close()



b = open('D:/文件追加.txt','r')
print(b.read())


