#该段代码由亲爱的 可爱的 千小姐提供 作为该资料中的典型多线程和网络编程混合运用示例
#千小姐 是一个健忘的聪明美人哦
import socket
import threading

def handle_client(client_socket, client_address):
    """负责和一个客户端聊天的函数"""
    print(f"已连接，对象为{client_address}")
    while True:
        b = client_socket.recv(1024).decode("UTF-8")
        if b == "结束":
            break
        print(b)
        c = input("请输入你要回复的信息")
        client_socket.send(c.encode("UTF-8"))
    client_socket.close()
    print(f"客户端{client_address}已断开")

# 创建服务端
aa = socket.socket()
aa.bind(("", 11111))
aa.listen(2)  # 最多2个在排队

print("服务端启动，等待连接...")

while True:
    bb, cc = aa.accept()  # 主线程只负责接待
    # 每来一个客户端，开一个新线程去服务它
    t = threading.Thread(target=handle_client, args=(bb, cc))
    t.start()  # 启动线程，主线程立刻回去等下一个客户端