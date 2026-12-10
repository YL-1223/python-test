#装饰器 其实也是一种闭包 其功能就是在不破坏目标函数原有代码和功能的前提下 为目标函数增加新功能

#装饰器的一般写法
def outer(num1):      # 装饰:定义一个闭包函数 执行目标函数 并完成功能添加
    def inner():
        print("睡觉")
        num1()
        print("醒来")
    return inner

def sleep():
    import random
    import time
    print("睡眠中")
    time.sleep(random.randint(1,10))

fn1 = outer(sleep)
fn1()

