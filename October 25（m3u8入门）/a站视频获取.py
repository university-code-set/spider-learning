import requests
import re
import json
from pprint import pprint


# 视频的id
ID = 'ac39374664'
url = f'https://www.acfun.cn/v/{ID}'
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
    'referer': 'https://www.acfun.cn',
    'cookie': 'csrfToken=vXXvMKgLFHgW3AxuGm1Fu1cg; _did=web_823122008DF01C8A; webp_supported=%7B%22lossy%22%3Atrue%2C%22lossless%22%3Atrue%2C%22alpha%22%3Atrue%2C%22animation%22%3Atrue%7D; Hm_lvt_2af69bc2b378fb58ae04ed2a04257ed1=1666663145; lsv_js_player_v2_main=e4d400; safety_id=AAI_CXLDMZyY9QFKjhcA2h9A; _did=web_823122008DF01C8A; cur_req_id=319286489A639EE_cee24cfba74ee656c0013bc4302b14e6_space-video-list; cur_group_id=319286489A639EE_cee24cfba74ee656c0013bc4302b14e6_space-video-list_1; Hm_lpvt_2af69bc2b378fb58ae04ed2a04257ed1=1666663259',
}
response = requests.get(url, headers=headers)
# 转换成json数据
json_data = json.loads(re.findall('window.pageInfo = window.videoInfo = (.*?);\n', response.text, re.S)[0])
# 视频标题
title = json_data['title']
# 从json文件中获取下载m3u8文件的链接
m3u8_url = json.loads(json_data['currentVideoInfo']['ksPlayJson'])['adaptationSet'][0]['representation'][0]['url']
# 对m3u8链接请求
m3u8_response = requests.get(m3u8_url)
m3u8_data = m3u8_response.text
# 用于存放小视频
video_url_list = []
for i in m3u8_data.splitlines():
    # 过滤m3u8文件里的数据
    if '?' in i:
        # 将处理好的链接添加至列表中
        video_url_list.append('https://ali-safety-video.acfun.cn/mediacloud/acfun/acfun_video/' + i)
# print(video_url_list)
flag = 1
# 迭代并请求
for video_url in video_url_list:
    video_response = requests.get(video_url)
    with open(f"{title}.mp4", "ab") as f:
        f.write(video_response.content)
    print(f"第{flag}/{len(video_url_list)}个小视频保存成功")
    flag += 1
print(f"{title}保存成功")
# https://ali-safety-video.acfun.cn/mediacloud/acfun/acfun_video/hls/
# https://ali-safety-video.acfun.cn/mediacloud/acfun/acfun_video/
