zongshu = 10000
import random
while True:

    bb = random.randint(1, 10)

    i = int(input("请输入你的工号"))
    if bb < 5:
        print(f"员工{i},你的绩效是{bb},不发工资,公司账户余额{zongshu}")

    if zongshu >= 1000:
        zongshu -= 1000
        print(f"员工{i},你的绩效是{bb},发工资,公司账户余额{zongshu}")
    else:
        print("工资发完了，下个月再来吧")
        break



# i = int(input("请输入你的工号"))
# if bb < 5:
#     print(f"员工{i},你的绩效是{bb},不发工资,公司账户余额{zongshu}")
#
# elif zongshu >= 1000:
#     zongshu -= 1000
#     print(f"员工{i},你的绩效是{bb},发工资,公司账户余额{zongshu}")
#
# print("工资发完了，下个月再来吧")
