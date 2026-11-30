"""
通过for循环 对所有级别为1的员工，级别上升1级 薪水加10000
妮露:科技部 工资60000 级别1
芭芭拉:市场部 工资60000 级别2
妮可:科技部 工资60000 级别3
雷电将军:科技部 工资60000 级别2
诺埃尔:市场部 工资60000 级别1
安柏:市场部 工资60000 级别1
"""

yuangongziliao_dict = {
    "妮露":{
        "级别":1,
        "工资":6000
    },"芭芭拉":{
        "级别":2,
        "工资":7000
    },"妮可":{
        "级别": 3,
        "工资": 8000
    },"雷电将军":{
        "级别": 2,
        "工资":7000
    },"诺埃尔":{
        "级别": 1,
        "工资": 6000
    },"安柏":{
        "级别": 1,
        "工资": 6000
    }
}
print(f"员工原资料{yuangongziliao_dict}")

for key in yuangongziliao_dict:
    if yuangongziliao_dict[key]["级别"] == 1:
        yuangong = yuangongziliao_dict[key]
        yuangong["级别"] = 2
        yuangong["工资"] += 1000
        yuangongziliao_dict[key] = yuangong
        print(f"员工{key}现资料为{yuangongziliao_dict[key]}")

