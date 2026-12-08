#__init__构造方法是python类的内置方法之一
#这些内置的方法 各有各自特殊的功能 被称为魔术方法

#__str__字符串方法
class Student1:
    def __init__(self,name,age):
        self.name=name
        self.age=age
stu1 = Student1("你好",12)
print(stu1)
print(str(stu1)) #这样只会输出内存地址
#而__str__可以控制类转化为字符串的行为
print("-----------------换__str__-------------------")
class Student2:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"在Student2中，name={self.name},age = {self.age}"
    def __lt__(self,other):
        return self.age<other.age #返回False或True 传入参数: other.另一个类对象 返回值为True或False
    def __le__(self,other):
        return self.age<other.age #返回False或True 传入参数: other.另一个类对象 返回值为True或False
    def __eq__(self,other):
        return self.age == other.age
#__str__字符串比较

stu2 = Student2("你好",12)
print(stu2)
print(str(stu2))

#__lt__小于大于符号比较

stu3 = Student2("世界",18)
print(stu3.age)
stu4 = Student2("你好",17)
print(stu4.age)
print(stu3 > stu4)#如果不加__lt__的话 会报错
print(stu3 < stu4)#没有__lt__不支持两个对象之间的比较

# __le__小于等于大于等于符号比较
#逻辑和lt差不多

stu3 = Student2("世界",18)
print(stu3.age)
stu4 = Student2("你好",17)
print(stu4.age)
print(stu3 >= stu4)
print(stu3 <= stu4)

# __eq__==符号比较
#也和__lt__和__le__方法差不多 不过是比较==的

stu1 = Student2("比赛",18)
print(stu1)
stu2 = Student2("项目",18)
print(stu2)
print(stu1 == stu2)#不使用__eq__功能 也可以比较== 但是是比较的内存地址


