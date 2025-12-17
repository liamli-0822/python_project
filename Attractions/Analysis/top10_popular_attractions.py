# -*- coding: utf-8 -*-
import pandas as pd
from pyecharts.charts import Bar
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

# 过滤掉 star 为 0 或 00 的数据
df = df[~df['star'].isin([0, '00'])]

# 1. 热门景点Top10
# 根据 city 字段进行分组，计算每个城市的景点数量，并按降序排列
city_counts = df['city'].value_counts().sort_values(ascending=True).head(10)

# 创建柱状图
bar = Bar()

# 添加数据
bar.add_xaxis(city_counts.index.tolist())  # x轴：城市名称
bar.add_yaxis("景点数量", city_counts.values.tolist())  # y轴：景点数量

# 设置全局配置
bar.set_global_opts(
    title_opts=opts.TitleOpts(title="热门景点Top10"),
    xaxis_opts=opts.AxisOpts(name="景点数量"),
    yaxis_opts=opts.AxisOpts(name="城市名称"),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 反转坐标轴，使柱状图横向显示
bar.reversal_axis()

# 渲染图表到HTML文件
bar.render(f'{output_puth}/热门景点Top10.html')

print(f"图表已生成并保存到 {output_puth}/热门景点Top10.html")
