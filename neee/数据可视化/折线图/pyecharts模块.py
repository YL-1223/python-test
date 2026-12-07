#该模块帮助做出数据可视化图

from pyecharts.charts import Line
from pyecharts.options import TitleOpts, VisualMapOpts, LegendOpts, TooltipOpts, ToolboxOpts

#得到折线图对象
line =Line()

#x轴数据
line.add_xaxis(["中国","美国","英国"])

#y轴数据
line.add_yaxis("GDP",[10,20,30])

#生成图表
line.render()

#全局配置 针对我们整个图像进行配置 图像的标题 图像的图例 工具箱等等
#系列配置 针对我们具体的轴数进行配置

#全局配置可以通过set_global_opts方法来进行配置 针对那些通用的项进行设置
line.set_global_opts(
    title_opts=TitleOpts("测试",pos_left="center",pos_top="1%"),#标题
    legend_opts=LegendOpts(is_show=True),#图例
    toolbox_opts=ToolboxOpts(is_show=True), #工具箱
    visualmap_opts=VisualMapOpts(is_show=True),#视觉映射
    tooltip_opts=TooltipOpts(is_show=True), #
)