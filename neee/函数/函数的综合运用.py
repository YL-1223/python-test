#ATM
"""
定义一个全局变量，用来记录银行卡余额，
定义一个全局变量，用来记录客户名称，程序启动时输入
定义如下函数
查询余额函数
存款函数
取款函数
主菜单函数
要求
程序启动时要求客户输入姓名
查询余额 存款 取款后会回到主菜单
存款 取款后 都显示一下当前余额
客户选择退出或输入错误，程序会退出 否则一直运行
"""

money_z = 50000

def yue():
    global money_z
    print("-------查询余额--------")
    print(f"您当前余额是{money_z}")
    return money_z

def cunkuan(a1):
    global money_z
    print("-------存款--------")
    money_z += a1
    print(f"恭喜，您成功存入{a1}\n您当前余额{money_z}")
    return money_z

def qukuan(a2):
    global money_z
    print("-------取款--------")

    if a2 > money_z:
        print("抱歉，您当前余额不足，请重新输入")
        a2 = int(input("请输入您要取出的金额"))
        qukuan(a2)
    else:
        money_z -= a2
        print(f"恭喜，您成功取出{a2}\n当前余额{money_z}")
    return money_z

def zhucaidan():
    while True:
        print("--------主菜单-------")
        print(f"{name_k},您好，欢迎来到ATM，请选择操作")
        #\t字表符，让后面的第一个字对齐，差太多就多打几个
        #\n换行符
        print("查询余额\t[1]\n存款\t\t[2]\n取款\t\t[3]\n退出\t\t[4]\n",)
        caozuo = input("请输入您的选择:")
        if caozuo == "":
            print("抱歉，请输入数字")
            continue
        else:
            caozuo = int(caozuo)
            break
    return caozuo

name_k = input("请输入你的名字")
while True:
    if name_k == "":
        print("抱歉，姓名不能为空")
        name_k = input("请输入你的名字")
    else:

        caozuo_input = zhucaidan()
        if caozuo_input == 1:
            yue()
            continue

        elif caozuo_input == 2:
            a1 = int(input("请输入您要存入的金额"))
            cunkuan(a1)
            continue

        elif caozuo_input == 3:
            a2 = int(input("请输入您要取出的金额"))
            qukuan(a2)
            continue

        elif caozuo_input == 4:
            print("进程已结束，希望您对我们的服务满意")
            break

        else:
            print("抱歉，系统没有这个选项，请重新输入")
            continue











