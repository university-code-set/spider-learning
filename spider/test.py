import requests
from urllib.request import urlretrieve
from concurrent.futures import ThreadPoolExecutor
import sys
import os
import re
#
# def download(video_url):
#     name = video_url.split('/')[-1]
#     if 'video' not in os.listdir():
#         os.mkdir('video')
#
#     urlretrieve(video_url, f'video/{name}')
#     print(name, "下载完成")
#
#
# threads = ThreadPoolExecutor(16)
#
# url = 'https://aliyun.shpina.top/ffcache/20221027/2370_77b8eb4e/index.m3u8'
# response = requests.get(url)
#
# # urls = [content for content in response.text.splitlines() if 'ts' in content]
# # print(urls)
# for content in response.text.splitlines():
#     if 'ts' in content:
#         threads.submit(download, content)



def combine():
    video = open('video/video.mp4', 'ab+')
    files_list = os.listdir('video')
    for file in files_list:
        with open(f'video/{file}', 'rb') as f:
            video.write(f.read())
        os.remove(f'video/{file}')
    video.close()

combine()
#     print("视频下载完毕")

# threads.shutdown(wait=True)

# data = '9b987776701002531.ts'
# name = re.findall('.*([0-9]{4}.ts)', data)[0]
# print(name)

