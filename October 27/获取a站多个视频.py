import requests
import re
from lxml import etree
from pprint import pprint
from queue import Queue
from json import loads
from threading import Thread
from hashlib import md5

uid = 62541770
page = 1
q = Queue(50)
m = md5()
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
}
def get_href(page):
    url = f'https://www.acfun.cn/u/{uid}?quickViewId=ac-space-video-list&reqID=2&ajaxpipe=1&type=video&order=newest&page={page}&pageSize=20&t=1666861494926'
    response = requests.get(url, headers=headers)
    href = re.findall('<a href=\\\\"(.*?)\\\\" target=\\\\"_blank\\\\" class=\\\\"ac-space-video weblog-item\\\\" data-wbinfo=.*?>', response.text, re.S)
    for i in href:
        get_m3u8_url('https://www.acfun.cn' + i)


def get_m3u8_url(url):
    response_video_page = requests.get(url, headers=headers)
    json_data = loads(re.findall('window.pageInfo = window.videoInfo =(.*?);', response_video_page.text, re.S)[0])
    m3u8_url = loads(json_data['currentVideoInfo']['ksPlayJson'])['adaptationSet'][0]['representation'][0]['backupUrl'][0]
    q.put(m3u8_url)

def save_video():
    while True:
        try:
            m3u8_url = q.get(timeout=3)
            # print(m3u8_url)
            m.update(m3u8_url.encode('utf-8'))
            name = m.hexdigest()
            response_m3u8 = requests.get(m3u8_url)
            for a in response_m3u8.text.splitlines():
                if "?" in a:
                    response_video = requests.get('https://tx-safety-video.acfun.cn/mediacloud/acfun/acfun_video/' + a)

                    with open(fr'D:\爬虫\October 27\video\{name}.mp4', "ab") as f:
                        f.write(response_video.content)
            print(f"{name}保存成功")
        except:
            break

for page in range(1, 3):
    t1 = Thread(target=get_href, args=(page,))
    t1.start()

for download in range(10):
    t2 = Thread(target=save_video)
    t2.start()