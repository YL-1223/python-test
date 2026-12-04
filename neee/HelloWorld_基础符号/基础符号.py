print("Hello World");print("胡桃");print("琪亚娜");print("昔涟")
# 字面量 直接书写的固定值(数据)
# 数字类型 布尔(数字类型，表示真（true 1)或假(false 0)) 字符串(加"") 空值(none) 数据容器(列表/元组/集合/字典)
print(100) #int 整数类型
print(12.7) #float 浮点数类型
print(True) #bool 布尔类型
print(False) #bool 布尔类型
print("--------------")
print(None) #None Type 空值

print("--------------")
# 验证数据类型 type
n = 12
n_type = type(n)
print(n)
print("n的数据类型",n_type)

# 数据类型转换
# 数据类型在特定场景可以互相转换
#从文件读取的数字，默认是字符串，需要转换成数字类型
# print()结果语句默认是字符串
# int(x) 将x转换成整数类型
# float(x)将x转换成浮点数类型
int_str = str(11)#数字类型转字符串
print(type(int_str),int_str)
#浮点数转换成字符串
float_str = str(11.23)
print(type(float_str),float_str)
#将字符串转换为整数
str_int = int("11")
print(type(str_int),str_int)
# 将字符串转换为一个浮点数
str_float = float("12.7")
print(type(str_float),str_float)
# 字符串不能随便转换成数字类型，要数字才行，但其他可以自由转字符串

# 整数转浮点数
int_float = float(12)
print(type(int_float),int_float)
# 浮点数转整数
float_int = int(12.7)
print(type(float_int),float_int)#会丢失精度
print("------------------------")

#标识符 用户给变量，类，方法等命名
#规则 命名支持英文，中文，数字，下划线(_) 不能以数字开头 大小写在识别中是不一样的
andy = "胡桃"
print(andy)#标识符是andy
#命名规范 能让人看懂，不瞎搞，尽量简单就行，多个单词要(_)隔开
print("-----------------")

#运算符
# 算术运算符
#加(+) 减(-) 乘(*) 除(/) 取整数(//) 取余(%) 指数(**)

print("1+1=",1 + 1)
print("2-1=",2 - 1)
print("2*2=",2 * 2)
print("1/2=",1 / 2)
print("11//2=",11 // 2)
print("9%2=",9 % 2)
print("2**3=",2 ** 3)

# 赋值运算符
#=，复合赋值运算符 将变量本身进行运算，再将结果赋值给变量本身
num = 1 + 2 * 3
nm = 1
nm += 1 # nm = nm + 1 = 1 + 1
print("nm += 1:",nm)

nm -= 1 # nm = nm - 1
print("nm -= 1:",nm)

nm /= 2 # nm = nm / 2
print("nm /= 2:",nm)

nm = 9
nm //= 2 # nm = nm // 2
print("nm //= 2:",nm)

nm = 3
nm %= 2 # nm = nm % 2
print("nm %= 2:",nm)

# nm = 1
nm *= 4 # nm = nm * 4
print("nm *= 4:",nm)

nm **= 2 # nm = nm ** 2
print("nm **= 2:",nm)
print("----------------------")

#字符串扩展

#字符串的三种定义方式
#单引号'胡桃' 双引号"胡桃" 三引号"""胡桃"""
#三引号 不用变量接收就是字符串 接收了就是多行注释
name = '胡桃';print(type(name))
name = "胡桃"
name = """
胡桃
琪亚娜
昔涟"""#三引号支持换行

"""烧肉饭老板跑路去深圳了
肉夹馍
饺子"""#多行注释

#引号嵌套
name = '"胡桃"';print(type(name))  #字符串为"胡桃"，被''包裹
name = "'胡桃'";print(type(name))
#转义字符 \ 解除引号效用
name = "\"胡桃\"";print(type(name))#转义字符\只对它后面的一位生效

#拼接字符串
#一般用于字面量和变量 或变量和变量的连接
print("胡桃" + "琪亚娜")
name = "胡桃"
address = "往生堂"
tal = 18888888888
# 加号只能用于字符串本身拼接
print("名字:" + name , "地址:" + address , "联系方式:",tal)

#字符串格式化
#占位拼接 %s %表示占位 s表示变量放入占位地方，并把变量转换为字符串
class_name = 127
avg_salay = 1113
#多个变量占位，变量要用括号括起来，并且顺循序不能乱
m = ("琪亚娜生日: %s,昔涟生日:%s" % (class_name,avg_salay))
print(m);print(type(m))

"""格式符号 
%s(将内容转换成字符串) 
%d(将内容转换成整数) 
%f(将内容转换成浮点数)"""#就是 % + 数据类型首字母

name = "胡桃";birthday = 715;UID = 245261337
Ylqf = "角色名：%s,角色生日：%d,uid:%f" % (name,birthday,UID)
print(Ylqf);print(type(Ylqf))
#字符串格式化进度控制
#辅助符号便于理解"m.n"，%m.n
#"m"控制宽度，要求是数字，设置宽度小于数字本身，不生效
#"n"控制小数点精度，要求是数字，会进行小数的四舍五入
num1 = 11
num2 = 11.345
print("数字11宽度限制5，结果是：%5d" % num1)
print("数字11宽度限制1，结果是：%1d" % num2)#设置宽度小于数字本身，不生效
print("数字11.345宽度限制7，小数精度3，结果是：%7.3f" % num2)
print("数字11.345不限制，小数精度2，结果是：%.2f" % num2)#会进行小数的四舍五入

#快速字符串格式化
#在字符串前面加f  格式 f"内容{变量}"
name = "胡桃"
birthday = 715
stature = 152
#这种方法不限制类型，不限制精度，是什么就输出什么
print(f"{name},生日:{birthday}，身高:{stature}")

#对表达式格式化
#表达式：一条具有明确执行结果的代码语句 如name = 1+1,1+1就是表达式
name = "琪亚娜"
print("名字:%s,生日:%d,身高:%.1f" % (name,1207,160.0))
print("字面量在type语句中的类型:%s" % type('字面量'))
print("算数1+2=%d" % (1+2))
print(f"昔涟生日:{1113},粉色哺乳动物，风堇，遐蝶，琪亚娜生日{1207}，爱莉希雅体重{60}")
print(f"{12**3+2*3-16/2//3%4}")
print("-----------------")

#数据输入
#数据输入型语句 input语句
#数据输出型语句 print语句
#格式 input() 可以input(提示词，这样就不用写print输出提示)
name = input("请告诉我你是谁?")
print("我知道了，你是%s" % name)
#输入数字类型
num =input("请告诉我你的生日数字")
num = int(num)#再没类型转换的时候，input()默认输出转换为字符串类型
print("你的生日数字类型是%s" % type(num))

#判断句

#布尔类型和比较运算符
#表示真和假
#布尔(bool)表示真假
#本质 Ture(1) 真  False(0) 假
"""
不仅可以自行定义，同时也可以通过计算来得出
也就是使用比较运算符进行比较运算
"""
#格式 变量名称 = 布尔类型字面量

#比较运算符和比较运算
result = 10 > 5
print(f"10 > 5 的结果是:{result},类型是:{type(result)}")


#比较运算符
"""
==(判断是否相等，满足为ture,不满足为false.),
!=(和==相反),
>（是否大于右边）,<（是否小于右边）,
>=（大于等于），<=（小于等于）
"""

#定义变量储存布尔类型数据
bool_1 = True
bool_2 = False
print(f"bool_1的内容是{bool_1}，它的类型是{type(bool_1)}")

#比较运算
num1 = 10
num2 = 10
num3 = 12
num4 = 13

print(f"10 == 10的结果是{num1 == num2}")
print(f"10 != 10的结果是{num1 != num2}")
print(f"12 < 10的结果是{num3 < num2}")
print(f"13 > 12的结果是{num4 > num3}")
print(f"13 >= 12的结果是{num4 >= num3}")
print(f"13 <= 12的结果是{num4 <= num3}")

print("--------------------判断语句")
