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
socket_server.bind(host,port) 传入指定的IP和端口 让当前的对象绑定在一个IP地址和端口上 成为服务端

3 服务端开始监听绑定的端口
socket_server.listen(backlog)
#backlog为int整数 表示允许的连接数量 超出的会等待 可以不填 不填会自动设置一个合理值

4 接收客户端连接 获取连接对象
conn,address = socket_server.accept()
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
import socket
aa = socket.socket()

aa.bind(("",8888)) #要传入一个元组 (IP地址,端口的数字) 理论上来说是自定义的 但IP地址要看IP 本机就是127.0.0.1或者本机名
# 8888是端口号可自定义 bind服务端(必须) 客户端(可选) connect是客户端(必须) 服务端不用

aa.listen(2) #表示允许链接的数量

conn,address = aa.accept() #accpet()返回的是一个二元元组 就是只有两个数据的元组
#conn表示此次链接 服务端和连上的那个客户端此次对话都赋值给它 address是连接上的客户端地址赋值给它

#通过变量1，变量2 = 服务端对像.accept()的形式直接接收二元元组内的两个元素
#conn,address表示两个变量
# bb:tuple = aa.accept() 也可以这样写 bb承接一个二元元组 0号元素是此次链接 1号元素是客户端的IP地址
# conn = bb[0] 客户端和服务端的连接对象 bb端的0号元素 表示此次链接
# address = bb[1] 客户端的地址信息 bb端的1号元素 是一个元组 存的是像("127.0.0.1",客户端端口号)这样的信息
print(f"接收到客户端消息,来自{address}")

#接收客户端信息 要使用客户端和服务端的本次连接conn 而非服务端对象aa
while True:
    #recv也是阻塞方法 连接客户端后 通过recv接收客户端信息 decode解码
    b = conn.recv(1024).decode('UTF-8') #通过和客户端的本次连接对象 加recv()方法接受信息 加decode解码
    if b == 'bye':
        break
    elif b != b:
        break
    print(f"接收到发送来的数据:",b)
    # 回复消息 赋值给一个变量 该变量通过conn此次链接对像通过send方法回复
    # 该变量加encode编码传给客户端 客户端在通过怕decode解码
    cc = input("请输入你要回复的东西:")
    conn.send(cc.encode("UTF-8")) #send()需要传入的是bytes字节数组 但cc是字符串 通过encode()方法编码为bytes字节数组

#关闭连接
conn.close() #关闭和这个客户端的连接
aa.close() #关闭本次服务端连接 aa连的是服务端socket 是整个服务端的监听器 关掉就是把定义的那个8888窗口撤掉

"""
在网络中
发送方(客户端)
'你好' 通过encode()编码 变成字节 给send() 转 给网络

接受方(服务端)
网络 转 recv()传入字节 转给 decode()解码 传出 '你好'

send()是socket对象的方法 负责把字节发出
encode()是字符串方法 负责把字符串变成字节
recv()是socket对象方法 负责接收字节
decode()是字节方法 负责把字节变回字符串 

相当于socket对象是个寄信的
encode和decode是翻译的

encode是字符串(str)类的方法
decode是字节(bytes)类的方法

网络通信只传字节
"""

"""
bind 是给自己socket对象贴上门牌号 告诉对象'我是谁' 绑定本地地址 在端口上打上我可以被找到的标签
connect 拿着门牌号找别人 告诉对象'我要找谁' 连接远程地址 走到门前敲门

服务端 socket bind listen accept
客户端 socket connect 客户端可以bind 这样就是绑定出发地址 TCP还需要connect目的地

bind在listen之前 connect在客户端发起
bind客户端就是固定门牌号访问服务端 

bind 绑定的是二元元组中的零号元素IP地址(字符串) 一号元素是可自定义的在该地址中的端口号 只对于自己的地址
connect是对外出发 指从地址出发去目的地 bind了就是从固定地址connect目的地
connect()是发起三次握手的函数 在TCP客户端是必须的 TCP是面向连接的协议

让一个socket对象成为一个服务端的关键是listen (开始接收别人连接我) 再accept接待 才能连上


TCP三次握手
客户端 ----SYN---> 服务端 ('你好 我要连你')
客户端 <----SYN+ACK---- 服务端 ('收到 我也准备好了')
客户端 ----ACK----> 服务端 ('好 连接建立')
三次握手完成后 connect返回 客户端就可以send/recv
"""