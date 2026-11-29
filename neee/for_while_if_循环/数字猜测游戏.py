import random

num = random.randint(1, 10)

guess_num = int(input("请输入你要猜测的数字"))

if guess_num == num:
    print("恭喜，第一次就猜对了")
else:
    if guess_num > num:
        print("你猜的数字大了")
    else:
        print("你才的数字小了")

    guess_num = int(input("请再次输入你要猜测的数字"))

    if guess_num == num:
        print("恭喜，第二次猜对了")
    else:
        if guess_num > num:
            print("你猜的数字大了")
        else:
            print("你才的数字小了")

        guess_num = int(input("请再次输入你要猜测的数字"))

        if guess_num == num:
            print("恭喜，第三次猜对了")
        else:
            if guess_num > num:
                print("你猜的数字大了")
            else:
                print("你才的数字小了")
            print(f"第三次机会用完了，你没有才对，正确答案是{num}")
