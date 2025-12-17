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

# 读取数据，使用 GBK 编码
df = pd.read_csv(file_path, encoding="gbk")

# 定义星级区间
bins = [0, 20, 40, 60, 70, 80, 90, 100]
labels = ['0-20', '20-40', '40-60', '60-70', '70-80', '80-90', '90-100']

# 将评分分组
df['star_range'] = pd.cut(df['star'], bins=bins, labels=labels, right=False)

# 按星级区间分组，计算每个区间的评分数量、评论数量、攻略数量
star_counts = df['star_range'].value_counts().sort_index().reset_index()
star_counts.columns = ['star_range', 'star_count']

comment_counts = df.groupby('star_range')['comment'].sum().reset_index()
comment_counts.columns = ['star_range', 'comment_count']

strategy_counts = df.groupby('star_range')['strategy'].sum().reset_index()
strategy_counts.columns = ['star_range', 'strategy_count']

# 创建柱状图
bar = Bar(init_opts=opts.InitOpts(width="1200px", height="800px"))

# 添加 X 轴数据
bar.add_xaxis(star_counts['star_range'].tolist())

# 添加 Y 轴数据（评分数量）
bar.add_yaxis(
    "评分数量",
    star_counts['star_count'].tolist(),
    yaxis_index=0,  # 使用第一个 Y 轴
    label_opts=opts.LabelOpts(is_show=False),  # 不显示标签
)

# 添加 Y 轴数据（评论数量）
bar.extend_axis(
    yaxis=opts.AxisOpts(
        name="评论数量",
        type_="value",
        position="right",
        axislabel_opts=opts.LabelOpts(formatter="{value}"),
    )
)
bar.add_yaxis(
    "评论数量",
    comment_counts['comment_count'].tolist(),
    yaxis_index=1,  # 使用第二个 Y 轴
    label_opts=opts.LabelOpts(is_show=False),  # 不显示标签
)

# 添加 Y 轴数据（攻略数量）
bar.extend_axis(
    yaxis=opts.AxisOpts(
        name="攻略数量",
        type_="value",
        position="right",
        offset=80,  # 偏移量，避免与第二个 Y 轴重叠
        axislabel_opts=opts.LabelOpts(formatter="{value}"),
    )
)
bar.add_yaxis(
    "攻略数量",
    strategy_counts['strategy_count'].tolist(),
    yaxis_index=2,  # 使用第三个 Y 轴
    label_opts=opts.LabelOpts(is_show=False),  # 不显示标签
)

# 设置全局配置
bar.set_global_opts(
    title_opts=opts.TitleOpts(title="星级区间多柱状图"),
    xaxis_opts=opts.AxisOpts(name="星级区间"),
    yaxis_opts=opts.AxisOpts(name="评分数量"),
    tooltip_opts=opts.TooltipOpts(trigger="axis", axis_pointer_type="shadow"),
    legend_opts=opts.LegendOpts(pos_top="10%"),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 渲染图表到HTML文件
bar.render(f'{output_puth}/星级区间多柱状图.html')

print(f"多柱状图已生成并保存到 {output_puth}/星级区间多柱状图.html")