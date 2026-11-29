my_list = "1胡桃真可爱 2昔涟真好看"
b = my_list[::-1]
print(b)
# 倒叙字符串 切片取出
b1 = b[::-1][8:13]
print(b1)
b2 = b[::-1][1:6]
print(b2)

#切片取出 然后倒叙
b1 = b[0:5][::-1]
print(b1)
b2 = b[7:12][::-1]
print(b2)

#split分割 replace替换 倒叙字符串
c = b.split(" ")
print(c)
c1 = c[1][::-1]
c2 = c1.replace("1","")
print(c1)
print(c2)
c3 = c[0][::-1]
print(c3)
c4 = c3.replace("2","")
print(c4)