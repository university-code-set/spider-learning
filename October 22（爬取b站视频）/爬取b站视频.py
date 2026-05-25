import requests
import re
from pprint import pprint
import subprocess
import os
from queue import Queue
from threading import Thread

# up主uid
uid = 26077555
# 创建队列
q = Queue(50)
# 定义json数据
null = None
false = False
true = True
headers = {
    'referer': 'https://space.bilibili.com',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
}

def Video_Main(page):
    """获取每个视频的主页"""
    # 获取json数据的url
    url = f'https://api.bilibili.com/x/space/arc/search?mid={uid}&ps=30&tid=0&pn={page}&keyword=&order=pubdate&order_avoided=true&jsonp=jsonp'
    response = requests.get(url, headers=headers)
    json_data = response.json()['data']['list']['vlist']
    for i in json_data:
        # 视频/音乐名字
        name = i['title']
        # 视频id
        video_id = i['bvid']
        # 调用解析数据函数
        parse(name, video_id)


def parse(name, video_id):
    """获取视频和音频的链接"""
    # 请求视频主页
    response_video_page = requests.get(f"https://www.bilibili.com/video/{video_id}", headers=headers)
    # 解析json文件
    json_data = eval(re.findall('<script>window.__playinfo__=(.*?)</script>', response_video_page.text)[0])
    # 视频链接
    video_url = json_data['data']['dash']['video'][0]['backupUrl'][0]
    # 背景音乐链接
    music_url = json_data['data']['dash']['audio'][0]['backupUrl'][0]
    # 加入队列
    q.put([name, video_url, music_url])


def Download_Video():
    """下载音频和视频"""
    while True:
        data = q.get(timeout=3)
        # 视频名字
        name = data[0]
        # 视频url
        video_url = data[1]
        # 音频url
        music_url = data[2]
        print(f"当前队列数:{q.qsize()}")
        try:
            # print(name)
            # 请求视频
            response_video = requests.get(video_url, headers=headers, stream=True)
            # 保存视频
            with open(f"D:\爬虫\October 22（爬取b站视频）\process\{name}.mp4", "wb") as f_video:
                for i in response_video.iter_content(chunk_size=1024):# 每秒写入1MB
                    f_video.write(i)
            # 请求背景音乐
            response_music = requests.get(music_url, headers=headers, stream=True)
            # 保存背景音乐
            with open(f"D:\爬虫\October 22（爬取b站视频）\process\{name}.mp3", "wb") as f_music:
                for i in response_music.iter_content(chunk_size=1024):# 每秒写入1MB
                    f_music.write(i)
            # 调用合成视频函数
            combine(name)
        except:
            break

def combine(name):
    """将音频和视频合成一个完整的视频"""
    # 将单独的视频、音频合并成一个完整的视频
    cmd = f"ffmpeg.exe -i process\\{name}.mp4 -i process\\{name}.mp3 -acodec copy -vcodec copy video\\{name}.mp4"
    subprocess.run(cmd, shell=True)
    # 删除音频
    os.remove(f"D:\爬虫\October 22（爬取b站视频）\process\{name}.mp3")
    # 删除视频
    os.remove(f"D:\爬虫\October 22（爬取b站视频）\process\{name}.mp4")
    print(f"{name}保存成功")


for page in range(1, 4):
    t1 = Thread(target=Video_Main, args=(page,))
    t1.start()

for j in range(10):
    t2 = Thread(target=Download_Video)
    t2.start()
