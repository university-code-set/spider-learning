import re
import shutil
import os
import time
import asyncio
import aiohttp
import aiofiles


class VipVideoDownload:
    def __init__(self, vip_video_url):
        self.api_url = f'https://api.quanminjiexi.com/api.php?url={vip_video_url}'  # vip电影下载接口
        self.movie_title = ''  # 电影标题
        self.ts_urls = []
        if not os.path.exists('movie/process'):
            os.makedirs('movie/process')

    async def get_ts_url(self):
        """获取每一个ts视频的下载链接"""
        async with aiohttp.ClientSession() as session:
            async with await session.get(self.api_url) as response:
                json_data = await response.json()
        parse_url = re.findall('(.*)index.m3u8', json_data['url'])[0]
        m3u8_url = parse_url + '2000k/hls/mixed.m3u8'  # 正确的m3u8链接
        self.movie_title = json_data['title']  # 获取电影标题
        async with aiohttp.ClientSession() as session:
            async with await session.get(m3u8_url) as response:
                m3u8_text = await response.text()
        for data in m3u8_text.splitlines():
            if '.ts' in data:
                self.ts_urls.append(m3u8_url[:-10] + data)
                print(m3u8_url[:-10] + data)

    @staticmethod
    async def download(url, session):
        """下载每一个小视频"""
        name = url.split('/')[-1][-7:]
        flag = 0
        while True:
            if flag > 2:
                return
            try:
                async with await session.get(url) as response:
                    async with aiofiles.open(f'movie/process/{name}', 'wb') as f:
                        await f.write(await response.content.read())
                        break
            except aiohttp.ClientPayloadError as e:  # 接收响应不完整而导致的异常
                print(f"{url} 下载出错，正在重试{flag}", e)
                flag += 1
            except asyncio.TimeoutError as e:  # 请求时间过长而导致的异常
                print(f"{url} 请求时间过长，正在重试{flag}", e)
                flag += 1

        print(name, '下载成功')

    def combine(self):
        """将所有小视频拼接并删除小视频"""
        flag = 1
        movie = open(f'movie/{self.movie_title}.mp4', 'ab+')
        files_list = os.listdir('movie/process')
        for file in files_list:
            with open(f'movie/process/{file}', 'rb') as f:
                movie.write(f.read())
                if os.path.getsize(f'movie/process/{file}') == 0:  # 读取文件大小为0的文件
                    print(f'该文件最终下载失败——>{file}')
                    flag = 0
        movie.close()
        shutil.rmtree('movie/process')  # 删除非空文件夹
        print(self.movie_title, '下载成功') if flag else print('下载失败的文件如上⬆')

    async def main(self):
        """主函数"""
        tasks1 = [asyncio.create_task(self.get_ts_url())]
        await asyncio.wait(tasks1)
        session = aiohttp.ClientSession()  # 下载所有ts视频只用一个session，防止session过多而抛出异常
        tasks = [asyncio.create_task(self.download(ts_url, session)) for ts_url in self.ts_urls]
        await asyncio.wait(tasks)
        await session.close()  # 关闭session


if __name__ == '__main__':
    start = time.time()
    video_url = 'https://v.youku.com/v_show/id_XNTk4MTQwMDY2NA==.html?spm=a2hja.14919748_WEBHOME_NEW.drawer1.d_zj1_1&scm=20140719.manual.35026.video_XNTk4MTQwMDY2NA%3D%3D'
    v = VipVideoDownload(video_url)
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(v.main())
    v.combine()
    end = time.time()
    print(end - start)
