import requests
import re
from urllib.request import urlretrieve
from spider.spider import rand_headers, format_headers


class UrlDownload:
    @staticmethod
    def get_song_name(page_url):
        """获取歌曲标题"""
        html = requests.get(page_url).text
        title = re.findall('<title>(.*?)_单曲在线试听_酷我音乐</title>', html)[0]
        return title

    def download(self, song_id):
        """下载音乐"""
        print('歌曲正在下载中……')
        page_url = f'https://www.kuwo.cn/play_detail/{song_id}'  # 歌曲主页
        url = 'https://www.kuwo.cn/api/v1/www/music/playUrl'  # 歌曲api
        params = {
            'mid': song_id,
            'type': 'convert_url3',  # 下载付费音乐的关键
            'httpsStatus': 1,
            'reqId': 'cf216040-e50d-11ed-861d-359fed67c834'
        }
        json_data = requests.get(url, params=params).json()
        song_url = json_data['data']['url']  # 获取歌曲链接
        title = self.get_song_name(page_url)  # 歌曲标题
        urlretrieve(song_url, f'songs/{title}.mp3')
        print(f"{title}  <--下载成功！")

    def __str__(self):
        return '链接下载歌曲'


class SearchDownload(UrlDownload):
    def __init__(self, key):
        self.songs_datas = []  # 储存搜索列表歌曲信息
        self.search_api_url = 'https://www.kuwo.cn/api/www/search/searchMusicBykeyWord'
        params = f"""
            key: {key}
            pn: 1
            rn: 20
            httpsStatus: 1
        """
        self.headers = {
            'Cookie': '_ga=GA1.2.1148654427.1670477561; Hm_lvt_cdb524f42f0ce19b169a8071123a4797=1689861519; _gid=GA1.2.791444573.1689861521; _gat=1; Hm_lpvt_cdb524f42f0ce19b169a8071123a4797=1689861662; _ga_ETPBRPM9ML=GS1.2.1689861522.1.1.1689861661.55.0.0; Hm_Iuvt_cdb524f42f0ce19b169b8072123a4727=zdDx7EpN3GeZziY7783mGR7myPnmsWin',
            'Host': 'www.kuwo.cn',
            'Referer': 'https://www.kuwo.cn',
            'Secret': '3f3d1835bdcfbf4fcc6baa05e09efcb96a82b7dfc5836bf2333d7fb59cd4650d0026f590'
        }
        self.params = format_headers(params)
        self.params['pn'] = int(self.params['pn'])
        self.headers.update(rand_headers())

    def show_songs_info(self):
        """显示搜索列表歌曲信息"""
        json_data = requests.get(self.search_api_url, headers=self.headers, params=self.params).json()
        flag = 1
        while json_data['data']['list']:
            for data in json_data['data']['list']:
                print(f'序号：{flag}\t'
                      f'歌名：{data["name"]}\t'
                      f'歌手：{data["artist"]}\t'
                      f'专辑：{data["album"]}\t'
                      f'歌曲id：{data["rid"]}')
                self.songs_datas.append(data["rid"])
                flag += 1  # 序号+1
            self.params['pn'] += 1  # 页数+1
            json_data = requests.get(self.search_api_url, headers=self.headers, params=self.params).json()

    def main(self):
        self.show_songs_info()
        user_choice = int(input('\n请选择你要下载的歌曲对应的序号：'))
        self.download(self.songs_datas[user_choice - 1])  # 调用父类下载方法

    def __str__(self):
        return '搜索歌曲'
