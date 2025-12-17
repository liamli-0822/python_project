# -*- coding:utf-8 -*-
# Desc: This is code Desc
import json

city_group = {
    "北京市": [
        {
            "province": "北京市",
            "city": "北京",
            "url": "https://travel.qunar.com/p-cs299914-beijing",
            "name_en": "beijing",
            "total": 2000
        }
    ],
    "上海市": [
        {
            "province": "上海市",
            "city": "上海",
            "url": "https://travel.qunar.com/p-cs299878-shanghai",
            "name_en": "shanghai",
            "total": 2000
        }
    ],
    "重庆市": [
        {
            "province": "重庆市",
            "city": "重庆",
            "url": "https://travel.qunar.com/p-cs299979-chongqing",
            "name_en": "chongqing",
            "total": 2000
        }
    ],
    "天津市": [
        {
            "province": "天津市",
            "city": "天津",
            "url": "https://travel.qunar.com/p-cs299957-tianjin",
            "name_en": "tianjin",
            "total": 2000
        }
    ],
    "福建省": [
        {
            "province": "福建省",
            "city": "厦门",
            "url": "https://travel.qunar.com/p-cs299782-xiamen",
            "name_en": "xiamen",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "漳州",
            "url": "https://travel.qunar.com/p-cs299781-zhangzhou",
            "name_en": "zhangzhou",
            "total": 920
        },
        {
            "province": "福建省",
            "city": "泉州",
            "url": "https://travel.qunar.com/p-cs299779-quanzhou",
            "name_en": "quanzhou",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "龙岩",
            "url": "https://travel.qunar.com/p-cs299821-longyan",
            "name_en": "longyan",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "三明",
            "url": "https://travel.qunar.com/p-cs300015-sanming",
            "name_en": "sanming",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "南平",
            "url": "https://travel.qunar.com/p-cs300011-nanping",
            "name_en": "nanping",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "宁德",
            "url": "https://travel.qunar.com/p-cs299784-ningde",
            "name_en": "ningde",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "莆田",
            "url": "https://travel.qunar.com/p-cs299822-putian",
            "name_en": "putian",
            "total": 2000
        },
        {
            "province": "福建省",
            "city": "福州",
            "url": "https://travel.qunar.com/p-cs299826-fuzhou",
            "name_en": "fuzhou",
            "total": 2000
        }
    ],
    "浙江省": [
        {
            "province": "浙江省",
            "city": "杭州",
            "url": "https://travel.qunar.com/p-cs300195-hangzhou",
            "name_en": "hangzhou",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "宁波",
            "url": "https://travel.qunar.com/p-cs300194-ningbo",
            "name_en": "ningbo",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "嘉兴",
            "url": "https://travel.qunar.com/p-cs300191-jiaxing",
            "name_en": "jiaxing",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "绍兴",
            "url": "https://travel.qunar.com/p-cs300181-shaoxing",
            "name_en": "shaoxing",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "温州",
            "url": "https://travel.qunar.com/p-cs300198-wenzhou",
            "name_en": "wenzhou",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "舟山",
            "url": "https://travel.qunar.com/p-cs300180-zhoushan",
            "name_en": "zhoushan",
            "total": 461
        },
        {
            "province": "浙江省",
            "city": "金华",
            "url": "https://travel.qunar.com/p-cs300183-jinhua",
            "name_en": "jinhua",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "台州",
            "url": "https://travel.qunar.com/p-cs299818-taizhou",
            "name_en": "taizhou",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "湖州",
            "url": "https://travel.qunar.com/p-cs300178-huzhou",
            "name_en": "huzhou",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "丽水",
            "url": "https://travel.qunar.com/p-cs299813-lishui",
            "name_en": "lishui",
            "total": 2000
        },
        {
            "province": "浙江省",
            "city": "衢州",
            "url": "https://travel.qunar.com/p-cs300184-quzhou",
            "name_en": "quzhou",
            "total": 455
        }
    ],
    "江苏省": [
        {
            "province": "江苏省",
            "city": "扬州",
            "url": "https://travel.qunar.com/p-cs299941-yangzhou",
            "name_en": "yangzhou",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "无锡",
            "url": "https://travel.qunar.com/p-cs299940-wuxi",
            "name_en": "wuxi",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "常州",
            "url": "https://travel.qunar.com/p-cs299935-changzhou",
            "name_en": "changzhou",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "连云港",
            "url": "https://travel.qunar.com/p-cs299939-lianyungang",
            "name_en": "lianyungang",
            "total": 1987
        },
        {
            "province": "江苏省",
            "city": "南通",
            "url": "https://travel.qunar.com/p-cs299933-nantong",
            "name_en": "nantong",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "徐州",
            "url": "https://travel.qunar.com/p-cs299936-xuzhou",
            "name_en": "xuzhou",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "宿迁",
            "url": "https://travel.qunar.com/p-cs299934-suqian",
            "name_en": "suqian",
            "total": 1938
        },
        {
            "province": "江苏省",
            "city": "南京",
            "url": "https://travel.qunar.com/p-cs299861-nanjing",
            "name_en": "nanjing",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "苏州",
            "url": "https://travel.qunar.com/p-cs299937-suzhou",
            "name_en": "suzhou",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "镇江",
            "url": "https://travel.qunar.com/p-cs300016-zhenjiang",
            "name_en": "zhenjiang",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "盐城",
            "url": "https://travel.qunar.com/p-cs299938-yancheng",
            "name_en": "yancheng",
            "total": 2000
        },
        {
            "province": "江苏省",
            "city": "淮安",
            "url": "https://travel.qunar.com/p-cs299942-huaian",
            "name_en": "huaian",
            "total": 2000
        }
    ],
    "山东省": [
        {
            "province": "山东省",
            "city": "青岛",
            "url": "https://travel.qunar.com/p-cs299783-qingdao",
            "name_en": "qingdao",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "威海",
            "url": "https://travel.qunar.com/p-cs300115-weihai",
            "name_en": "weihai",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "济南",
            "url": "https://travel.qunar.com/p-cs300150-jinan",
            "name_en": "jinan",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "烟台",
            "url": "https://travel.qunar.com/p-cs299824-yantai",
            "name_en": "yantai",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "日照",
            "url": "https://travel.qunar.com/p-cs300153-rizhao",
            "name_en": "rizhao",
            "total": 1891
        },
        {
            "province": "山东省",
            "city": "泰安",
            "url": "https://travel.qunar.com/p-cs300151-taian",
            "name_en": "taian",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "淄博",
            "url": "https://travel.qunar.com/p-cs300162-zibo",
            "name_en": "zibo",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "东营",
            "url": "https://travel.qunar.com/p-cs300120-dongying",
            "name_en": "dongying",
            "total": 133
        },
        {
            "province": "山东省",
            "city": "德州",
            "url": "https://travel.qunar.com/p-cs299236-dezhou",
            "name_en": "dezhou",
            "total": 1526
        },
        {
            "province": "山东省",
            "city": "临沂",
            "url": "https://travel.qunar.com/p-cs300114-linyi",
            "name_en": "linyi",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "潍坊",
            "url": "https://travel.qunar.com/p-cs299800-weifang",
            "name_en": "weifang",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "济宁",
            "url": "https://travel.qunar.com/p-cs300163-jining",
            "name_en": "jining",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "聊城",
            "url": "https://travel.qunar.com/p-cs299823-liaocheng",
            "name_en": "liaocheng",
            "total": 1580
        },
        {
            "province": "山东省",
            "city": "枣庄",
            "url": "https://travel.qunar.com/p-cs300154-zaozhuang",
            "name_en": "zaozhuang",
            "total": 1690
        },
        {
            "province": "山东省",
            "city": "莱芜",
            "url": "https://travel.qunar.com/p-cs299819-laiwu",
            "name_en": "laiwu",
            "total": 10
        },
        {
            "province": "山东省",
            "city": "菏泽",
            "url": "https://travel.qunar.com/p-cs299815-heze",
            "name_en": "heze",
            "total": 2000
        },
        {
            "province": "山东省",
            "city": "滨州",
            "url": "https://travel.qunar.com/p-cs300160-binzhou",
            "name_en": "binzhou",
            "total": 1501
        }
    ],
    "安徽省": [
        {
            "province": "安徽省",
            "city": "芜湖",
            "url": "https://travel.qunar.com/p-cs300212-wuhu",
            "name_en": "wuhu",
            "total": 1746
        },
        {
            "province": "安徽省",
            "city": "马鞍山",
            "url": "https://travel.qunar.com/p-cs300199-maanshan",
            "name_en": "maanshan",
            "total": 987
        },
        {
            "province": "安徽省",
            "city": "安庆",
            "url": "https://travel.qunar.com/p-cs300175-anqing",
            "name_en": "anqing",
            "total": 2000
        },
        {
            "province": "安徽省",
            "city": "池州",
            "url": "https://travel.qunar.com/p-cs300209-chizhou",
            "name_en": "chizhou",
            "total": 2000
        },
        {
            "province": "安徽省",
            "city": "宣城",
            "url": "https://travel.qunar.com/p-cs300204-xuancheng",
            "name_en": "xuancheng",
            "total": 415
        },
        {
            "province": "安徽省",
            "city": "巢湖",
            "url": "https://travel.qunar.com/p-cs300210-chaohu",
            "name_en": "chaohu",
            "total": 1714
        },
        {
            "province": "安徽省",
            "city": "铜陵",
            "url": "https://travel.qunar.com/p-cs300216-tongling",
            "name_en": "tongling",
            "total": 578
        },
        {
            "province": "安徽省",
            "city": "合肥",
            "url": "https://travel.qunar.com/p-cs300030-hefei",
            "name_en": "hefei",
            "total": 2000
        },
        {
            "province": "安徽省",
            "city": "六安",
            "url": "https://travel.qunar.com/p-cs300031-liuan",
            "name_en": "liuan",
            "total": 2000
        },
        {
            "province": "安徽省",
            "city": "蚌埠",
            "url": "https://travel.qunar.com/p-cs300218-bangbu",
            "name_en": "bangbu",
            "total": 1142
        },
        {
            "province": "安徽省",
            "city": "滁州",
            "url": "https://travel.qunar.com/p-cs300213-chuzhou",
            "name_en": "chuzhou",
            "total": 286
        },
        {
            "province": "安徽省",
            "city": "亳州",
            "url": "https://travel.qunar.com/p-cs300032-bozhou",
            "name_en": "bozhou",
            "total": 1231
        },
        {
            "province": "安徽省",
            "city": "淮南",
            "url": "https://travel.qunar.com/p-cs300206-huainan",
            "name_en": "huainan",
            "total": 663
        },
        {
            "province": "安徽省",
            "city": "阜阳",
            "url": "https://travel.qunar.com/p-cs300215-fuyang",
            "name_en": "fuyang",
            "total": 1726
        },
        {
            "province": "安徽省",
            "city": "淮北",
            "url": "https://travel.qunar.com/p-cs300207-huaibei",
            "name_en": "huaibei",
            "total": 768
        },
        {
            "province": "安徽省",
            "city": "黄山",
            "url": "https://travel.qunar.com/p-cs300200-huangshan",
            "name_en": "huangshan",
            "total": 2000
        }
    ],
    "江西省": [
        {
            "province": "江西省",
            "city": "宜春",
            "url": "https://travel.qunar.com/p-cs300042-yichun",
            "name_en": "yichun",
            "total": 2000
        },
        {
            "province": "江西省",
            "city": "赣州",
            "url": "https://travel.qunar.com/p-cs300048-ganzhou",
            "name_en": "ganzhou",
            "total": 2000
        },
        {
            "province": "江西省",
            "city": "吉安",
            "url": "https://travel.qunar.com/p-cs300019-jian",
            "name_en": "jian",
            "total": 2000
        },
        {
            "province": "江西省",
            "city": "鹰潭",
            "url": "https://travel.qunar.com/p-cs300053-yingtan",
            "name_en": "yingtan",
            "total": 777
        },
        {
            "province": "江西省",
            "city": "萍乡",
            "url": "https://travel.qunar.com/p-cs300047-pingxiang",
            "name_en": "pingxiang",
            "total": 1654
        },
        {
            "province": "江西省",
            "city": "新余",
            "url": "https://travel.qunar.com/p-cs300039-xinyu",
            "name_en": "xinyu",
            "total": 709
        },
        {
            "province": "江西省",
            "city": "南昌",
            "url": "https://travel.qunar.com/p-cs300021-nanchang",
            "name_en": "nanchang",
            "total": 2000
        },
        {
            "province": "江西省",
            "city": "九江",
            "url": "https://travel.qunar.com/p-cs300024-jiujiang",
            "name_en": "jiujiang",
            "total": 2000
        },
        {
            "province": "江西省",
            "city": "景德镇",
            "url": "https://travel.qunar.com/p-cs300038-jingdezhen",
            "name_en": "jingdezhen",
            "total": 215
        },
        {
            "province": "江西省",
            "city": "上饶",
            "url": "https://travel.qunar.com/p-cs300025-shangrao",
            "name_en": "shangrao",
            "total": 2000
        }
    ],
    "辽宁省": [
        {
            "province": "辽宁省",
            "city": "大连",
            "url": "https://travel.qunar.com/p-cs300134-dalian",
            "name_en": "dalian",
            "total": 2000
        },
        {
            "province": "辽宁省",
            "city": "沈阳",
            "url": "https://travel.qunar.com/p-cs300142-shenyang",
            "name_en": "shenyang",
            "total": 2000
        },
        {
            "province": "辽宁省",
            "city": "葫芦岛",
            "url": "https://travel.qunar.com/p-cs300182-huludao",
            "name_en": "huludao",
            "total": 987
        },
        {
            "province": "辽宁省",
            "city": "丹东",
            "url": "https://travel.qunar.com/p-cs300136-dandong",
            "name_en": "dandong",
            "total": 1508
        },
        {
            "province": "辽宁省",
            "city": "鞍山",
            "url": "https://travel.qunar.com/p-cs300193-anshan",
            "name_en": "anshan",
            "total": 1232
        },
        {
            "province": "辽宁省",
            "city": "营口",
            "url": "https://travel.qunar.com/p-cs300173-yingkou",
            "name_en": "yingkou",
            "total": 932
        },
        {
            "province": "辽宁省",
            "city": "抚顺",
            "url": "https://travel.qunar.com/p-cs300131-fushun",
            "name_en": "fushun",
            "total": 833
        },
        {
            "province": "辽宁省",
            "city": "辽阳",
            "url": "https://travel.qunar.com/p-cs300179-liaoyang",
            "name_en": "liaoyang",
            "total": 573
        },
        {
            "province": "辽宁省",
            "city": "朝阳",
            "url": "https://travel.qunar.com/p-cs300141-chaoyang",
            "name_en": "chaoyang",
            "total": 1214
        },
        {
            "province": "辽宁省",
            "city": "锦州",
            "url": "https://travel.qunar.com/p-cs300190-jinzhou",
            "name_en": "jinzhou",
            "total": 1325
        },
        {
            "province": "辽宁省",
            "city": "本溪",
            "url": "https://travel.qunar.com/p-cs300143-benxi",
            "name_en": "benxi",
            "total": 1149
        },
        {
            "province": "辽宁省",
            "city": "盘锦",
            "url": "https://travel.qunar.com/p-cs300172-panjin",
            "name_en": "panjin",
            "total": 667
        },
        {
            "province": "辽宁省",
            "city": "铁岭",
            "url": "https://travel.qunar.com/p-cs300176-tieling",
            "name_en": "tieling",
            "total": 756
        },
        {
            "province": "辽宁省",
            "city": "阜新",
            "url": "https://travel.qunar.com/p-cs300185-fuxin",
            "name_en": "fuxin",
            "total": 582
        }
    ],
    "河北省": [
        {
            "province": "河北省",
            "city": "保定",
            "url": "https://travel.qunar.com/p-cs300051-baoding",
            "name_en": "baoding",
            "total": 675
        },
        {
            "province": "河北省",
            "city": "张家口",
            "url": "https://travel.qunar.com/p-cs300075-zhangjiakou",
            "name_en": "zhangjiakou",
            "total": 2000
        },
        {
            "province": "河北省",
            "city": "唐山",
            "url": "https://travel.qunar.com/p-cs300055-tangshan",
            "name_en": "tangshan",
            "total": 2000
        },
        {
            "province": "河北省",
            "city": "邯郸",
            "url": "https://travel.qunar.com/p-cs300098-handan",
            "name_en": "handan",
            "total": 2000
        },
        {
            "province": "河北省",
            "city": "廊坊",
            "url": "https://travel.qunar.com/p-cs300059-langfang",
            "name_en": "langfang",
            "total": 1498
        },
        {
            "province": "河北省",
            "city": "邢台",
            "url": "https://travel.qunar.com/p-cs300104-xingtai",
            "name_en": "xingtai",
            "total": 2000
        },
        {
            "province": "河北省",
            "city": "衡水",
            "url": "https://travel.qunar.com/p-cs300109-hengshui",
            "name_en": "hengshui",
            "total": 885
        },
        {
            "province": "河北省",
            "city": "承德",
            "url": "https://travel.qunar.com/p-cs300082-chengde",
            "name_en": "chengde",
            "total": 2000
        },
        {
            "province": "河北省",
            "city": "秦皇岛",
            "url": "https://travel.qunar.com/p-cs300113-qinhuangdao",
            "name_en": "qinhuangdao",
            "total": 348
        },
        {
            "province": "河北省",
            "city": "石家庄",
            "url": "https://travel.qunar.com/p-cs300117-shijiazhuang",
            "name_en": "shijiazhuang",
            "total": 2000
        },
        {
            "province": "河北省",
            "city": "沧州",
            "url": "https://travel.qunar.com/p-cs300123-cangzhou",
            "name_en": "cangzhou",
            "total": 1650
        }
    ],
    "黑龙江省": [
        {
            "province": "黑龙江省",
            "city": "哈尔滨",
            "url": "https://travel.qunar.com/p-cs300166-haerbin",
            "name_en": "haerbin",
            "total": 2000
        },
        {
            "province": "黑龙江省",
            "city": "牡丹江",
            "url": "https://travel.qunar.com/p-cs300211-mudanjiang",
            "name_en": "mudanjiang",
            "total": 1536
        },
        {
            "province": "黑龙江省",
            "city": "大庆",
            "url": "https://travel.qunar.com/p-cs300208-daqing",
            "name_en": "daqing",
            "total": 746
        },
        {
            "province": "黑龙江省",
            "city": "齐齐哈尔",
            "url": "https://travel.qunar.com/p-cs300217-qiqihaer",
            "name_en": "qiqihaer",
            "total": 193
        },
        {
            "province": "黑龙江省",
            "city": "黑河",
            "url": "https://travel.qunar.com/p-cs300219-heihe",
            "name_en": "heihe",
            "total": 1159
        },
        {
            "province": "黑龙江省",
            "city": "佳木斯",
            "url": "https://travel.qunar.com/p-cs300164-jiamusi",
            "name_en": "jiamusi",
            "total": 872
        },
        {
            "province": "黑龙江省",
            "city": "鸡西",
            "url": "https://travel.qunar.com/p-cs300205-jixi",
            "name_en": "jixi",
            "total": 623
        },
        {
            "province": "黑龙江省",
            "city": "鹤岗",
            "url": "https://travel.qunar.com/p-cs300214-hegang",
            "name_en": "hegang",
            "total": 419
        },
        {
            "province": "黑龙江省",
            "city": "双鸭山",
            "url": "https://travel.qunar.com/p-cs300168-shuangyashan",
            "name_en": "shuangyashan",
            "total": 661
        },
        {
            "province": "黑龙江省",
            "city": "绥化",
            "url": "https://travel.qunar.com/p-cs300203-suihua",
            "name_en": "suihua",
            "total": 575
        },
        {
            "province": "黑龙江省",
            "city": "七台河",
            "url": "https://travel.qunar.com/p-cs300161-qitaihe",
            "name_en": "qitaihe",
            "total": 230
        }
    ],
    "山西省": [
        {
            "province": "山西省",
            "city": "太原",
            "url": "https://travel.qunar.com/p-cs299844-taiyuan",
            "name_en": "taiyuan",
            "total": 2000
        },
        {
            "province": "山西省",
            "city": "朔州",
            "url": "https://travel.qunar.com/p-cs299855-shuozhou",
            "name_en": "shuozhou",
            "total": 626
        },
        {
            "province": "山西省",
            "city": "阳泉",
            "url": "https://travel.qunar.com/p-cs299830-yangquan",
            "name_en": "yangquan",
            "total": 643
        },
        {
            "province": "山西省",
            "city": "吕梁",
            "url": "https://travel.qunar.com/p-cs299780-lu:liang",
            "name_en": "lu:liang",
            "total": 222
        },
        {
            "province": "山西省",
            "city": "大同",
            "url": "https://travel.qunar.com/p-cs299786-datong",
            "name_en": "datong",
            "total": 1454
        },
        {
            "province": "山西省",
            "city": "运城",
            "url": "https://travel.qunar.com/p-cs299853-yuncheng",
            "name_en": "yuncheng",
            "total": 1842
        },
        {
            "province": "山西省",
            "city": "晋城",
            "url": "https://travel.qunar.com/p-cs299849-jincheng",
            "name_en": "jincheng",
            "total": 1690
        },
        {
            "province": "山西省",
            "city": "临汾",
            "url": "https://travel.qunar.com/p-cs299785-linfen",
            "name_en": "linfen",
            "total": 294
        },
        {
            "province": "山西省",
            "city": "晋中",
            "url": "https://travel.qunar.com/p-cs299851-jinzhong",
            "name_en": "jinzhong",
            "total": 2000
        },
        {
            "province": "山西省",
            "city": "长治",
            "url": "https://travel.qunar.com/p-cs299827-zhangzhi",
            "name_en": "zhangzhi",
            "total": 1762
        },
        {
            "province": "山西省",
            "city": "忻州",
            "url": "https://travel.qunar.com/p-cs299847-xinzhou",
            "name_en": "xinzhou",
            "total": 2000
        }
    ],
    "内蒙古自治区": [
        {
            "province": "内蒙古自治区",
            "city": "呼和浩特",
            "url": "https://travel.qunar.com/p-cs299912-huhehaote",
            "name_en": "huhehaote",
            "total": 1773
        },
        {
            "province": "内蒙古自治区",
            "city": "赤峰",
            "url": "https://travel.qunar.com/p-cs299954-chifeng",
            "name_en": "chifeng",
            "total": 2000
        },
        {
            "province": "内蒙古自治区",
            "city": "呼伦贝尔",
            "url": "https://travel.qunar.com/p-cs299910-hulunbeier",
            "name_en": "hulunbeier",
            "total": 2000
        },
        {
            "province": "内蒙古自治区",
            "city": "鄂尔多斯",
            "url": "https://travel.qunar.com/p-cs299973-eerduosi",
            "name_en": "eerduosi",
            "total": 2000
        },
        {
            "province": "内蒙古自治区",
            "city": "锡林郭勒盟",
            "url": "https://travel.qunar.com/p-cs298019-xilinguolemeng",
            "name_en": "xilinguolemeng",
            "total": 2000
        },
        {
            "province": "内蒙古自治区",
            "city": "阿拉善盟",
            "url": "https://travel.qunar.com/p-cs298037-alashanmeng",
            "name_en": "alashanmeng",
            "total": 2000
        },
        {
            "province": "内蒙古自治区",
            "city": "包头",
            "url": "https://travel.qunar.com/p-cs299911-baotou",
            "name_en": "baotou",
            "total": 1689
        },
        {
            "province": "内蒙古自治区",
            "city": "通辽",
            "url": "https://travel.qunar.com/p-cs299966-tongliao",
            "name_en": "tongliao",
            "total": 1429
        },
        {
            "province": "内蒙古自治区",
            "city": "乌兰察布",
            "url": "https://travel.qunar.com/p-cs297105-wulanchabu",
            "name_en": "wulanchabu",
            "total": 1146
        },
        {
            "province": "内蒙古自治区",
            "city": "兴安盟",
            "url": "https://travel.qunar.com/p-cs299806-xinganmeng",
            "name_en": "xinganmeng",
            "total": 1689
        },
        {
            "province": "内蒙古自治区",
            "city": "乌海",
            "url": "https://travel.qunar.com/p-cs299804-wuhai",
            "name_en": "wuhai",
            "total": 232
        },
        {
            "province": "内蒙古自治区",
            "city": "巴彦淖尔",
            "url": "https://travel.qunar.com/p-cs299943-bayannaoer",
            "name_en": "bayannaoer",
            "total": 1892
        }
    ],
    "吉林省": [
        {
            "province": "吉林省",
            "city": "长春",
            "url": "https://travel.qunar.com/p-cs299898-zhangchun",
            "name_en": "zhangchun",
            "total": 526
        },
        {
            "province": "吉林省",
            "city": "白山",
            "url": "https://travel.qunar.com/p-cs299887-baishan",
            "name_en": "baishan",
            "total": 805
        },
        {
            "province": "吉林省",
            "city": "辽源",
            "url": "https://travel.qunar.com/p-cs297626-liaoyuan",
            "name_en": "liaoyuan",
            "total": 311
        },
        {
            "province": "吉林省",
            "city": "通化",
            "url": "https://travel.qunar.com/p-cs299897-tonghua",
            "name_en": "tonghua",
            "total": 847
        },
        {
            "province": "吉林省",
            "city": "四平",
            "url": "https://travel.qunar.com/p-cs299857-siping",
            "name_en": "siping",
            "total": 609
        },
        {
            "province": "吉林省",
            "city": "松原",
            "url": "https://travel.qunar.com/p-cs299885-songyuan",
            "name_en": "songyuan",
            "total": 603
        },
        {
            "province": "吉林省",
            "city": "白城",
            "url": "https://travel.qunar.com/p-cs299884-baicheng",
            "name_en": "baicheng",
            "total": 468
        }
    ],
    "海南省": [
        {
            "province": "海南省",
            "city": "三亚",
            "url": "https://travel.qunar.com/p-cs300188-sanya",
            "name_en": "sanya",
            "total": 1320
        },
        {
            "province": "海南省",
            "city": "海口",
            "url": "https://travel.qunar.com/p-cs300148-haikou",
            "name_en": "haikou",
            "total": 1845
        }
    ],
    "广西壮族自治区": [
        {
            "province": "广西壮族自治区",
            "city": "桂林",
            "url": "https://travel.qunar.com/p-cs299801-guilin",
            "name_en": "guilin",
            "total": 2000
        },
        {
            "province": "广西壮族自治区",
            "city": "北海",
            "url": "https://travel.qunar.com/p-cs299789-beihai",
            "name_en": "beihai",
            "total": 1126
        },
        {
            "province": "广西壮族自治区",
            "city": "南宁",
            "url": "https://travel.qunar.com/p-cs299812-nanning",
            "name_en": "nanning",
            "total": 2000
        },
        {
            "province": "广西壮族自治区",
            "city": "柳州",
            "url": "https://travel.qunar.com/p-cs299803-liuzhou",
            "name_en": "liuzhou",
            "total": 2000
        },
        {
            "province": "广西壮族自治区",
            "city": "百色",
            "url": "https://travel.qunar.com/p-cs299839-baise",
            "name_en": "baise",
            "total": 1508
        },
        {
            "province": "广西壮族自治区",
            "city": "玉林",
            "url": "https://travel.qunar.com/p-cs299838-yulin",
            "name_en": "yulin",
            "total": 2000
        },
        {
            "province": "广西壮族自治区",
            "city": "钦州",
            "url": "https://travel.qunar.com/p-cs299841-qinzhou",
            "name_en": "qinzhou",
            "total": 712
        },
        {
            "province": "广西壮族自治区",
            "city": "防城港",
            "url": "https://travel.qunar.com/p-cs299840-fangchenggang",
            "name_en": "fangchenggang",
            "total": 623
        },
        {
            "province": "广西壮族自治区",
            "city": "河池",
            "url": "https://travel.qunar.com/p-cs299836-hechi",
            "name_en": "hechi",
            "total": 1573
        },
        {
            "province": "广西壮族自治区",
            "city": "崇左",
            "url": "https://travel.qunar.com/p-cs299810-chongzuo",
            "name_en": "chongzuo",
            "total": 914
        },
        {
            "province": "广西壮族自治区",
            "city": "来宾",
            "url": "https://travel.qunar.com/p-cs299805-laibin",
            "name_en": "laibin",
            "total": 721
        },
        {
            "province": "广西壮族自治区",
            "city": "贵港",
            "url": "https://travel.qunar.com/p-cs299843-guigang",
            "name_en": "guigang",
            "total": 1227
        },
        {
            "province": "广西壮族自治区",
            "city": "贺州",
            "url": "https://travel.qunar.com/p-cs299842-hezhou",
            "name_en": "hezhou",
            "total": 1044
        },
        {
            "province": "广西壮族自治区",
            "city": "梧州",
            "url": "https://travel.qunar.com/p-cs299837-wuzhou",
            "name_en": "wuzhou",
            "total": 882
        }
    ],
    "广东省": [
        {
            "province": "广东省",
            "city": "广州",
            "url": "https://travel.qunar.com/p-cs300132-guangzhou",
            "name_en": "guangzhou",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "深圳",
            "url": "https://travel.qunar.com/p-cs300118-shenzhen",
            "name_en": "shenzhen",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "珠海",
            "url": "https://travel.qunar.com/p-cs299799-zhuhai",
            "name_en": "zhuhai",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "东莞",
            "url": "https://travel.qunar.com/p-cs299831-dongguan",
            "name_en": "dongguan",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "清远",
            "url": "https://travel.qunar.com/p-cs300119-qingyuan",
            "name_en": "qingyuan",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "佛山",
            "url": "https://travel.qunar.com/p-cs300129-foshan",
            "name_en": "foshan",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "惠州",
            "url": "https://travel.qunar.com/p-cs300106-huizhou",
            "name_en": "huizhou",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "中山",
            "url": "https://travel.qunar.com/p-cs300137-zhongshan",
            "name_en": "zhongshan",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "肇庆",
            "url": "https://travel.qunar.com/p-cs299797-zhaoqing",
            "name_en": "zhaoqing",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "韶关",
            "url": "https://travel.qunar.com/p-cs299791-shaoguan",
            "name_en": "shaoguan",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "河源",
            "url": "https://travel.qunar.com/p-cs300116-heyuan",
            "name_en": "heyuan",
            "total": 1993
        },
        {
            "province": "广东省",
            "city": "江门",
            "url": "https://travel.qunar.com/p-cs300103-jiangmen",
            "name_en": "jiangmen",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "汕头",
            "url": "https://travel.qunar.com/p-cs300096-shantou",
            "name_en": "shantou",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "湛江",
            "url": "https://travel.qunar.com/p-cs300112-zhanjiang",
            "name_en": "zhanjiang",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "潮州",
            "url": "https://travel.qunar.com/p-cs299787-chaozhou",
            "name_en": "chaozhou",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "阳江",
            "url": "https://travel.qunar.com/p-cs299793-yangjiang",
            "name_en": "yangjiang",
            "total": 1391
        },
        {
            "province": "广东省",
            "city": "梅州",
            "url": "https://travel.qunar.com/p-cs300110-meizhou",
            "name_en": "meizhou",
            "total": 662
        },
        {
            "province": "广东省",
            "city": "茂名",
            "url": "https://travel.qunar.com/p-cs299796-maoming",
            "name_en": "maoming",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "汕尾",
            "url": "https://travel.qunar.com/p-cs300099-shanwei",
            "name_en": "shanwei",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "揭阳",
            "url": "https://travel.qunar.com/p-cs300105-jieyang",
            "name_en": "jieyang",
            "total": 2000
        },
        {
            "province": "广东省",
            "city": "云浮",
            "url": "https://travel.qunar.com/p-cs300140-yunfu",
            "name_en": "yunfu",
            "total": 1402
        }
    ],
    "湖南省": [
        {
            "province": "湖南省",
            "city": "张家界",
            "url": "https://travel.qunar.com/p-cs300064-zhangjiajie",
            "name_en": "zhangjiajie",
            "total": 1309
        },
        {
            "province": "湖南省",
            "city": "长沙",
            "url": "https://travel.qunar.com/p-cs300022-changsha",
            "name_en": "changsha",
            "total": 2000
        },
        {
            "province": "湖南省",
            "city": "岳阳",
            "url": "https://travel.qunar.com/p-cs300061-yueyang",
            "name_en": "yueyang",
            "total": 2000
        },
        {
            "province": "湖南省",
            "city": "衡阳",
            "url": "https://travel.qunar.com/p-cs300018-hengyang",
            "name_en": "hengyang",
            "total": 2000
        },
        {
            "province": "湖南省",
            "city": "永州",
            "url": "https://travel.qunar.com/p-cs300066-yongzhou",
            "name_en": "yongzhou",
            "total": 1779
        },
        {
            "province": "湖南省",
            "city": "湘潭",
            "url": "https://travel.qunar.com/p-cs300067-xiangtan",
            "name_en": "xiangtan",
            "total": 1445
        },
        {
            "province": "湖南省",
            "city": "株洲",
            "url": "https://travel.qunar.com/p-cs300065-zhuzhou",
            "name_en": "zhuzhou",
            "total": 1909
        },
        {
            "province": "湖南省",
            "city": "益阳",
            "url": "https://travel.qunar.com/p-cs300017-yiyang",
            "name_en": "yiyang",
            "total": 1175
        },
        {
            "province": "湖南省",
            "city": "邵阳",
            "url": "https://travel.qunar.com/p-cs300023-shaoyang",
            "name_en": "shaoyang",
            "total": 2000
        },
        {
            "province": "湖南省",
            "city": "娄底",
            "url": "https://travel.qunar.com/p-cs300060-loudi",
            "name_en": "loudi",
            "total": 1268
        },
        {
            "province": "湖南省",
            "city": "怀化",
            "url": "https://travel.qunar.com/p-cs300063-huaihua",
            "name_en": "huaihua",
            "total": 1961
        },
        {
            "province": "湖南省",
            "city": "郴州",
            "url": "https://travel.qunar.com/p-cs300020-chenzhou",
            "name_en": "chenzhou",
            "total": 2000
        },
        {
            "province": "湖南省",
            "city": "常德",
            "url": "https://travel.qunar.com/p-cs300062-changde",
            "name_en": "changde",
            "total": 2000
        }
    ],
    "河南省": [
        {
            "province": "河南省",
            "city": "洛阳",
            "url": "https://travel.qunar.com/p-cs299788-luoyang",
            "name_en": "luoyang",
            "total": 908
        },
        {
            "province": "河南省",
            "city": "郑州",
            "url": "https://travel.qunar.com/p-cs299802-zhengzhou",
            "name_en": "zhengzhou",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "开封",
            "url": "https://travel.qunar.com/p-cs300165-kaifeng",
            "name_en": "kaifeng",
            "total": 1609
        },
        {
            "province": "河南省",
            "city": "焦作",
            "url": "https://travel.qunar.com/p-cs299795-jiaozuo",
            "name_en": "jiaozuo",
            "total": 323
        },
        {
            "province": "河南省",
            "city": "南阳",
            "url": "https://travel.qunar.com/p-cs300186-nanyang",
            "name_en": "nanyang",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "安阳",
            "url": "https://travel.qunar.com/p-cs300174-anyang",
            "name_en": "anyang",
            "total": 1765
        },
        {
            "province": "河南省",
            "city": "平顶山",
            "url": "https://travel.qunar.com/p-cs300171-pingdingshan",
            "name_en": "pingdingshan",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "新乡",
            "url": "https://travel.qunar.com/p-cs300167-xinxiang",
            "name_en": "xinxiang",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "商丘",
            "url": "https://travel.qunar.com/p-cs300169-shangqiu",
            "name_en": "shangqiu",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "三门峡",
            "url": "https://travel.qunar.com/p-cs300177-sanmenxia",
            "name_en": "sanmenxia",
            "total": 1355
        },
        {
            "province": "河南省",
            "city": "信阳",
            "url": "https://travel.qunar.com/p-cs300189-xinyang",
            "name_en": "xinyang",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "周口",
            "url": "https://travel.qunar.com/p-cs300170-zhoukou",
            "name_en": "zhoukou",
            "total": 2000
        },
        {
            "province": "河南省",
            "city": "鹤壁",
            "url": "https://travel.qunar.com/p-cs299811-hebi",
            "name_en": "hebi",
            "total": 124
        },
        {
            "province": "河南省",
            "city": "许昌",
            "url": "https://travel.qunar.com/p-cs299798-xuchang",
            "name_en": "xuchang",
            "total": 1679
        },
        {
            "province": "河南省",
            "city": "濮阳",
            "url": "https://travel.qunar.com/p-cs299794-puyang",
            "name_en": "puyang",
            "total": 891
        },
        {
            "province": "河南省",
            "city": "驻马店",
            "url": "https://travel.qunar.com/p-cs299807-zhumadian",
            "name_en": "zhumadian",
            "total": 1732
        },
        {
            "province": "河南省",
            "city": "漯河",
            "url": "https://travel.qunar.com/p-cs299792-luohe",
            "name_en": "luohe",
            "total": 174
        }
    ],
    "湖北省": [
        {
            "province": "湖北省",
            "city": "武汉",
            "url": "https://travel.qunar.com/p-cs300133-wuhan",
            "name_en": "wuhan",
            "total": 2000
        },
        {
            "province": "湖北省",
            "city": "十堰",
            "url": "https://travel.qunar.com/p-cs300095-shiyan",
            "name_en": "shiyan",
            "total": 2000
        },
        {
            "province": "湖北省",
            "city": "宜昌",
            "url": "https://travel.qunar.com/p-cs300138-yichang",
            "name_en": "yichang",
            "total": 2000
        },
        {
            "province": "湖北省",
            "city": "黄石",
            "url": "https://travel.qunar.com/p-cs300058-huangshi",
            "name_en": "huangshi",
            "total": 1481
        },
        {
            "province": "湖北省",
            "city": "咸宁",
            "url": "https://travel.qunar.com/p-cs300101-xianning",
            "name_en": "xianning",
            "total": 1560
        },
        {
            "province": "湖北省",
            "city": "荆门",
            "url": "https://travel.qunar.com/p-cs300124-jingmen",
            "name_en": "jingmen",
            "total": 1284
        },
        {
            "province": "湖北省",
            "city": "黄冈",
            "url": "https://travel.qunar.com/p-cs300056-huanggang",
            "name_en": "huanggang",
            "total": 2000
        },
        {
            "province": "湖北省",
            "city": "孝感",
            "url": "https://travel.qunar.com/p-cs300135-xiaogan",
            "name_en": "xiaogan",
            "total": 1399
        },
        {
            "province": "湖北省",
            "city": "随州",
            "url": "https://travel.qunar.com/p-cs300057-suizhou",
            "name_en": "suizhou",
            "total": 868
        },
        {
            "province": "湖北省",
            "city": "荆州",
            "url": "https://travel.qunar.com/p-cs300127-jingzhou",
            "name_en": "jingzhou",
            "total": 1934
        },
        {
            "province": "湖北省",
            "city": "鄂州",
            "url": "https://travel.qunar.com/p-cs300054-ezhou",
            "name_en": "ezhou",
            "total": 468
        }
    ],
    "四川省": [
        {
            "province": "四川省",
            "city": "成都",
            "url": "https://travel.qunar.com/p-cs300085-chengdu",
            "name_en": "chengdu",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "雅安",
            "url": "https://travel.qunar.com/p-cs300041-yaan",
            "name_en": "yaan",
            "total": 1424
        },
        {
            "province": "四川省",
            "city": "乐山",
            "url": "https://travel.qunar.com/p-cs299892-leshan",
            "name_en": "leshan",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "宜宾",
            "url": "https://travel.qunar.com/p-cs300091-yibin",
            "name_en": "yibin",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "广安",
            "url": "https://travel.qunar.com/p-cs300076-guangan",
            "name_en": "guangan",
            "total": 1610
        },
        {
            "province": "四川省",
            "city": "绵阳",
            "url": "https://travel.qunar.com/p-cs300069-mianyang",
            "name_en": "mianyang",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "自贡",
            "url": "https://travel.qunar.com/p-cs300049-zigong",
            "name_en": "zigong",
            "total": 1348
        },
        {
            "province": "四川省",
            "city": "南充",
            "url": "https://travel.qunar.com/p-cs299902-nanchong",
            "name_en": "nanchong",
            "total": 508
        },
        {
            "province": "四川省",
            "city": "甘孜藏族自治州",
            "url": "https://travel.qunar.com/p-cs300073-ganzizangzuzizhizhou",
            "name_en": "ganzizangzuzizhizhou",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "攀枝花",
            "url": "https://travel.qunar.com/p-cs300072-panzhihua",
            "name_en": "panzhihua",
            "total": 654
        },
        {
            "province": "四川省",
            "city": "广元",
            "url": "https://travel.qunar.com/p-cs300081-guangyuan",
            "name_en": "guangyuan",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "德阳",
            "url": "https://travel.qunar.com/p-cs300084-deyang",
            "name_en": "deyang",
            "total": 1818
        },
        {
            "province": "四川省",
            "city": "泸州",
            "url": "https://travel.qunar.com/p-cs300071-luzhou",
            "name_en": "luzhou",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "遂宁",
            "url": "https://travel.qunar.com/p-cs300044-suining",
            "name_en": "suining",
            "total": 228
        },
        {
            "province": "四川省",
            "city": "眉山",
            "url": "https://travel.qunar.com/p-cs300070-meishan",
            "name_en": "meishan",
            "total": 1944
        },
        {
            "province": "四川省",
            "city": "达州",
            "url": "https://travel.qunar.com/p-cs300045-dazhou",
            "name_en": "dazhou",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "内江",
            "url": "https://travel.qunar.com/p-cs299894-neijiang",
            "name_en": "neijiang",
            "total": 1781
        },
        {
            "province": "四川省",
            "city": "巴中",
            "url": "https://travel.qunar.com/p-cs300080-bazhong",
            "name_en": "bazhong",
            "total": 2000
        },
        {
            "province": "四川省",
            "city": "资阳",
            "url": "https://travel.qunar.com/p-cs300046-ziyang",
            "name_en": "ziyang",
            "total": 1490
        }
    ],
    "云南省": [
        {
            "province": "云南省",
            "city": "丽江",
            "url": "https://travel.qunar.com/p-cs300079-lijiang",
            "name_en": "lijiang",
            "total": 1677
        },
        {
            "province": "云南省",
            "city": "昆明",
            "url": "https://travel.qunar.com/p-cs300088-kunming",
            "name_en": "kunming",
            "total": 2000
        },
        {
            "province": "云南省",
            "city": "保山",
            "url": "https://travel.qunar.com/p-cs300078-baoshan",
            "name_en": "baoshan",
            "total": 2000
        },
        {
            "province": "云南省",
            "city": "玉溪",
            "url": "https://travel.qunar.com/p-cs299816-yuxi",
            "name_en": "yuxi",
            "total": 1776
        },
        {
            "province": "云南省",
            "city": "曲靖",
            "url": "https://travel.qunar.com/p-cs300050-qujing",
            "name_en": "qujing",
            "total": 2000
        },
        {
            "province": "云南省",
            "city": "临沧",
            "url": "https://travel.qunar.com/p-cs299858-lincang",
            "name_en": "lincang",
            "total": 1207
        },
        {
            "province": "云南省",
            "city": "昭通",
            "url": "https://travel.qunar.com/p-cs300052-zhaotong",
            "name_en": "zhaotong",
            "total": 1238
        },
        {
            "province": "云南省",
            "city": "普洱",
            "url": "https://travel.qunar.com/p-cs298393-puer",
            "name_en": "puer",
            "total": 2000
        }
    ],
    "陕西省": [
        {
            "province": "陕西省",
            "city": "西安",
            "url": "https://travel.qunar.com/p-cs300100-xian",
            "name_en": "xian",
            "total": 2000
        },
        {
            "province": "陕西省",
            "city": "安康",
            "url": "https://travel.qunar.com/p-cs300196-ankang",
            "name_en": "ankang",
            "total": 2000
        },
        {
            "province": "陕西省",
            "city": "渭南",
            "url": "https://travel.qunar.com/p-cs300102-weinan",
            "name_en": "weinan",
            "total": 2000
        },
        {
            "province": "陕西省",
            "city": "延安",
            "url": "https://travel.qunar.com/p-cs300083-yanan",
            "name_en": "yanan",
            "total": 1712
        },
        {
            "province": "陕西省",
            "city": "汉中",
            "url": "https://travel.qunar.com/p-cs300077-hanzhong",
            "name_en": "hanzhong",
            "total": 2000
        },
        {
            "province": "陕西省",
            "city": "咸阳",
            "url": "https://travel.qunar.com/p-cs300192-xianyang",
            "name_en": "xianyang",
            "total": 2000
        },
        {
            "province": "陕西省",
            "city": "宝鸡",
            "url": "https://travel.qunar.com/p-cs300089-baoji",
            "name_en": "baoji",
            "total": 2000
        },
        {
            "province": "陕西省",
            "city": "商洛",
            "url": "https://travel.qunar.com/p-cs300197-shangluo",
            "name_en": "shangluo",
            "total": 278
        },
        {
            "province": "陕西省",
            "city": "铜川",
            "url": "https://travel.qunar.com/p-cs300111-tongchuan",
            "name_en": "tongchuan",
            "total": 393
        }
    ],
    "甘肃省": [
        {
            "province": "甘肃省",
            "city": "天水",
            "url": "https://travel.qunar.com/p-cs299900-tianshui",
            "name_en": "tianshui",
            "total": 1450
        },
        {
            "province": "甘肃省",
            "city": "嘉峪关",
            "url": "https://travel.qunar.com/p-cs299901-jiayuguan",
            "name_en": "jiayuguan",
            "total": 343
        },
        {
            "province": "甘肃省",
            "city": "酒泉",
            "url": "https://travel.qunar.com/p-cs299904-jiuquan",
            "name_en": "jiuquan",
            "total": 1805
        },
        {
            "province": "甘肃省",
            "city": "张掖",
            "url": "https://travel.qunar.com/p-cs299893-zhangye",
            "name_en": "zhangye",
            "total": 1529
        },
        {
            "province": "甘肃省",
            "city": "武威",
            "url": "https://travel.qunar.com/p-cs299908-wuwei",
            "name_en": "wuwei",
            "total": 1077
        },
        {
            "province": "甘肃省",
            "city": "平凉",
            "url": "https://travel.qunar.com/p-cs299896-pingliang",
            "name_en": "pingliang",
            "total": 817
        },
        {
            "province": "甘肃省",
            "city": "陇南",
            "url": "https://travel.qunar.com/p-cs299903-longnan",
            "name_en": "longnan",
            "total": 253
        },
        {
            "province": "甘肃省",
            "city": "定西",
            "url": "https://travel.qunar.com/p-cs299899-dingxi",
            "name_en": "dingxi",
            "total": 1034
        },
        {
            "province": "甘肃省",
            "city": "庆阳",
            "url": "https://travel.qunar.com/p-cs299895-qingyang",
            "name_en": "qingyang",
            "total": 781
        },
        {
            "province": "甘肃省",
            "city": "金昌",
            "url": "https://travel.qunar.com/p-cs299905-jinchang",
            "name_en": "jinchang",
            "total": 366
        },
        {
            "province": "甘肃省",
            "city": "白银",
            "url": "https://travel.qunar.com/p-cs299906-baiyin",
            "name_en": "baiyin",
            "total": 703
        },
        {
            "province": "甘肃省",
            "city": "兰州",
            "url": "https://travel.qunar.com/p-cs300026-lanzhou",
            "name_en": "lanzhou",
            "total": 2000
        }
    ],
    "新疆维吾尔自治区": [
        {
            "province": "新疆维吾尔自治区",
            "city": "乌鲁木齐",
            "url": "https://travel.qunar.com/p-cs299846-wulumuqi",
            "name_en": "wulumuqi",
            "total": 1405
        },
        {
            "province": "新疆维吾尔自治区",
            "city": "克拉玛依",
            "url": "https://travel.qunar.com/p-cs299848-kelamayi",
            "name_en": "kelamayi",
            "total": 316
        }
    ],
    "贵州省": [
        {
            "province": "贵州省",
            "city": "贵阳",
            "url": "https://travel.qunar.com/p-cs299856-guiyang",
            "name_en": "guiyang",
            "total": 2000
        },
        {
            "province": "贵州省",
            "city": "遵义",
            "url": "https://travel.qunar.com/p-cs299854-zunyi",
            "name_en": "zunyi",
            "total": 2000
        },
        {
            "province": "贵州省",
            "city": "安顺",
            "url": "https://travel.qunar.com/p-cs299852-anshun",
            "name_en": "anshun",
            "total": 1513
        },
        {
            "province": "贵州省",
            "city": "六盘水",
            "url": "https://travel.qunar.com/p-cs299832-liupanshui",
            "name_en": "liupanshui",
            "total": 167
        }
    ],
    "宁夏回族自治区": [
        {
            "province": "宁夏回族自治区",
            "city": "银川",
            "url": "https://travel.qunar.com/p-cs300033-yinchuan",
            "name_en": "yinchuan",
            "total": 2000
        },
        {
            "province": "宁夏回族自治区",
            "city": "中卫",
            "url": "https://travel.qunar.com/p-cs300040-zhongwei",
            "name_en": "zhongwei",
            "total": 897
        },
        {
            "province": "宁夏回族自治区",
            "city": "固原",
            "url": "https://travel.qunar.com/p-cs300037-guyuan",
            "name_en": "guyuan",
            "total": 717
        },
        {
            "province": "宁夏回族自治区",
            "city": "吴忠",
            "url": "https://travel.qunar.com/p-cs300036-wuzhong",
            "name_en": "wuzhong",
            "total": 740
        },
        {
            "province": "宁夏回族自治区",
            "city": "石嘴山",
            "url": "https://travel.qunar.com/p-cs300034-shizuishan",
            "name_en": "shizuishan",
            "total": 553
        }
    ],
    "青海省": [
        {
            "province": "青海省",
            "city": "西宁",
            "url": "https://travel.qunar.com/p-cs300158-xining",
            "name_en": "xining",
            "total": 1396
        },
        {
            "province": "青海省",
            "city": "海南藏族自治州",
            "url": "https://travel.qunar.com/p-cs299214-hainanzangzuzizhizhou",
            "name_en": "hainanzangzuzizhizhou",
            "total": 1095
        }
    ],
    "西藏自治区": [
        {
            "province": "西藏自治区",
            "city": "拉萨",
            "url": "https://travel.qunar.com/p-cs299809-lasa",
            "name_en": "lasa",
            "total": 1724
        }
    ]
}