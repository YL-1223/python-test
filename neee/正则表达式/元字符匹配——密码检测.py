import re
guize = r"^[0-9a-zA-Z]{9,10}$" #带上边界字符看整体

while True:
    a = input("请输入你要填写的密码:")
    jianca = re.findall(guize,a)
    if jianca:
        print(f"你设置的密码为{a}")
        break
    else:
        print("密码不符合要求")
