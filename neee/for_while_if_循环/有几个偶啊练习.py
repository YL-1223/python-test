

c = 0
num = int(input(f"请输入一个整数"))

for i in range(1,num + 1):
    if i % 2 ==0 :
        print(i)
        c += 1

print(f"从1到你输出的数字，一共有{c}个偶数,分别是")



