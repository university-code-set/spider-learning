"""
aiohttp库
由于协程函数内部不能存在requests等模块
因此该库用于在协程函数中向服务器发送一个http请求

aiofiles库
用于异步协程保存数据
"""
import time
import aiohttp
import asyncio
import aiofiles
import json
from spider.spider import rand_headers
from urllib.parse import unquote



url = 'https://apps.game.qq.com/cgi-bin/ams/module/ishow/V1.0/query/workList_inc.cgi'
headers = {
    'cookie': 'RK=yuVR8YMRNq; ptcz=2aab7714a73e1f09f162183e3f322991771ce7f50554b2708fc153fb96afdccc; pgv_pvid=9546585377; tvfe_boss_uuid=e6a5bc8c6d1e4033; eas_sid=h1u6M7W1W0v7f8b0f950f6K406; ied_qq=o2623654832; o_cookie=1834763300; LW_sid=u1F6m7v5s9B1u711r7i99558U6; LW_uid=f1k6772569E1w7n1d7x9A5z8q8; pgv_info=ssid=s7073734850; pt2gguin=o2623654832; pvpqqcomrouteLine=index_wallpaper_wallpaper_wallpaper_wallpaper',
    'referer': 'https://pvp.qq.com/web201605/wallpaper.shtml',
    'path': '/cgi-bin/ams/module/ishow/V1.0/query/workList_inc.cgi?activityId=2735&sVerifyCode=ABCD&sDataType=JSON&iListNum=20&totalpage=0&page=5&iOrder=0&iSortNumClose=1&jsoncallback=jQuery111306788865585004515_1675917282634&iAMSActivityId=51991&_everyRead=true&iTypeId=2&iFlowId=267733&iActId=2735&iModuleId=2735&_=1675917282638',
}
urls = []


async def get_image_url(page):
    data = {
        'activityId': 2735,
        'sVerifyCode': 'ABCD',
        'sDataType': 'JSON',
        'iListNum': 20,
        'totalpage': 0,
        'page': page,
        'iOrder': 0,
        'iSortNumClose': 1,
        'iAMSActivityId': 51991,
        '_everyRead': 'true',
        'iTypeId': 2,
        'iFlowId': 267733,
        'iActId': 2735,
        'iModuleId': 2735,
    }
    headers.update(rand_headers())
    async with aiohttp.ClientSession() as session:
        async with await session.get(url, headers=headers, params=data) as response:
            json_data = json.loads(await response.text())
            for i in json_data['List']:
                for j in range(2, 9):
                    urls.append(unquote(i[f'sProdImgNo_{j}']).replace('200', '0'))


async def save(image_url):
    name = image_url.split('/')[-2]
    async with aiohttp.ClientSession() as session:
        async with await session.get(image_url) as response:
            async with aiofiles.open(f'images/{name}', 'wb') as f:
                try:
                    await f.write(await response.content.read())
                except:
                    print(f"{image_url} 下载出错")
                    return
    print(name + "保存成功")


async def main():
    task1 = [asyncio.create_task(get_image_url(page)) for page in range(1)]
    await asyncio.wait(task1)
    tasks2 = [asyncio.create_task(save(_url)) for _url in urls]
    await asyncio.wait(tasks2)


if __name__ == '__main__':
    start = time.time()
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    loop.run_until_complete(main())
    end = time.time()
    print(end-start)
    # asyncio.Semaphore(2)  设置协程并发数