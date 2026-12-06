#该模块帮助做出数据可视化图

from pyecharts.charts import Line

#得到折线图对象
line =Line()

#x轴数据
line.add_xaxis(["中国","美国","英国"])

#y轴数据
line.add_yaxis("GDP",[10,20,30])

#生成图表
line.render()

