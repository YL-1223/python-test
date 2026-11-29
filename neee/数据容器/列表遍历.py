


bb = [111,"胡桃","English",12.7]

print(f"列表总元素值是{len(bb)}")

#while 循环通用列表
#遍历，迭代:将列表中元素依次取出进行处理的行为
"""
用while循环遍历
用列表[下标]方式取出
定义一个变量表示下标，从零开始 循环控制变量i用下标索引来控制
循环条件为 下标值<列表元素值
"""
a1 = ""
def while_list():
    i = 0
    while i < len(bb):
        if type(bb[i]) == int:
            print(f"列表{i}是整数，元素为{bb[i]}")
            a = bb[i] * 2**10
            print(a)
            i += 1
            continue

        elif type(bb[i]) == str:
            print(f"列表{i}是字符串，元素为{bb[i]}")
            if bb[i] == "胡桃":
                global a1
                a1 = bb[i]
                print("胡桃真可爱")
            else:
                print("呃啊")
                if a1 == "胡桃":
                    print(f"{a1}真可爱，{bb[i]}不认识")
                else:
                    print(f"{bb[i]}不认识")
            i += 1
            continue
        else:
            print(f"列表{i}是浮点数，元素为{bb[i]}")
            i += 1
            break

bb.insert(1,"巴巴伯欸")
while_list()

#用for循环
"""
for b in bb:
    if type(b) == int:
        print(b)
"""
def for_list():

    for b in bb:
        i = bb.index(b)
        if type(b)==int:
            print(f"第{i}元素{b}是整数")
        elif type(b)==str:
            print(f"第{i}元素{b}是字符串")
        else:
            print(f"第{i}元素{b}是浮点数")
for_list()

print("----------for_list---------")
#判断列表中数字，并用偶数组成一个新的列表
shuzi = [1,2,3,4,5,6,7,8,9, 10]
def shuzi_list_for(shuzi):
    oushu = []
    jishu = []
    for b in shuzi:
        if b % 2 == 0:
            oushu.append(b)
        else:
            jishu.append(b)
    print(f"在数列{shuzi}中，偶数为{oushu}")
    print(f"在数列{shuzi}中，奇数为{jishu}")
shuzi_list_for(shuzi)

print("----------shuzi_list_while---------")
def shuzi_list_while():
    i = 0
    oushu1 = []
    jishu1 = []
    while i<len(shuzi):#注意点

        if shuzi[i] % 2 == 0:
            oushu1.append(shuzi[i])
            i += 1#注意点
            #注意点continue不用写
        else:
            jishu1.append(shuzi[i])

            i += 1
    print(f"在数列{shuzi}中，偶数为{oushu1}")
    print(f"在数列{shuzi}中，奇数为{jishu1}")
shuzi_list_while()
