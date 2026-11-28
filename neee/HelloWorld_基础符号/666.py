#股价计算
""""
name:公司名
price:公司股价
code:股票代码
facto:股票每日增长系数，浮点数类型，比如1.2
days增长天数"""

name = "第四时代"
price = 12*10**3
code = "007153"
facto = 1.2
days = 7

print(f"公司名称：{name},股票代码:{code},公司股价:{price},")
t = "每日增长系数是%.1f，经过%d的增长，股价达到了%.2f" % (facto,days,(price*facto**days))
print(t)

print("----------------数据输入input()")
name = input("请输入您的名字")
type = input("请输入您的等级")
print("您的名字是%s，您的等级是%s" % (name,type))