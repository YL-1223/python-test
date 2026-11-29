#while 循环遍历
yuanzu = (12,23,12,12,1,2,3,"hello")

def yuanzu_tuple_while():
    i = 0
    int_tuple =[]
    while i < len(yuanzu):
        if type(yuanzu[i]) == int:
            int_tuple.append(yuanzu[i])
            if yuanzu[i] < 10:
                print(f"{yuanzu[i]}小于10")

            else:
                print(f"{yuanzu[i]}大于10")
        elif type(yuanzu[i]) == str:
            print(f"字符串{yuanzu[i]}")
        i += 1
    print(f"在元组中的整数为{int_tuple}")
yuanzu_tuple_while()

print("----------tuple_for------------ ")

def yuanzu_tuple_for():
    int_tuple =[]
    for b in yuanzu:
        if type(b) == int:
            int_tuple.append(b)
        elif type(b) == str:
            print("hello")
    print(f"在元组中整数为{int_tuple}")
yuanzu_tuple_for()