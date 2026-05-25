"""
针对爬虫程序做出的函数封装：
format_headers  用于格式化请求头
rand_headers  用于生成随机请求头
"""
import re
from fake_useragent import FakeUserAgent  # pip install fake_useragent


def format_headers(data):
    """
    针对请求头做出的格式化函数
    :param data: 需要格式化的请求头字符串
    :return: 格式化以后的请求头
    """
    format_data = {}  # 存放格式化以后的数据
    data_lines = data[1:-1].splitlines()
    for items in data_lines:
        items = items.strip()
        if items != '':
            key, value = re.findall(r"(.*): (.*)", items)[0]
            if key[0] == ':':
                key = key[1:]
            format_data[key] = value

    return format_data  # 返回格式化以后的数据


def rand_headers():
    """
    随机生成请求头（字典格式）
    如若想添加至另一个字典里，那么就 另一个字典名.update(headers)即可，如 dict1.update(headers)
    """
    agent = FakeUserAgent()
    headers = {'User-Agent': agent.random}

    return headers  # 字典格式
