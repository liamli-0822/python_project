# -*- coding: utf-8 -*-
import pandas as pd
from pyecharts.charts import Map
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

# 2. 景点分布
# 根据 city 字段进行分组，计算每个城市的景点数量
city_counts = df['city'].value_counts().reset_index()
city_counts.columns = ['city', 'count']

# 将城市名称转换为列表，景点数量转换为列表
city_list = [city_ + "市" for city_ in city_counts['city'].tolist()]
count_list = city_counts['count'].tolist()

map_chart = Map(init_opts=opts.InitOpts(width="1200px", height="800px"))  # 设置画布宽度和高度
# 添加数据
map_chart.add(
    series_name="景点数量",
    data_pair=[list(z) for z in zip(city_list, count_list)],
    maptype=province,  # 指定地图类型为
    # is_selected=True,
    is_roam=True,  # 允许地图缩放和拖动
)

# 设置全局配置
map_chart.set_global_opts(
    title_opts=opts.TitleOpts(title="景点分布热力图"),
    visualmap_opts=opts.VisualMapOpts(
        is_piecewise=True,  # 使用分段式视觉映射
        pieces=[
            {"min": 0, "max": 9, "label": "0-9",                "color": "#B3D8E3"},
            {"min": 10, "max": 19, "label": "10-19",            "color": "#C6B3DB"},
            {"min": 20, "max": 49, "label": "20-49",            "color": "#8CCBE5"},
            {"min": 50, "max": 99, "label": "50-99",            "color": "#A3D6E4"},
            {"min": 100, "label": "100+", "color": "#E5C89E"},
        ],
    ),
    toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
)

# 渲染图表到HTML文件
map_chart.render(f'{output_puth}/景点分布热力图.html')

print(f"地图热力图已生成并保存到 {output_puth}/景点分布热力图.html")
