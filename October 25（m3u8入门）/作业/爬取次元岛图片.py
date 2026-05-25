import hashlib

import requests
import re
from lxml import etree
from queue import Queue
from threading import Thread


q = Queue(100)
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}

def get_image_page(page):
    # 从网站主页获取图片主页面url
    url_page = f'http://ciyuandao.com/photo/list/0-4-{page}'
    response_page = requests.get(url_page, headers=headers)
    html_data = etree.HTML(response_page.text)
    for i in html_data.xpath('/html/body/div[2]/div[3]/ul/li/a/@href'):
        # 调用函数并传参
        get_image_url('http://ciyuandao.com' + i)

def get_image_url(image_page_url):
    image_page_response = requests.get(image_page_url, headers=headers)
    html = etree.HTML(image_page_response.text)
    # 获取各个图片的链接
    image_url = html.xpath('/html/body/div[2]/div[1]/div[1]/div[3]/p/a/img/@src')
    # 迭代并加入队列
    for url in image_url:
        q.put(url)

def save_image():
    while True:
        try:
            data = q.get(timeout=3)
            m = hashlib.md5()
            m.update(data.encode('utf-8'))
            name = m.hexdigest()
            response_image = requests.get(data, headers=headers)
            with open(f"D:\爬虫\October 25（m3u8入门）\作业\image\{name}.jpg", "wb") as f:
                f.write(response_image.content)
            print(f"{name}保存成功")
        except:
            break





for page in range(1, 4):
    t1 = Thread(target=get_image_page, args=(page,))
    t1.start()

for i in range(10):
    t2 = Thread(target=save_image)
    t2.start()


