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


#装饰器的语法糖写法 注:上面那个一般写法是用来理解的 实际用那就真纯装饰
#下面才是真好玩有趣的写法

def bblb(a):
    def bbb():
        print("颤抖吧凡人，嘎嘎嘎嘎嘎嘎嘎嘎嘎嘎")
        a()
        print("呱呱呱呱呱呱，咕咕嘎嘎")
    return bbb

@bblb #注意这里 语法糖 @一下装饰 将sleep作为参数传入bblb中 赋值给a
def sleep():
    import random
    import time
    print("手舞足蹈")
    time.sleep(random.randint(1,5))

sleep()