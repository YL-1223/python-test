#一个包包含一堆模块 而每个模块又包含很多个功能
#一个包就是一堆同类型功能的集合体
#第三方包非python官方 所以要手动安装

#安装第三方包 - pip
#打开命令提示符程序 输入 pip install 包名称

"""
科学计算 numpy包
数据分析 pandas
大数据计算 pyspark,apach-flink
图形可视化工具 matplotlib,pyecharts
人工智能 tensorflow
"""
#点击下面的python解释器 点击解释器设置 点击+号 就可以搜索安装新的包
#-i https://pypi.tuna.tsinghua.edu.cn/simple 清华源 用于网络加速
#
#装numpy
import numpy as np
print(np.__version__)