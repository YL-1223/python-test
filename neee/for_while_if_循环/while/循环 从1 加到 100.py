sum = 0
i = 1
while i <= 100:
    sum += i
    i += 1
print(f"1~100累加的和:{sum}")


#数字循环改进
import random

num = random.randint(1, 100)

guess_num = int(input("请输入你要猜测的数字"))

if guess_num == num:
        print("恭喜，第一次就猜对了")
else:
    i = 1
    while i:
        if guess_num == num:
            print(f"恭喜你，第{i}次猜对了")
            break
        else:

            if guess_num > num:
                print("你猜的数字大了")
            elif guess_num < num:
                print("你猜的数字小了")
            guess_num = int(input(f"第{i + 1}次机会，请再次输入你要猜测的数字"))
            i += 1
    # else:
    #     print("很遗憾，你没有猜对")




