"""
在包内提供两个模块
str_util.py
函数 str_reverse(s),接收传入字符串 将字符串反转返回
函数 substr(s,x,y) 按照下标x和y 对字符串进行切片
file_util.py
函数 print_file(file_name) 接收文件的路径 打印文件的全部内容
如果文件不存在则捕获异常 输出提示信息 通过finally关闭文件
函数 append_to(file_name,data)) 接受文件路径以及传入数据 将数据追加写入到文件中
"""

from my_utils import file_util
from my_utils import str_util
import time


file_util.print_file("D:/hello.txt")
time.sleep(2)
str_util.str_reverse("hello world")
str_util.substr("hello world",0,2)
