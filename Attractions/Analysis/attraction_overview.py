# -*- coding: utf-8 -*-
import pandas as pd
import jieba
from pyecharts.charts import WordCloud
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

# 3. 景点简介词云
# 提取简介字段
introductions = df['introduction'].dropna().tolist()  # 去除空值并转换为列表

# 使用 jieba 进行分词
words = []
for intro in introductions:
    words.extend(jieba.lcut(intro))  # 对每个简介进行分词

# 统计词频
word_counts = pd.Series(words).value_counts().reset_index()
word_counts.columns = ['word', 'count']

# 过滤掉单字词和无意义的词
word_counts = word_counts[word_counts['word'].str.len() > 1]  # 过滤掉单字词
stop_words = ["的", "是", "在", "和", "了", "有", "等", "也", "都", "与", "为", "一个", "这里", "可以", "非常", "之一"]
word_counts = word_counts[~word_counts['word'].isin(stop_words)]  # 过滤掉无意义的词

# 将词频数据转换为词云需要的格式
word_cloud_data = word_counts.head(100).values.tolist()  # 取前 100 个高频词

# 创建词云图，设置画布尺寸
wordcloud = WordCloud(init_opts=opts.InitOpts(width="1200px", height="800px"))

# 添加数据
wordcloud.add(
    series_name="景点简介词云",
    data_pair=word_cloud_data,
    word_size_range=[20, 100],  # 设置词的大小范围
    shape="circle",  # 词云形状为圆形
)

# 设置全局配置
wordcloud.set_global_opts(
    title_opts=opts.TitleOpts(title="景点简介词云"),
    tooltip_opts=opts.TooltipOpts(is_show=True),
    toolbox_opts=opts.ToolboxOpts(
        feature={
            "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
        }
    )
)

# 渲染图表到HTML文件
wordcloud.render(f'{output_puth}/景点简介词云.html')

print(f"词云图已生成并保存到 {output_puth}/景点简介词云.html")
