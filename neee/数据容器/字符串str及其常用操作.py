#字符串是字符的容器
#字符串支持下标
name = "System.out.plintln{}"
print(name[0])
#字符串是不可修改的数据容器


# 字符串的常用方法
#查找 index()
b = name.index("out")
print(f"在字符串{name}中找out,其起始下标是{b}")

#字符串的替换
#字符串.replace(字符串1，字符串2) 作用为把字符串1替换为字符串2
#不是修改字符串，而是得到一个新的字符串
new_name = name.replace("out","bbb")
print(f"修改后为{new_name}") #不是修改 填name还是输出老内容

#分割
#字符串.split(分隔符字符串)
# 功能按照指定的分隔符字符串，将字符串划分为多个字符串，并存入列表中
#字符串本身不变
name1 = "hello,i's ferlind in the world"
new_name = name1.split(" ") #拆分后赋值给列表new_name
print(f"原{name1}是{type(name1)}\n将{name1}分割后变成{new_name},类型是{type(new_name)}")

#字符串的规整操作 去除前后空格和回车符
#字符串.strip() ()有默认值的参数
#字符串.strip(字符串) 传入字符会按单个字符拆分移除
name2 = "   1234 八八八八 咕咕嘎嘎 啊啊啊啊        "
na = name2.strip()
print(f"原本是{name2},修改后{na}")
name_strip = name2.strip().strip("1234").strip().strip("八")
print(f"原本是{name2},修改后{name_strip}")

#统计字符串中某个字符串出现的次数 count
name3 = "bb1122334455"
count = name3.count("3")
print(count)
#统计字符串长度 len
len = len(name3)
print(len)

test = "Hello world you is my imprinted people"
#字符串替换 replace
bbb = test.replace("imprinted","love")
print(bbb)
bb = test.replace(" ","|")
print(bb)
#字符串分割 split
split = test.split(" ") #分割之后储存在列表中
print(split)
#字符串删除 strip
strip = test.strip()
print(strip)
#计算字符串中特定字符有多少
b = test.count("o")
print(b)

