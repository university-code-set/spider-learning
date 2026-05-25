import requests
import execjs  # pip install PyExecJS
import re
from urllib.request import urlretrieve
from spider.spider import rand_headers, format_headers


class WangYiYunMusic:
    def __init__(self, song_url):
        self.song_url = song_url
        self.api_url = 'https://music.163.com/weapi/song/enhance/player/url/v1?csrf_token='
        self.headers = {
            'referer': 'https://music.163.com/'
        }
        self.headers.update(rand_headers())

    def get_song_title(self):
        """获取歌曲标题"""
        format_url = ''
        for i in self.song_url.split('/'):
            if i != '#':
                format_url += i + '/'
        format_url = format_url[:-1]  # 正确的歌曲主页url
        html = requests.get(format_url, headers=self.headers).text
        title = re.findall('<title>(.*?)</title>', html)[0]
        return title

    def struct_parameters(self):
        """构造表单信息"""
        with open('wyy.js', 'r', encoding='utf-8') as f:
            js_data = f.read()

        song_id = self.song_url.split('=')[-1]  # 获取歌曲id
        d = {"ids": f'[{song_id}]', "level": "standard", "encodeType": "aac", "csrf_token": ""}  # 构造js函数参数
        js_code = execjs.compile(js_data)
        results = js_code.call('main', str(d))  # 调用js函数接收返回值

        data = f'''
            params: {results['encText']}
            encSecKey: {results['encSecKey']}
        '''
        data = format_headers(data)
        return data

    def download(self):
        """下载歌曲"""
        data = self.struct_parameters()
        json_data = requests.post(self.api_url, headers=self.headers, data=data).json()
        song_url = json_data['data'][0]['url']  # 获取歌曲链接
        title = self.get_song_title()  # 歌曲标题
        urlretrieve(song_url, f'songs/{title}.mp3')
        print(f"{title} <--下载成功")


if __name__ == '__main__':
    url = 'https://music.163.com/#/song?id=1482867143'
    w = WangYiYunMusic(url)
    w.download()
