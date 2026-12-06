"""
str_util.py
函数 str_reverse(s),接收传入字符串 将字符串反转返回
函数 substr(s,x,y) 按照下标x和y 对字符串进行切片
"""
def str_reverse(s):
    print(f"字符串{s}反转后为{s[::-1]}")

def substr(s,x = 0,y = None):
    if y is None:
        y = len(s)
    print(f"字符串切片为{s[x:y]}")

if __name__ == "__main__":
    print(str_reverse("hello world"))
    print(substr("hello",0,5))
