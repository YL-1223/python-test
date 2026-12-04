#世界上没有完美的程序
#异常处理 在力所能及的范围内 对可能出现的bug 进行提前准备 提前处理

"""
BUG分为两种形式
整个程序因为一个bug直接停止运行
对bug进行提醒 整个程序继续运行  这个需要捕获异常

捕获异常的作用
提前假设某处会出现异常 做好提前准备 当真的出现异常时 可以有后续手段
"""

print("---------------------捕获异常-----------------------")
"""
基本语法
try:
    可能发生错误的代码
except:
    如果出现异常执行的代码
"""

#通过open打开一个不存在的文件
try:
    f = open("D:/test2.txt","r")
except:
    print("出现异常了，因为文件不存在，我将用'w'模式打开文件")
    f = open("D:/test2.txt","w")

print("---------------------捕获指定异常-----------------------")
"""
捕获指定异常
try:
    print(name)
except NameError as e: #NameError是异常类型 e是异常对象
    print("name 出现变量未定义异常")
"""
#捕获指定异常
try:
    print(name)
except NameError as e:
    print(e)
    print("出现变量未定义异常")

print("---------------------捕获多个异常-----------------------")
#捕获多个异常
#当捕获多个异常 可以把要捕获的异常类型的名字 放到except后 并使用元组的方式进行书写
"""
try:
    print(1/0)
except (NameError,ZeroDivisionError) as e:
    print("ZeroDivisionError错误...")
"""
try:
    1/0
except (NameError,ZeroDivisionError) as e:
    print(f"出现了{e}异常") #如果未正确设置捕获异常类型 那将无法捕获异常

print("------------------------捕获所有异常----------------------------")
#捕获所有异常
"""
基础语法

还有
try:

except Exception as e: # Exception也表示捕获所有异常

"""
try:
    print(1/0)
except Exception as e:
    print(f"捕获异常{e}")

print("--------------------异常else--------------------------")
#else表示的是如果没有异常要执行的代码
"""
try:
    print(1)
except Exception as e:
    print("异常")
else:
    print("没有异常时执行")
"""
try:
    print(1)
except Exception as e:
    print("异常")
else:
    print("没有异常时执行")

print("--------------------异常的finally--------------------------")
#finally表示无论是否异常都要执行的代码
#比如关闭文件
"""
try:
    f = open("D:/t.txt","r")
    print(f.read()))
except Exception as e:
    print("异常")
    f = open("D:/t.txt","w")
else:
    print("没有异常时执行")
finally:
    f.close()
    
"""
fw = None
try:
    f = open("D:/胡桃.txt","r")
except Exception as e:
    print("异常",e)
    fw = open("D:/胡桃.txt","w")
else:
    f = open("D:/胡桃.txt","a")
    f.write("胡桃")
    print("无异常")
finally:
    if fw is not None:
        fw.close()
    f.close()
print("-------with进阶--------")
try:
    with open("D:/琪亚娜.txt","r") as f:
        print(f.read())
except:
    with open("D:/琪亚娜.txt","w") as f:
        f.write("打开琪亚娜文件")
else:
    with open("D:/胡桃.txt","r") as f:
        print(f.read())
finally:
    with open("D:/琪亚娜.txt", "r") as f:
        print(f"强制输出{f.read()}")