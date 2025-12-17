import json

from city_group import *


def process_city_data(data):
    # 首先以name_en为键进行去重
    unique_data = {}
    for item in data:
        name_en = item["name_en"]
        if name_en not in unique_data:
            unique_data[name_en] = item

    # 然后按省份分组
    result = {}
    for item in unique_data.values():
        province = item["province"]
        if province not in result:
            result[province] = []
        result[province].append(item)

    return result


city_group = process_city_data(citys)

print(json.dumps(city_group, ensure_ascii=False))



