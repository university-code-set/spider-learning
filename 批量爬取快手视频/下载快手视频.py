import requests
import json
import re
import os
from spider.spider import rand_headers
from jsonpath import jsonpath
from urllib.request import urlretrieve
from concurrent.futures import ThreadPoolExecutor


class KuaiShou(object):
    def __init__(self, uid):
        self.url = 'https://www.kuaishou.com/graphql'
        self.uid = uid  # 作者id
        self.p = ThreadPoolExecutor(12)
        self.headers = {
            'Cookie': 'kpf=PC_WEB; clientid=3; client_key=65890b29; didv=1671802036070; '
                      'did=web_d2824c1148c9503562da6006d72de557; clientid=3; kpn=GAME_ZONE; _did=web_90025606259469BB; '
                      'kpn=KUAISHOU_VISION; userId=1401860069; '
                      'kuaishou.server.web_st=ChZrdWFpc2hvdS5zZXJ2ZXIud2ViLnN0EqABDdOebC9y8M8SZQ_PexzE2kQ5ONm'
                      'UsoImUNsxcFkOJaD4ruYDP_QhhBck3Uy1irNv9KlS_NepEgFXKtZ6nUUL-DGMfAYz8LfzYK4HA-T5QQjcPrFv0V7dXVMwCOi'
                      'rvxw_NdRPa4001u_sAsAfkGlL7R5t1k4GdNU6RXBlwDK1cV4h35r2tpPjnIDLM29w66mEkAhp6BWZs2xEPrGfCMn8mBoS-1R'
                      'j5-IBBNoxoIePYcxZFs4oIiDz11KQqMbsLy5weCTPko259i-Zqmtk3-nacC1JgXtdqygFMAE; kuaishou.server.web_ph'
                      '=7e30d73a7f1f95ba6245b5fee22f2600b771',
            'content-type': 'application/json'
        }
        self.data = {
            'operationName': "visionProfilePhotoList",
            'query': "fragment photoContent on PhotoEntity {\n  id\n  duration\n  caption\n  originCaption\n  "
                     "likeCount\n  viewCount\n  realLikeCount\n  coverUrl\n  photoUrl\n  photoH265Url\n  manifest\n  "
                     "manifestH265\n  videoResource\n  coverUrls {\n    url\n    __typename\n  }\n  timestamp\n  "
                     "expTag\n  animatedCoverUrl\n  distance\n  videoRatio\n  liked\n  stereoType\n  "
                     "profileUserTopPhoto\n  musicBlocked\n  __typename\n}\n\nfragment feedContent on Feed "
                     "{\n  type\n  "
                     "author {\n    id\n    name\n    headerUrl\n    following\n    headerUrls {\n      url\n      "
                     "__typename\n    }\n    __typename\n  }\n  photo {\n    ...photoContent\n    __typename\n  }\n  "
                     "canAddComment\n  llsid\n  status\n  currentPcursor\n  tags {\n    type\n    name\n    "
                     "__typename\n  }\n  __typename\n}\n\nquery visionProfilePhotoList($pcursor: String, "
                     "$userId: String, $page: String, $webPageArea: String) {\n  visionProfilePhotoList(pcursor: "
                     "$pcursor, userId: $userId, page: $page, webPageArea: $webPageArea) {\n    result\n    llsid\n    "
                     "webPageArea\n    feeds {\n      ...feedContent\n      __typename\n    }\n    hostName\n    "
                     "pcursor\n    __typename\n  }\n}",
            'variables': {
                'userId': self.uid,
                'pcursor': '',
                'page': "profile"
            }
        }
        if self.uid not in os.listdir('video'):
            os.mkdir(f'video/{self.uid}')

    def main(self):
        """对用户主页发起请求获取视频信息并调用子函数保存视频"""
        self.headers.update(rand_headers())
        response = requests.post(self.url, headers=self.headers, data=json.dumps(self.data))
        json_data = response.json()['data']['visionProfilePhotoList']['feeds']
        self.data['variables']['pcursor'] = self.get_current_cursor(response)  # 更新游标
        for _data in json_data:
            video_url = _data['photo']['videoResource']['h264']['adaptationSet'][0]['representation'][0]['backupUrl'][0]
            video_name = self.get_video_name(_data['photo']['caption'])
            video_id = _data['photo']['id']
            self.p.submit(self.download, video_name, video_url, video_id)  # 多线程下载视频

    @staticmethod
    def get_current_cursor(response):
        """获取下一个视频的游标"""
        pcursor = jsonpath(response.json(), '$..pcursor')[0]
        return pcursor

    def download(self, name, url, vid):
        """保存视频"""
        urlretrieve(url, f'video/{self.uid}/{name}{vid}.mp4')  # 在视频名字的末尾加上视频的id，防止重名
        print(f"{name} <—下载成功")

    @staticmethod
    def get_video_name(current_name):
        """替换视频名字的特殊符号为空格"""
        name = re.sub(r'[/\\?*"<>|]', ' ', current_name)
        return name

    def start(self):
        """启动类"""
        sum_counts = int(input("请输入你要下载的视频数量（20的倍数）："))  # 20的倍数，不够20的也写20
        # sum_counts = 20
        page = sum_counts / 20
        while page > 0:
            self.main()
            page -= 1

    def __del__(self):
        self.p.shutdown(True)
        print("\n所有任务执行完毕！")


if __name__ == '__main__':
    author_url = 'https://www.kuaishou.com/profile/3x37z2v4s8giwz6'  # 作者主页链接
    author_id = author_url.split('/')[-1]
    k = KuaiShou(author_id)  # 传入作者id
    k.start()
