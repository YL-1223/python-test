#函数的定义
"""
def 函数名(传入参数):    #传入参数和return返回值暂时可省略
    函数体
    return返回值
"""

def hutao():  #定义
    print("hi") #函数体
#调用函数
#函数名(参数)
hutao()
# 函数的传入参数
# 在函数进行计算的时候，接受外部(调用时)提供的数据
def add():
    a1 = 1 + 2
    print(a1)
add()
# 功能单调
# 改进
# x y 形式参数，表明函数要申明使用两个参数，参数之间要用逗号隔开
def add2(x, y):
    a2 = x + y
    print(f"{x} + {y} = {a2}")


# 1 2 实际参数 表示函数执行时真正使用的参数 传入时 按顺序传入 用逗号隔开
add2(1, 2)


# 传入参数的数量是不受限制的 可以零个 也可以n个
# 但是一旦在形式参数里写了就必须要用
def add2(x, y, z):
    a2 = x + y + z
    print(f"{x} + {y} + {z}= {a2}")

add2(1, 2, 3)


def yanzheng(bb):
    #for 会把数字拆开，每个被拆开的个体都会重新走一遍全新的循环
    bb = int(bb)
    ten_i = bb // 10
    unit_i = bb % 10
    new_b = ""
    bbb = ""
    if ten_i == 3:
        b = 0
        new_b += str(b)
        if unit_i <= 7:
            b = 0
            new_b += str(b)
            bbb = "正常"

        else:
            b = 1
            new_b += str(b)
            bbb = "异常"

    # elif ten_i == 4:
    else:
        b = 1
        new_b += str(b)
        if unit_i == 0:
            b = 0
            new_b += str(b)
            bbb = "警告"

        else:
            b = 1
            new_b += str(b)
            bbb = "严重警告"
    print(f"第{t}位.\n你的核酸码是{new_b}，体温{bb},{bbb}")  # \n 换行符 类似print()
t = 1
import random
while t <= 10:
    bb = random.randint(35, 45)

    bb = str(bb)
    yanzheng(bb)
    t += 1



