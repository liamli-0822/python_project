# -*- coding: utf-8 -*-
import pandas as pd
import jieba
from pyecharts.charts import Pie, Bar, Map, WordCloud, Scatter, Page
from pyecharts import options as opts
from pyecharts.globals import ThemeType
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

# 创建页面对象，用于组合多个图表
page = Page()
page.page_title = "旅游景点数据分析"


# 1. 城市分布占比扇形图
def create_city_distribution_pie():
    # 按城市分组，计算每个城市的景点数量
    city_counts = df['city'].value_counts().reset_index()
    city_counts.columns = ['city', 'count']

    # 将数据转换为扇形图需要的格式
    data = city_counts.values.tolist()

    # 创建扇形图
    pie = Pie(init_opts=opts.InitOpts(width="800px", height="600px"))

    # 添加数据
    pie.add(
        series_name="城市分布",
        data_pair=data,
        radius="55%",  # 设置半径
        center=["50%", "60%"],  # 设置中心位置
    )

    # 设置全局配置
    pie.set_global_opts(
        title_opts=opts.TitleOpts(title="景点城市分布占比"),
        legend_opts=opts.LegendOpts(orient="vertical", pos_top="15%", pos_left="2%"),
        toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
    )

    # 设置系列配置
    pie.set_series_opts(
        label_opts=opts.LabelOpts(formatter="{b}: {c}"),  # 显示标签格式为"城市: 数量"
    )

    return pie


# 2. 景点攻略数量Top10柱状图
def create_strategy_top10_bar():
    # 过滤掉空值并按攻略数量排序
    df_strategy = df.dropna(subset=['strategy'])
    top10 = df_strategy.sort_values(by='strategy', ascending=False).head(10)

    # 创建柱状图
    bar = Bar(init_opts=opts.InitOpts(width="800px", height="600px"))

    # 添加数据
    bar.add_xaxis(top10['name'].tolist())
    bar.add_yaxis("攻略数量", top10['strategy'].tolist())

    # 设置全局配置
    bar.set_global_opts(
        title_opts=opts.TitleOpts(title="景点攻略数量Top10"),
        xaxis_opts=opts.AxisOpts(name="景点名称", axislabel_opts=opts.LabelOpts(rotate=30, font_size=10)),
        yaxis_opts=opts.AxisOpts(name="攻略数量"),
        datazoom_opts=[opts.DataZoomOpts()],
        toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
    )

    return bar


def create_henan_map():
    # 过滤掉 star 为 0 或 00 的数据
    df_map = df[~df['star'].isin([0, '00'])]

    # 根据 city 字段进行分组，计算每个城市的景点数量
    city_counts = df_map['city'].value_counts().reset_index()
    city_counts.columns = ['city', 'count']

    # 将城市名称转换为列表，景点数量转换为列表
    city_list = [city_ + "市" for city_ in city_counts['city'].tolist()]
    count_list = city_counts['count'].tolist()

    map_chart = Map(init_opts=opts.InitOpts(width="800px", height="600px"))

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
                {"min": 0, "max": 9, "label": "0-9", "color": "#B3D8E3"},
                {"min": 10, "max": 19, "label": "10-19", "color": "#C6B3DB"},
                {"min": 20, "max": 49, "label": "20-49", "color": "#8CCBE5"},
                {"min": 50, "max": 99, "label": "50-99", "color": "#A3D6E4"},
                {"min": 100, "label": "100+", "color": "#E5C89E"},
            ],
        ),
        toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
    )

    return map_chart


# 4. 景点简介词云
def create_intro_wordcloud():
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
    stop_words = ["的", "是", "在", "和", "了", "有", "等", "也", "都", "与", "为", "一个", "这里", "可以", "非常",
                  "之一"]
    word_counts = word_counts[~word_counts['word'].isin(stop_words)]  # 过滤掉无意义的词

    # 将词频数据转换为词云需要的格式
    word_cloud_data = word_counts.head(100).values.tolist()  # 取前 100 个高频词

    # 创建词云图
    wordcloud = WordCloud(init_opts=opts.InitOpts(width="800px", height="600px"))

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

    return wordcloud


# 5. 景点评分占比环形图
def create_star_pie():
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
    pie = Pie(init_opts=opts.InitOpts(width="800px", height="600px"))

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
        label_opts=opts.LabelOpts(formatter="{b}: {c}%"),  # 显示标签格式为"区间: 占比%"
    )

    return pie


# 6. 景点驴友到访数量与评分的关系散点图
def create_visitors_scatter():
    # 过滤掉空值
    df_visitors = df.dropna(subset=['have_been', 'star'])

    # 创建散点图
    scatter = Scatter(init_opts=opts.InitOpts(width="800px", height="600px"))

    # 添加数据
    scatter.add_xaxis(df_visitors['have_been'].tolist())
    scatter.add_yaxis("评分", df_visitors['star'].tolist())

    # 设置全局配置
    scatter.set_global_opts(
        title_opts=opts.TitleOpts(title="驴友到访数量与评分关系"),
        xaxis_opts=opts.AxisOpts(name="驴友到访数量"),
        yaxis_opts=opts.AxisOpts(name="评分"),
        toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
    )

    return scatter


# 7. 景点评论数量Top10柱状图
def create_comment_top10_bar():
    # 过滤掉空值并按评论数量降序排序
    df_comment = df.dropna(subset=['comment'])
    top10 = df_comment.sort_values(by='comment', ascending=False).head(10)

    # 创建柱状图
    bar = Bar(init_opts=opts.InitOpts(width="800px", height="600px"))

    # 添加数据
    bar.add_xaxis(top10['name'].tolist())
    bar.add_yaxis("评论数量", top10['comment'].tolist())

    # 设置全局配置
    bar.set_global_opts(
        title_opts=opts.TitleOpts(title="景点评论数量Top10"),
        xaxis_opts=opts.AxisOpts(name="景点名称", axislabel_opts=opts.LabelOpts(rotate=30, font_size=10)),
        yaxis_opts=opts.AxisOpts(name="评论数量"),
        datazoom_opts=[opts.DataZoomOpts()],
        toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
    )

    return bar


# 8. 星级区间多柱状图
def create_star_multi_bar():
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
    bar = Bar(init_opts=opts.InitOpts(width="800px", height="600px"))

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

    return bar


# 9.景点评分与评论数量分布
def create_attractions_rating_and_number_of_comments_distribution():
    # 过滤掉空值
    df_distribution = df.dropna(subset=['comment', 'star'])

    # 创建散点图
    scatter = Scatter(init_opts=opts.InitOpts(width="1200px", height="800px"))

    # 添加数据
    scatter.add_xaxis(df_distribution['comment'].tolist())
    scatter.add_yaxis("评分", df_distribution['star'].tolist())

    # 设置全局配置
    scatter.set_global_opts(
        title_opts=opts.TitleOpts(title="景点评分与评论数量分布"),
        xaxis_opts=opts.AxisOpts(name="评论数量"),
        yaxis_opts=opts.AxisOpts(name="评分"),
        toolbox_opts=opts.ToolboxOpts(
            feature={
                "saveAsImage": {"pixelRatio": 2}  # 1.x版本的配置方式
            }
        )
    )

    # 渲染图表到HTML文件
    # scatter.render(f'{output_puth}/评分与评论数量分布.html')
    return scatter


# 创建所有图表
city_pie = create_city_distribution_pie()
strategy_bar = create_strategy_top10_bar()
henan_map = create_henan_map()
wordcloud = create_intro_wordcloud()
star_pie = create_star_pie()
visitors_scatter = create_visitors_scatter()
comment_bar = create_comment_top10_bar()
star_multi_bar = create_star_multi_bar()
create_distribution = create_attractions_rating_and_number_of_comments_distribution()

# 保存到单个文件
# city_pie.render(output_puth + "景点城市分布占比.html")
# strategy_bar.render(output_puth + "景点攻略数量Top10.html")
# henan_map.render(output_puth + "景点分布热力图.html")
# wordcloud.render(output_puth + "景点简介词云.html")
# star_pie.render(output_puth + "景点评分占比环形图.html")
# visitors_scatter.render(output_puth + "驴友到访数量与评分关系.html")
# comment_bar.render(output_puth + "景点评论数量Top10.html")
# star_multi_bar.render(output_puth + "星级区间多柱状图.html")
# create_distribution.render(output_puth + "景点评分与评论数量分布.html")

# 将图表添加到页面中，每行两个图表
page.add(
    city_pie, strategy_bar,
    henan_map, wordcloud,
    star_pie, visitors_scatter,
    comment_bar, star_multi_bar,
    create_distribution
)

# 设置页面布局和样式
page.js_host = ""  # 使用本地 JS 文件
page.render(output_puth + f"{province}旅游景点数据分析.html")

print("合并图表已生成并保存！")
