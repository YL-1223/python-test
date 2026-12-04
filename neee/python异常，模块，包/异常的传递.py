#异常的传递性
"""
当函数a01发生异常 并且没有捕获异常 一场就会传递到函数a02
当a02也没有捕获这个异常的时候 main函数会继承这个异常
"""
def a01():
    print("a01开始执行")
    print(name)
    print("a01结束执行")
def a02():
    print("a02开始执行")
    a01()
    print("a02结束执行")
def main():
    try:
        a02()
    except Exception as e:
        print(f"异常为{e}")
    finally:
        print("测试")
main()
