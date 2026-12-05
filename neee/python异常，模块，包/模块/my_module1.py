#这是一个模块
#在此模块中定义功能
def ttt(a,b):
    print(a - b)
    print("my_module1重名的功能使用成功")

def t1(x,y):
    print(x / y)
#因为main包裹 所以下面的测试代码只会在此文件为main文件时执行
if __name__ == "__main__":
    t1(1,2)