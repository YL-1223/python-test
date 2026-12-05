#如果一个模块有__all__列表
#当时使用from __all__ import *时 只能调用__all__列表中的元素

__all__ = ['test_A']

def test_A():
    print("test_A")
def test_B():
    print("test_B")