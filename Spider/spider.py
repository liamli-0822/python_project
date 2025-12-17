# -*- coding:utf-8 -*-
# Desc: This is code Desc
import csv
import json
import os
from datetime import date
import time
import requests
from bs4 import BeautifulSoup
from city_group import *
import os

"""
爬取去哪儿的数据
"""


class GetPage:
    def __init__(self, province):
        # 岗位关键字
        self.sleep_time = 5
        # 爬取日期
        self.today = date.today()
        # 设置需要爬取的省份
        self.province = province

    def get_cities(self) -> list:
        if self.province == "":
            ValueError("省份不可以为空")
        cities = city_group.get(self.province)
        if cities is None or len(cities) == 0:
            ValueError("输入的省份不正确")
            return []
        return cities

    # 写入日志
    def write_raw_data(self, string):
        filename = f'{self.province}/tourist_{self.today}.log'
        with open(filename, 'a', encoding='utf-8-sig', newline='') as name:
            name.write(str(string) + "\n")

    def write_csv(self, data):
        # 打开 CSV 文件，并创建写入器对象
        with open(f'{self.province}/tourist_{self.today}.csv', 'a', newline='') as csvfile:
            writer = csv.writer(csvfile, quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
            # 写入首行标题
            writer.writerow(data)

    def ensure_dir_exists(self, path):
        if not os.path.exists(path):
            os.makedirs(path)
            print(f"目录已创建: {path}")
        else:
            print(f"目录已存在: {path}")

    def start(self):
        self.ensure_dir_exists(f"./{self.province}")

        if not os.path.exists(f"{self.province}/tourist_{self.today}.csv"):  # 如果文件存在 跳过写入表头
            self.write_csv(["name", "name_en", "strategy", "comment", "star", "rank", "have_been", "introduction",
                            "cover", "provinces", "city", "city_en", "t_date", "href"])

        cities = self.get_cities()

        for c in cities:

            city = c["city"]
            city_en = c["name_en"]
            provinces = c["province"]
            url_ = c["url"]
            total = c["total"]

            max_pages = min(15, int(total / 10) + 1)
            for i in range(1, max_pages + 1):
            # for i in range(1, int(total / 10) + 1):
                # 更改位置
                url = f'{url_}-jingdian-1-{i}'
                print(url)
                html = requests.get(url).text
                bs = BeautifulSoup(html, 'html.parser')
                find = bs.find('div', {"class": "listbox"})
                if find is None:
                    continue
                list_all = find.find_all("li", {"class": "item"})
                for item in list_all:
                    try:
                        t_date = str(self.today)
                        # 名称【中文】
                        cn_tit = item.find('span', {"class": "cn_tit"}).get_text()
                        # 名称【英文】
                        name_en = item.find('span', {"class": "en_tit"}).get_text()
                        # 攻略数量
                        strategy = item.find('div', {"class": "strategy_sum"}).get_text()
                        # 评论数量
                        comment = item.find('div', {"class": "comment_sum"}).get_text()
                        # 评分
                        style = item.find('span', {"class": "cur_star"}).attrs['style']

                        href = item.find('a', {"class": "imglink"}).get('href')
                        # 排名
                        rank = ""
                        ranking_sum = item.find('span', {"class": "ranking_sum"})
                        if ranking_sum is not None:
                            if ranking_sum.find('span', {"class": "sum"}) is not None:
                                rank = ranking_sum.find('span', {"class": "sum"}).get_text()

                        # 去过**的驴友来过这里
                        have_been = ""
                        have_been_get = item.find('span', {"class": "comment_sum"})
                        if have_been_get is not None:
                            if have_been_get.find('span', {"class": "sum"}) is not None:
                                have_been = have_been_get.find('span', {"class": "sum"}).get_text()

                        # 简介
                        introduction = item.find('div', {"class": "desbox"}).get_text()
                        # 封面
                        cover = item.find('img', {"class": "img"}).get('src')

                        star = style.replace("width:", "").replace("%", "")
                        name = cn_tit.replace(name_en, "")

                        data_ = {
                            "name": name,
                            "name_en": name_en,
                            "strategy": strategy,
                            "comment": comment,
                            "star": star,
                            "rank": rank,
                            "have_been": have_been,
                            "introduction": introduction,
                            "cover": cover,
                            "provinces": provinces,
                            "city": city,
                            "city_en": city_en,
                            "t_date": t_date,
                            "href": href,
                        }
                        self.write_raw_data(json.dumps(data_, ensure_ascii=False))
                        self.write_csv(
                            [name, name_en, strategy, comment, star, rank, have_been, introduction, cover, provinces,
                             city, city_en, t_date, href])
                    except Exception as e:
                        print("出现错误", e)
                        continue

                time.sleep(self.sleep_time)


def run():
    # 爬虫某一个省份，所有省份中选取一个
    page_start = GetPage("浙江省")
    page_start.start()

    # # 爬虫全部的省份
    # for g in city_group.keys():
    #     page_start = GetPage(g)
    #     page_start.start()

run()
