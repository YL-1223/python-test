"""
正则表达式 又称规则表达式 是使用单个字符串来描述 匹配某个句法规则的字符串
常被用来检索替换那些符合某个模式(规则)的文本

正则表达式就是使用字符串定义规则 并通过规则去验证字符串是否匹配

比如验证一个字符串是否是符合条件的电子邮箱地址 只需要配置好正则规则即可匹配任意邮箱
如果不使用正则 用if语句就太困难了
"""

#正则的三个基础方法

"""
python正则表达式 使用re模块 并基于re模块中的三个基础方法来做正则匹配
分别是 match,search,findall三个基础方法
re.match(匹配规则，被匹配字符串)
从被匹配字符串开头开始匹配 匹配成功返回匹配对象(包含匹配的信息) 匹配不成功返回空

import re
a = '你好 世界' 目标字符串
 
a1 = re.match('你好',a) 匹配规则 被匹配字符
print(a1) 输出<re.Match object; span=(0,2),match='你好'>
print(a1.span()) 调用span()方法 输出(0,2) 字符串位置 结束在元组中1号元素的下一位
print(a1.group()) 调用group()方法 输出你好 被检验的字符串

要是 a = '你好bb 世界' 目标字符串
a1 =re.match('你好',a)
print(a1) 输出None

"""
import re
a = "你好啊1 世界"
a1 = re.match("你好啊",a) #字符串是天然的列表 每个字都是一个元素
print(a1)
print(a1.span())
print(a1.group())

a2 = "1你好啊 你好啊 世界"

a3 = re.match("你好啊",a2) #在match方法中 检测是从第零号元素依次往后的 头部没对上就不继续匹配
print(a3)
# print(a3.span())
# print(a3.group())

#search
"""
search(匹配规则 被匹配字符串)
搜索整个字符串 找出匹配的 从前往后 找到第一个后 就停止 不会继续往后
s = '123456789 你好 世界 你好123456789'

b = re.search('你好',s) 只找第一个
print(b) 输出<re.Match object; span=(10,12),match='你好'>
print(b.span()) 输出(10,12) 
print(b.group()) 输出你好

要是找不到返回 None
"""
b = '123456789 你好 世界 你好123456789'
b1 = re.search("你好",b) #全局寻找 但只找一个 找到第一个就收手
print(b1)
print(b1.span())
print(b1.group())

b = '123456789 你1好 世界 你1好123456789'
b2 = re.search("你好",b) #在目标字符里或搜索选项对不上都会返回None
print(b2)
# print(b2.span())
# print(b2.group())

#find all
"""
find all(匹配规则,被匹配字符串)
匹配整个字符串 找出全部匹配项

s = '12345 你好 6789 世界 你好 你 好'

c = re.findall('你好',s) 
print(c) ['你好','你好'] 有几个就找几个 所有匹配项都整理在一个列表中输出

找不到的话 返回空list: []

"""

c = '12345 你好 6789 世界 你好 你 好'
c1 = re.findall("你好",c) #全局搜索 输出一个列表 从0号到最后一次检测一遍
print(c1)

c3 = '12345 你 好 6789 世界 你 好 你 好'
c4 = re.findall("你好",c3)  #没有匹配选项就返回None
print(c4)
