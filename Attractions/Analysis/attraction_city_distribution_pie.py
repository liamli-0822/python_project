# -*- coding: utf-8 -*-
import pandas as pd
from pyecharts.charts import Pie
from pyecharts import options as opts
import os

import sys

# sys.argv[0] 是脚本名称，真正的参数从 sys.argv[1] 开始
if len(sys.argv) > 1:
    print("接收到的参数:")
    for i, arg in enumerate(sys.argv[1:], 1):
        print(f"参数 {i}: {arg}")
else:
    print("没有接收到任何参数")
    sys.exit()

province = sys.argv[1].replace("省", "")

# 读取数据，使用 GBK 编码
file_path = (fr'../Data/{sys.argv[1]}/tourist_.csv')
output_puth = fr"./Visualization/"

df = pd.read_csv(file_path, encoding="gbk")

# 按城市分组，计算每个城市的景点数量
city_counts = df['city'].value_counts().reset_index()
city_counts.columns = ['city', 'count']

# 将数据转换为扇形图需要的格式
data = city_counts.values.tolist()

# 创建扇形图
pie = Pie(init_opts=opts.InitOpts(width="1200px", height="800px"))

# 添加数据
pie.add(
    series_name="城市分布",
    data_pair=data,
    radius="55%",  # 设置半径
    center=["50%", "60%"],  # 设置中心位置
)

# 设置全局配置
pie.set_global_opts(
    title_opts=opts.TitleOpts(title="景点城市分布占比扇形图"),
    legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_left="2%"),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 设置系列配置
pie.set_series_opts(
    label_opts=opts.LabelOpts(formatter="{b}: {c}"),  # 显示标签格式为“城市: 数量”

)

# 渲染图表到HTML文件
pie.render(f'{output_puth}/城市分布占比扇形图.html')

print(f"扇形图已生成并保存到 {output_puth}/城市分布占比扇形图.html")
