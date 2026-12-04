#发工资
"""
要求:
员工编号从1到20，从编号1开始，依次发放工资
领工资时，财务判断绩效分(1 ~ 10)，如果低于5，不发工资 换下一位
如果工资发完了，结束发工资
"""


zongshu = 10000

# i = int(input("请输入你的工号"))
for i in range(1, 21):
    import random
    bb = random.randint(1, 10)

    if bb < 5:
            print(f"员工{i},你的绩效是{bb},不发工资,公司账户余额{zongshu}")
            continue
    if zongshu >= 1000:
            zongshu -= 1000
            print(f"员工{i},你的绩效是{bb},发工资,公司账户余额{zongshu}")

    else:
        print(f"当前余额为{zongshu},不足以发工资，工资发完了，下个月再来吧")
        break








