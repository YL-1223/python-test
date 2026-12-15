import re
# guize = r"^[0-9a-zA-Z]{9,10}$" #带上边界字符看整体 表示取出的这一个整体取值条件 和最少出现次数
#
# while True:
#     a = input("请输入你要填写的密码:")
#     jianca = re.findall(guize,a)
#     if jianca:
#         print(f"你设置的密码为{jianca}")
#         break
#     else:
#         print("密码不符合要求")


#邮箱案例
#只允许qq,163,gmail这三种邮箱地址
#abc.efg.daw@qq.com.cn.eu.qq.aa.cc
#abc@qq.com
r = "abc.efg.daw@qq.com.cn.eu.qq.aa.cc" #
print(r)
bb = re.findall(r'(^[\w-]+(\.[\w-]+)*@(qq|163|gmail)(\.[\w-]+)+$)',r)
#在find all中 每个括号都是一个单独的组 包括括号内的括号 返回时会把每组的值都列出来
print(bb)
