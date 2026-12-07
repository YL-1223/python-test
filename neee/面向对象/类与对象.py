#现实世界中的事物 都可以分为属性和行为
"""
实用程序中的类可以描述现实世界
类只是程序中的生产图纸 需要基于图纸生产实体(对象) 才能正常工作 这种套路为面向对象编程
属性是对象的描述 方法是对象的动作
"""
class de():
    name = None
    jiage = None
    def dd(self):
        import winsound
        import time
        print("五秒后开始响铃  ")
        time.sleep(5)
        winsound.Beep(5000,5000)

i = de()
i.name = "闹钟"
i.jiage = 18.8
print("运行")

i.dd()