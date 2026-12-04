#循环中断
#暂时跳过循环 continue 中断本次循环
for i in range(1,6):
    print("语句1")

    print("语句2")
    for j in range(1,6):
        continue
        print("语句3")
        break
        print("语句4")
    print("语句5")

#提前退出 break 结束所在循环
for i in range(1,6):
    print(i)
    break # 循环中断
    prnt("语句1")
print("语句2")

#break 和 continue 同样只对当前层级生效


