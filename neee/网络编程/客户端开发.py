#客户端开发
"""
1 创建socket对象
import socket
socket_client = socket.soket()

2 链接到服务端
socket_client.connect((host,port))

3 发送消息
while True:   可以通过无限循环来确保持续的发送消息给服务端
    send_msg = input("请输入要要发送的消磁")
    if send_msg == 'exit':
        通过特殊标记来确保可以退出无限循环
        break
    socket_client.send(send_msg.encode('UTF-8')) 消息需要编码为字节数组(UTF-8编码)

4 接受返回消息
while True:
    send_msg = input('请输入要发送的消息').encode('UTF-8')
    socket_client.send(send_msg)

    recv_data = socket_client.recv(1024)
    recv方法是阻塞方法 既不接收到返回就卡在这
    print('服务端回复消息为'，recv_data.decode('UTF-8')) 接受的消息需要通过UTF-8解码为字符串
5 关闭连接
socket_client.close() 最后通过close关闭连接
"""

import socket

bb = socket.socket()

bb.connect(("127.0.0.1",8888)) #客户端一直使用bb对象
# 127.0.0.1是服务端所在的楼(不可自定义) 8888是服务端的门牌号(可自定义)

# #发送消息
# bb.send("你好".encode("UTF-8"))
#
# #接受返回的消息
# ff = bb.recv(1024)
# print("服务端回复的消息是",ff.decode("UTF-8"))
#
# #关闭连接
# bb.close()

while True:
    nn = input("请输入你要发送的消息")
    if nn == 'bye':
        break
    elif nn != nn:
        break
    bb.send(nn.encode("UTF-8")) #发送消息
    ff = bb.recv(1024) #接收返回的消息
    print("服务端回复消息为",ff.decode("UTF-8"))
bb.close()