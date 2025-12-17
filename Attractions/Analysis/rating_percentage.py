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

# 3. 景点评分占比
# 定义评分区间
bins = [0, 20, 40, 60, 70, 80, 90, 100]
labels = ['0-20', '20-40', '40-60', '60-70', '70-80', '80-90', '90-100']

# 将评分分组
df['star_range'] = pd.cut(df['star'], bins=bins, labels=labels, right=False)

# 计算每个区间的占比
star_counts = df['star_range'].value_counts(normalize=True).mul(100).round(2).reset_index()
star_counts.columns = ['star_range', 'percentage']

# 将数据转换为环形图需要的格式
data = star_counts.values.tolist()

# 创建环形图
pie = Pie(init_opts=opts.InitOpts(width="1200px", height="800px"))

# 添加数据
pie.add(
    series_name="评分占比",
    data_pair=data,
    radius=["40%", "75%"],  # 设置内半径和外半径，形成环形图
)

# 设置全局配置
pie.set_global_opts(
    title_opts=opts.TitleOpts(title="景点评分占比环形图"),
    legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_left="2%"),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 设置系列配置
pie.set_series_opts(
    label_opts=opts.LabelOpts(formatter="{b}: {c}%"),  # 显示标签格式为“区间: 占比%”
)

# 渲染图表到HTML文件
pie.render(f'{output_puth}/景点评分占比环形图.html')

print(f"环形图已生成并保存到 {output_puth}/景点评分占比环形图.html")
