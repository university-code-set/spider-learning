import os
import requests
import re
import pymysql
from queue import Queue
from concurrent.futures import ThreadPoolExecutor
from spider.spider import rand_headers
from lxml import etree
import time
import random


class Pistachio(object):
    def __init__(self):
        # 创建队列
        self.q1 = Queue(500)
        self.q2 = Queue(500)
        # 连接数据库
        self.db = pymysql.connect(user="root", password='000000', host="localhost", database="douguo_data")
        self.cursor = self.db.cursor()

    def get_type(self):
        """该函数用于获取每个菜的分类的链接"""
        flag = 0
        url = 'https://www.douguo.com/fenlei'
        headers = rand_headers()  # 每次请求随机生成请求头
        response = requests.get(url, headers=headers)
        # 菜的种类名
        kind_list = re.findall('<a  href=".*?" title=".*?" target="_blank">(.*?)</a>', response.text)
        # 每种菜的链接
        href_list = re.findall('<a  href="(.*?)" title=".*?" target="_blank">.*?</a>', response.text)
        for i in href_list:
            for page in range(0, 201, 20):
                self.q1.put(['http://www.douguo.com' + i + f'/0/{page}', kind_list[flag]])  # 将链接加入队列
            flag += 1

    def get_food_url(self):
        """该函数对各个菜的分类的链接进行请求"""
        while True:
            try:
                headers = rand_headers()  # 随机生成请求头
                data = self.q1.get(timeout=3)
                url = data[0]  # 链接
                kind = data[1]  # 菜的类别
                response = requests.get(url, headers=headers)
                # 获取具体的菜的链接
                food_href = re.findall('<a class="cookname text-lips " href="(.*?)" target="_blank">.*?</a>', response.text)
                for i in food_href:
                    self.q2.put(['http://www.douguo.com' + i, kind])
            except:
                break

    def get_food_info(self):
        """该函数用于获取菜的详细信息"""
        while True:
            try:
                headers = rand_headers()  # 每次请求随机生成请求头
                data = self.q2.get(timeout=3)
                # 链接
                url = data[0]
                # 用料列表
                materials_list = []
                # 菜的类别
                kind = data[1]
                response = requests.get(url=url, headers=headers)
                html_data = etree.HTML(response.text)
                # 菜名
                name = re.findall('<h1 class="title text-lips"  style="display: inline-block">(.*?)</h1>', response.text)[0]
                # 作者
                author = re.findall('<a class="nickname text-lips" href=".*?" target="_blank">(.*?)</a>', response.text)[0]
                # 浏览量
                view = html_data.xpath('//*[@id="left"]/div[2]/div[2]/span[1]/text()')[0]
                # 收藏量
                collection = html_data.xpath('//*[@id="left"]/div[2]/div[2]/span[2]/text()')[0]
                # 用料
                food = re.findall('<span class="scname"><a href=".*?" target="_blank">(.*?)</a></span>', response.text)
                # 用料大致量
                food_number = re.findall("<span class='right scnum'>(.*?)</span>", response.text)
                for i in range(len(food)):
                    materials_list.append({food[i]: food_number[i]})
                print(name, author, view, collection, materials_list, kind)
                # self.save_data(name, author, view, collection, materials_list, kind)
            except:
                break

    def save_data(self, name, author, view, collection, material, kind):
        """保存数据"""
        material = str(material).replace('[', '').replace(']', '').replace("'", '').replace("{", '').replace("}", '')
        sql = "insert into data(菜名, 作者, 收藏量, 浏览量, 用料, 分类) values (%s, %s, %s, %s, %s, %s)"
        self.cursor.execute(sql, (name, author, view, collection, material, kind))

        try:
            self.db.commit()
            print("保存成功！")

        except Exception as e:
            print("失败", e)
            self.db.rollback()

    def start(self):
        """该方法用于调用类里面的各个方法"""
        # 创建线程池
        p1 = ThreadPoolExecutor(12)
        p2 = ThreadPoolExecutor(7)

        p1.submit(self.get_type)

        for a in range(8):
            p2.submit(self.get_food_url)

        for count in range(10):
            p1.submit(self.get_food_info)

        p1.shutdown(True)
        p2.shutdown(True)


p = Pistachio()
p.start()