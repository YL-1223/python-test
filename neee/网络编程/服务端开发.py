#Socket
"""
socket(套接字) 是进程之间一个工具 好比现实生活中的插座 所有家用电器想要工作都是基于插座进行
进程之间想要进行网络通信需要socket
Socket负责进程之间的网络数据传输 好比数据的搬运工
"""

#客户端和服务端
"""
两进程之间通过socket进行相互通信 就必须有客户端和服务端
socket服务端(被动) 等待其他进程的连接 可接受发来的消息 可以回复消息
socket客户端(主动) 主动连接服务器 可以发送消息 可以接收回复
"""

"""
socket服务端编程
1 创建socket对象
import socket
socket_server = socket.socket()
2 绑定socket_server到指定IP和地址
socket_server.bind(host,port)
3 服务端开始监听端口
socket_server.listen(backlog)
#backlog为int整数 表示允许的连接数量 超出的会等待 可以不填 不填会自动设置一个合理值
4 接收客户端连接 获取连接对象
conn.address = socket_server.accept()
print(f"接收到客户端连接 连接来自:{address}")
#accept方法是阻塞方法 如果没有连接 会卡在当前一行不向下执行代码
#accept返回的是一个二元元组 可以使用上述形式 用两个变量接收二元元组的两个元素
5 客户端连接后 通过recv方法 接收客户端发送的消息
while True:
    data = conn.recv(1024).decode('UTF-8')
    #recv方法的返回值是字节数组(Bytes) 可以通过decode使用UTF-8解码为字符串
    #recv方法的传参是buffsize 缓冲区大小 一般设置为1024即可
    if data == 'exit':
        break
    print('接收到发送来的数据:',data)
#可以通过while True无限循环来持续和客户端进行数据交互
#可以通过判定客户端发来的特殊标记 如exit 来退出无限循环
6 通过conn(客户端当次连接对象)，调用send方法可以回复消息
while True:
    data = conn.recv(1024).decode('UTF-8')
    if data == 'exit':
        break
    print('接收到发送来的数据:',data)
    conn.send('你好啊哈哈哈哈'.encode('UTF-8'))
7 conn(客户端当次连接对象)和socket_server对象调用close方法 关闭连接
"""
