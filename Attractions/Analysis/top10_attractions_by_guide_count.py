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

# 过滤掉空值并按攻略数量排序
df = df.dropna(subset=['strategy'])
top10 = df.sort_values(by='strategy', ascending=False).head(10)

# 创建柱状图
bar = Bar(init_opts=opts.InitOpts(width="1200px", height="800px"))

# 添加数据
bar.add_xaxis(top10['name'].tolist())
bar.add_yaxis("攻略数量", top10['strategy'].tolist())

# 设置全局配置
bar.set_global_opts(
    title_opts=opts.TitleOpts(title="景点攻略数量Top10"),
    xaxis_opts=opts.AxisOpts(name="景点名称"),
    yaxis_opts=opts.AxisOpts(name="攻略数量"),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 渲染图表到HTML文件
bar.render(f'{output_puth}/攻略数量Top10.html')

print(f"柱状图已生成并保存到 {output_puth}/攻略数量Top10.html")
