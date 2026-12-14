#使用threading模块完成多线程编程
#绝大多数的编程语言都允许多线程编程
#python的多线程可以通过threading模块来实现

"""
import threading

通过threading中的Thread类构建类对象
thread_obj = threading.Thread([group[, target [, name [, args [, kwargs]]]]])
group:暂时无法使用 未来功能的预留参数
target:执行的目标任务名
args:以元组的方式给执行任务传参
kwargs:以字典的方式给执行任务传参
name:线程名 一般不用设置 相当于工号

启动线程 让线程开始工作
thread_obj.start()
"""
#多线程执行
import threading
import time

def changge(msg,a):
    while True:
        print(msg,a)
        time.sleep(1)
def tiaowu():
    while True:
        print("跳舞")
        time.sleep(1)

class A:
    def bb(self,n):
        while True:
            print(f"你好,{n}")
            time.sleep(1)

# class B:
#     def cc(self):
#         while True:
#             print("你好啊，千")
#             time.sleep(1)
aa = A()

a = threading.Thread(target=aa.bb,args=("世界",))
changge_duoxiancheng = threading.Thread(target=changge,args=("唱歌","hello")) #创建了一个线程
tiaowu_duoxiancheng = threading.Thread(target=tiaowu)
tiaowu_duoxiancheng.start() #运行该线程
changge_duoxiancheng.start()
a.start()


