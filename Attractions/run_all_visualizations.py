# -*- coding: utf-8 -*-
"""
批量运行所有肥胖风险数据可视化分析
按顺序执行所有图表生成脚本
"""
import os
import subprocess
import sys


# 运行具体的脚本内容防范
def run_script(script_name, province):
    """运行单个Python脚本"""
    try:
        print(f"正在运行: {script_name}")
        # 使用绝对路径执行脚本
        script_path = os.path.join(os.path.dirname(__file__), "Analysis", script_name)
        result = subprocess.run([sys.executable, script_path, province],
                                capture_output=True, text=True, cwd=os.path.dirname(__file__))
        if result.returncode == 0:
            print(f"✓ {script_name} 执行成功")
            if result.stdout:
                print(f"  输出: {result.stdout.strip()}")
        else:
            print(f"✗ {script_name} 执行失败")
            if result.stderr:
                print(f"  错误: {result.stderr.strip()}")
        return True
    except Exception as e:
        print(f"✗ {script_name} 执行异常: {str(e)}")
        return False


def main(province):
    if province == '':
        print(f"景点信息为空！！！")
        return

    """主函数：按顺序运行所有可视化脚本"""
    print("=" * 60)
    print("旅游景点推荐可视化分析 - 批量执行")
    print("=" * 60)

    # 确保show目录存在
    show_dir = os.path.join(os.path.dirname(__file__), 'Visualization')
    os.makedirs(show_dir, exist_ok=True)
    print(f"输出目录: {show_dir}")

    # 定义要执行的脚本列表（按顺序）
    scripts = [
        "merge_output.py",
        "attraction_city_distribution_pie.py",
        "attraction_distribution.py",
        "top10_attractions_by_guide_count.py",
        "rating_count_vs_score.py",
        "attraction_overview.py",
        "rating_count_vs_rating.py",
        "rating_vs_score.py",
        "rating_city_distribution.py",
        "rating_vs_guide_count_distribution.py",
        "rating_vs_average_score_distribution.py",
        "rating_vs_rank_distribution.py",
        "rating_vs_review_count_distribution.py",
        "rating_percentage.py",
        "top10_attractions_by_rating_count.py",
        "review_count_vs_rating.py",
        "top10_popular_attractions.py",
        "visitor_volume_by_star_range.py",
    ]

    # 检查数据文件是否存在
    data_file = os.path.join(os.path.dirname(__file__), '..', 'Data', province, 'tourist_.csv')
    if not os.path.exists(data_file):
        print(f"✗ 数据文件不存在: {data_file}")
        return

    print(f"✓ 数据文件存在: {data_file}")
    print()

    # 按顺序执行所有脚本
    success_count = 0
    for i, script in enumerate(scripts, 1):
        script_path = os.path.join(os.path.dirname(__file__), "Analysis", script)

        if os.path.exists(script_path):
            print(f"[{i:2d}/{len(scripts)}] ", end="")
            if run_script(script, province):
                success_count += 1
            else:
                return
        else:
            print(f"[{i:2d}/{len(scripts)}] ✗ 脚本文件不存在: {script}")
        print()

    # 统计结果
    print("=" * 60)
    print(f"执行完成: {success_count}/{len(scripts)} 个脚本成功执行")

    # 检查生成的HTML文件
    html_files = [f for f in os.listdir(show_dir) if f.endswith('.html')]
    print(f"生成的HTML文件: {len(html_files)} 个")

    if html_files:
        print("HTML文件列表:")
        for html_file in sorted(html_files):
            print(f"  - {html_file}")

    print("=" * 60)
    print("所有可视化分析已完成！")
    print(f"请查看 {show_dir} 目录下的HTML文件")


if __name__ == "__main__":
    main(province="浙江省")
