import requests
from single import Single
from concurrent.futures import ThreadPoolExecutor


class Many(Single):  # 继承下载单个视频类
    def __init__(self, author_id):
        super().__init__()  # 调用父类init方法
        self.author_id = author_id
        self.p = ThreadPoolExecutor(15)  # 创建线程池，最大并发数为15

    def downloads(self, page):
        """下载多个视频"""
        url = f'https://api.bilibili.com/x/space/wbi/arc/search'
        data = {
            'mid': self.author_id,
            'ps': 30,
            'tid': 0,
            'pn': page,
            'order': 'pubdate',
            'order_avoided': 'true',
        }
        response = requests.get(url, headers=self.headers, params=data)
        for i in response.json()['data']['list']['vlist']:
            self.p.submit(self.download, i['bvid'])
        self.p.shutdown(wait=True)

    def __str__(self):
        return "该类用于下载b站多个视频"
