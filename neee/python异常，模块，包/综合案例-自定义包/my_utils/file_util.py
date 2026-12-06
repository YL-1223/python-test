"""
file_util.py
函数 print_file(file_name) 接收文件的路径 打印文件的全部内容
如果文件不存在则捕获异常 输出提示信息 通过finally关闭文件
函数 append_to(file_name,data)) 接受文件路径以及传入数据 将数据追加写入到文件中
"""
def print_file(file_name):
    try:
        print("测试0")
        with open(file_name,"r",encoding="UTF-8") as f:
            print(f"文件路径{f}")
    except Exception as e:
        print("测试1")
        print("文件不存在")
        while True:
            try:
                xuanze = int(input("如果要创建该文件按1，结束按2"))
                if xuanze == 1:
                    with open(file_name, "w", encoding="UTF-8") as f:
                        ff = input(f"现创建文件{file_name},文件路径{f}\n请输入你要写入的内容")
                        f.write(ff)
                        break
                elif xuanze == 2:
                    break
            except Exception as e:
                print("测试2")
                print(f"{e}异常,你输入的不是数字")
    try:
        with open(file_name, "r", encoding="UTF-8") as f:
            bb = input(f"文件{file_name}存在，需要打开请按1，不需要就随便按")
            if int(bb) == 1:
                print(f.read())
            else:
                print("好的，进程已结束")
    except:
        print("好的，进程已结束")
if __name__ == "__main__":
    print_file(file_name = "D:/N.txt")

#函数 append_to(file_name,data)) 接受文件路径以及传入数据 将数据追加写入到文件中
def append_to(file_name,data):
        with open(file_name,"a",encoding="UTF-8") as f:
            f.write(data + "\n")


