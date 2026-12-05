def bb():
    print("我是模块my_module的功能代码")

__all__ = ["aa","cc"]
def aa():
    print("输出aa")
def cc(a,b):
    print(a + b)