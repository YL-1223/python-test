# while循环基础使用
#要素 条件和操作
#条件 布尔类型

# i = 0 #初始值
# while i < 100: #条件 条件要是布尔类型
#     print("胡桃，我喜欢你") #操作
#     i += 1 #操作
import random

num = random.randint(1, 10)

guess_num = int(input("请输入你要猜测的数字"))

if guess_num == num:
        print("恭喜，第一次就猜对了")
else:
    i = 1
    while i < 9:
        if guess_num == num:
            print(f"恭喜你，第{i}猜对了")
            break
        else:

            if guess_num > num:
                print("你猜的数字大了")
            elif guess_num < num:
                print("你猜的数字小了")
            guess_num = int(input(f"第{i + 1}次机会，请再次输入你要猜测的数字"))
            i += 1
    else:
        print("很遗憾，你没有猜对")






