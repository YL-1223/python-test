# 位置参数
# 调用函数时根据函数定义的参数位置来传递参数
def weizhi(x,y,z):
    a = x + y + z
    b = "hello"
weizhi(1,2,3)
# 关键字参数
#函数调用的时候 通过"键 = 值"的形式传递参数
#更清晰更易使用 没有顺序需求
#位置参数与关键字参数混用的时候 位置参数必须在关键字参数前 但关键字参数不存在先后顺序
def guaniianzi(name,y,z):
    print(f"{name},{y},{z}")

guaniianzi(name="小宁",y=1,z=2)

# 不定长参数
# 缺省参数