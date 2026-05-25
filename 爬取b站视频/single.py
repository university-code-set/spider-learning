import requests
import re
import json
import jsonpath
import subprocess
import os
from spider.spider import rand_headers


class Single(object):
    def __init__(self):
        self.headers = {
            'cookie': "buvid3=3EA531AE-ACFC-88F9-FFAE-DA4F7E8B94DC37135infoc; b_nut=1670227337; _uuid=9AA87C22-10A58-22F5-3154-87DE1A419E6637662infoc; buvid4=51CE72CF-CC14-73E4-0F26-784F7AC6B82238793-022120516-s9/H7FDlb1L+EqD9saAFZw%3D%3D; i-wanna-go-back=-1; nostalgia_conf=-1; CURRENT_FNVAL=4048; rpdid=|(umRY)u~R|J0J'uY~|km|JJ~; fingerprint=6877db9732e5e8b52bf55604a581ade7; buvid_fp_plain=undefined; buvid_fp=6877db9732e5e8b52bf55604a581ade7; b_ut=5; hit-new-style-dyn=0; hit-dyn-v2=1; is-2022-channel=1; DedeUserID=543898185; DedeUserID__ckMd5=5db3c057284ff59b; CURRENT_QUALITY=80; bp_video_offset_543898185=757643634385354800; SESSDATA=87e71612%2C1691309179%2C16d8f%2A22; bili_jct=6c22e8f2b99774e0e449cce9a353f758; innersign=1; sid=51z5tgiu; b_lsid=7AEEE3107_1862F191F41; PVID=4",
            'referer': 'https://www.bilibili.com/all'
        }
        self.headers.update(rand_headers())

    def download(self, video_id):
        url = f'https://www.bilibili.com/video/{video_id}'
        response = requests.get(url, headers=self.headers)
        print(1)
        name = re.findall('<title data-vue-meta="true">(.*?)</title>', response.text)[0]
        name = self.get_video_name(name)
        json_data = json.loads(re.findall('<script>window.__playinfo__=(.*?)</script>', response.text, re.S)[0])
        # 视频链接
        video_url = jsonpath.jsonpath(json_data, '$..video')[0][0]['backupUrl'][0]
        # 音频链接
        audio_url = jsonpath.jsonpath(json_data, '$..audio')[0][0]['backupUrl'][0]
        # 调用保存文件函数
        self.save_file(name, video_url, audio_url)

    def save_file(self, name, video_url, audio_url):
        """保存无声音视频和音频"""
        video_response = requests.get(video_url, headers=self.headers)
        with open(f'process/{name}.mp4', 'wb') as f:
            f.write(video_response.content)
        print("视频保存成功（无声音）")
        audio_response = requests.get(audio_url, headers=self.headers)
        with open(f'process/{name}.mp3', 'wb') as f:
            f.write(audio_response.content)
        print("音频保存成功")
        self.combine(name)  # 合并下载好的视频和音频

    @staticmethod
    def combine(name):
        """合并视频和音频"""
        print("正在将视频和音频合并……")
        cmd = rf"ffmpeg.exe -i process\{name}.mp4 -i process\{name}.mp3 -acodec copy -vcodec copy video\{name}.mp4"
        subprocess.run(cmd, shell=True)
        print(f"{name} 保存成功")
        # 视频下载成功后删除原有视频和音频
        os.remove(rf'process\{name}.mp3')
        os.remove(rf'process\{name}.mp4')

    @staticmethod
    def get_video_name(current_name):
        """替换视频名字的特殊符号为空格"""
        name = re.sub(r'[/\\?*"<>|【】]', ' ', current_name)
        return name

    def __str__(self):
        return "该类用于下载单个b站视频"


# c = Single()
# c.download('BV1Vg411n7kD')
