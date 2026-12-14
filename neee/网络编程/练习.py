import socket

ab = socket.socket()

ab.bind(("",1223))

ab.listen(2)

cc,bb = ab.accept()
print(f"连接到客户端{bb}")



while True:
    d = cc.recv(1024).decode()
    if d == "":
        break
    print(d)

    f = input("请输入回复的消息")
    if f == "":
        break
    g = cc.send(f.encode())

cc.close()
ab.close()