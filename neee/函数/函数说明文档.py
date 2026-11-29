#说明文档写在函数体之前
#用多行注释
# def check_age(x,y):
#     """
#     :param x:形参x的说明
#     :param y: 形参y的说明
#     :return: 返回值的说明
#     """
#     函数体
#     return 返回值

def age(x, y):
    """
    age()可以容纳两个参数
    :param x: 形参x表示相加的一个整数
    :param y: 形参y表示相加的一个整数
    :return: 返回值是两数相加的结果
    """
    r = x + y
    print(f"{x} + {y} = {r}")
    return r


age(10, 20)
# print(b)
