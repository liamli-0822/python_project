# -*- coding:utf-8 -*-
# Desc: This is code Desc
import csv
import json
import os
from datetime import date
import time
import requests
from bs4 import BeautifulSoup
from sqlalchemy.sql.coercions import expect

from city_group import *

"""
爬取去哪儿的数据
"""


class GetPage:
    def __init__(self):
        # 岗位关键字
        self.sleep_time = 5
        # 每个关键字爬取的页数
        self.pages = 38
        # 爬取日期
        self.today = date.today()

    # 写入日志
    def write_raw_data(self, string):
        filename = f'tourist_{self.today}.log'
        with open(filename, 'a', encoding='utf-8-sig', newline='') as name:
            name.write(str(string) + "\n")

    def write_csv(self, data):
        # 打开 CSV 文件，并创建写入器对象
        with open(f'tourist_{self.today}.csv', 'a', newline='') as csvfile:
            writer = csv.writer(csvfile, quoting=csv.QUOTE_MINIMAL, lineterminator='\n')
            # 写入首行标题
            writer.writerow(data)

    def start(self):
        city_group_with_page = {}
        for province, citys in city_group.items():

            for item in citys:
                print("当前爬取：", item)
                url_ = item["url"]

                # 更改位置
                url = f'{url_}-jingdian-1-{1}'
                print(url)

                try:
                    html = requests.get(url).text
                    bs = BeautifulSoup(html, 'html.parser')
                    result = bs.find('p', {"class": "nav_result"}).find('span').text.strip("()").replace("个", "")

                    find = bs.find('div', {"class": "b_paging"})

                    if find is None:
                        continue
                    page_all = find.find_all("a", {"class": "page"})
                    all_pages = 200
                    if len(page_all) > 2:
                        all_pages = int(page_all[len(page_all) - 2].text.strip())

                    print(f"总条数{result} | 总页数{all_pages}")

                    total = int(result)
                    if all_pages * 10 < int(result):
                        total = all_pages * 10

                    item["total"] = total
                    city_group_with_page.setdefault(province, []).append(item)

                    print("=======>", json.dumps(city_group_with_page, ensure_ascii=False))
                    time.sleep(self.sleep_time)
                except Exception as e:
                    print(f"爬取 {item}错误：{e}")


def run():
    GetPage().start()


run()
