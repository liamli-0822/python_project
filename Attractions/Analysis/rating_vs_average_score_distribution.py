# -*- coding: utf-8 -*-
import pandas as pd
from pyecharts.charts import Scatter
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

# 过滤掉空值
df = df.dropna(subset=['have_been', 'star'])

# 创建散点图
scatter = Scatter(init_opts=opts.InitOpts(width="1200px", height="800px"))

# 添加数据
scatter.add_xaxis(df['have_been'].tolist())
scatter.add_yaxis("评分", df['star'].tolist())

# 设置全局配置
scatter.set_global_opts(
    title_opts=opts.TitleOpts(title="景点评分与驴友到访数量分布"),
    xaxis_opts=opts.AxisOpts(name="驴友到访数量"),
    yaxis_opts=opts.AxisOpts(name="评分"),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 渲染图表到HTML文件
scatter.render(f'{output_puth}/评分与驴友到访数量分布.html')

print(f"散点图已生成并保存到 {output_puth}/评分与驴友到访数量分布.html")
