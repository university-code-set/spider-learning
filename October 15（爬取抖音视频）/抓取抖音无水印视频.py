import threading
import requests
import re
from urllib import parse
from queue import Queue
import time

q = Queue(300)

# 从第二页开始的请求头
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
    'referer': 'https://www.douyin.com/user/MS4wLjABAAAAaSfA0HM0mHsoLdNIiwcFfUUYmmD_xGE6IEni35uxzkE',
    'cookie': 'ttwid=1%7Cl073uGi_UYTC1_6nttx26hGu5-PwybwOCYnj0llD0OM%7C1662811166%7Cf59caff729b5d68cae09d2ecaf84d57a76a126836aa9276dbccb2cd9ace72a3d; s_v_web_id=verify_l84l27au_trJCQyTr_DSXe_4BKv_9mZp_WL3xsQz3iDYU; passport_csrf_token=7ea14bf8e7a50e3b803d672b4e458a27; passport_csrf_token_default=7ea14bf8e7a50e3b803d672b4e458a27; n_mh=7jHqtBnka64rgNXbuAzT3R5H5-1OODigZLlYrxVCbzc; passport_assist_user=CkHe69wnCJDBSiJAMlwMZTo_uiYQMSdN2XAs07hRNxxCKW9ERN4CUjtaXW7Ofyqf1OFbioc_et475q-Ym1pufMDloBpICjwbRScN7of_87bbSjJginF06mLWbAAsOKJuDkhsfrk4i1_hK1K5YAYm4Zw6EJpBVVKz50qL2K39HksEC9YQ2LadDRiJr9ZUIgEDftcDdw%3D%3D; sso_uid_tt=b8962ff5c7673ea4583d608a0cf5c92f; sso_uid_tt_ss=b8962ff5c7673ea4583d608a0cf5c92f; toutiao_sso_user=d9bc624efd6876f851161a4fe3f81a38; toutiao_sso_user_ss=d9bc624efd6876f851161a4fe3f81a38; sid_ucp_sso_v1=1.0.0-KGFiNDI5M2RjMWM1YzkwZTQ1YzlhZGY1NDI0NjA1ZTkyYWMyYTA0ZTAKHwjHhoCVjfSlAhDXyuaZBhjvMSAMMMzbtPAFOAZA9AcaAmxmIiBkOWJjNjI0ZWZkNjg3NmY4NTExNjFhNGZlM2Y4MWEzOA; ssid_ucp_sso_v1=1.0.0-KGFiNDI5M2RjMWM1YzkwZTQ1YzlhZGY1NDI0NjA1ZTkyYWMyYTA0ZTAKHwjHhoCVjfSlAhDXyuaZBhjvMSAMMMzbtPAFOAZA9AcaAmxmIiBkOWJjNjI0ZWZkNjg3NmY4NTExNjFhNGZlM2Y4MWEzOA; odin_tt=a6d36208a6430c04c780cc4591ca323ae39d1a081cf4ef017cdb7afdbc37ec9aca2a0d73098d6dedd6b5346f2e9d5d339b17a225cc65209a699902c1dd8fafcb; passport_auth_status=438e6f44ec9206f2cb0d9cb5f5c9c1b9%2C; passport_auth_status_ss=438e6f44ec9206f2cb0d9cb5f5c9c1b9%2C; sid_guard=112f93b455a03e448f722813ac01dcaa%7C1664722264%7C5183999%7CThu%2C+01-Dec-2022+14%3A51%3A03+GMT; uid_tt=8871163c1bdb77516d171df686aae1c8; uid_tt_ss=8871163c1bdb77516d171df686aae1c8; sid_tt=112f93b455a03e448f722813ac01dcaa; sessionid=112f93b455a03e448f722813ac01dcaa; sessionid_ss=112f93b455a03e448f722813ac01dcaa; sid_ucp_v1=1.0.0-KDRjYjhkODIxMWZlOTk3YjBhY2QwNGI3ZmFmNDk0NjNjZDE2M2E1NWUKGQjHhoCVjfSlAhDYyuaZBhjvMSAMOAZA9AcaAmhsIiAxMTJmOTNiNDU1YTAzZTQ0OGY3MjI4MTNhYzAxZGNhYQ; ssid_ucp_v1=1.0.0-KDRjYjhkODIxMWZlOTk3YjBhY2QwNGI3ZmFmNDk0NjNjZDE2M2E1NWUKGQjHhoCVjfSlAhDYyuaZBhjvMSAMOAZA9AcaAmhsIiAxMTJmOTNiNDU1YTAzZTQ0OGY3MjI4MTNhYzAxZGNhYQ; FOLLOW_LIVE_POINT_INFO=%22MS4wLjABAAAATilxH_KUaMnwk3GfGdqdfFLrkE1KsiIcbFCP-_hJL_DtOcfHizDOYoPXa9DJxTTA%2F1665504000000%2F0%2F1665478836318%2F0%22; _tea_utm_cache_2018=undefined; live_can_add_dy_2_desktop=%221%22; SEARCH_RESULT_LIST_TYPE=%22multi%22; download_guide=%223%2F20221014%22; douyin.com; strategyABtestKey=1665801450.265; FOLLOW_NUMBER_YELLOW_POINT_INFO=%22MS4wLjABAAAATilxH_KUaMnwk3GfGdqdfFLrkE1KsiIcbFCP-_hJL_DtOcfHizDOYoPXa9DJxTTA%2F1665849600000%2F0%2F1665801450675%2F0%22; csrf_session_id=1261823a586fd391ef3ae4dbf265c3e0; tt_scid=rh2aiu74zs88Zc0a0zOrKnLKYSlC9kMgDcnjj-Ek-6Jhb.gS-qB.fVEBHnPorUBC3aff; msToken=Wc1nuhaCw23HoVK0m1h84fq9VOLGS_AcnpRP2ooBMm5l1sbdMJawXdp0s3fVbr1iYwzDNvcPX8SYUJVRQnssAu0ghKKfS6ASLtLlfoOr-Pzr9x-e3IHEsw_3aK8Ff7E=; __ac_nonce=0634a401c00b0f740b8e3; __ac_signature=_02B4Z6wo00f01LvUxmQAAIDDCyUqrwW5eRi79cLAAE3EHRiZKx0LpRC3i7bxoJ-KkMl16oIakxj1XrimSOlKYmJd-5kZcjbt5qwBOfRViQv3c.w52nGyEbpvHJGQKwnesdnRmJbThx2d2S1-86; home_can_add_dy_2_desktop=%221%22; msToken=CtUcyJ6bAvIR74eoRqCqAKIzzWdaCRdAe94q7wlI6jKoh1UT6kmz_56WwYbG0URfp3CePnpgry5WIJmV7I3t80SoEAkjM_m1XmUOzaKPqfMOxYHC7CHIEMsYqAb2Laiq',
}
# 储存游标
max_cursor_list = [1665661943000, 1659014609000, 1655558929000, 1653224458000, 1651144249000, 1647504125000,
                   1645192396000,
                   1640784543000, 1636458388000, 1633255571000, 1629724538000, 1626873851000, 1624369093000,
                   1622960830000, 1620733619000, 1617280473000, 1615622537000, 1613398510000, 1611983008000,
                   1610031195000, 1607011124000, 1604847537000, 1601985600000, 1599212697000, 1594729911000,
                   1592835783000, 1590763248000, 1588254508000, 1586183379000, 1583763670000, 1561719431000,
                   1557055691000, 1541935789000]


def get_video_info(page):
    video_info = {}
    url = 'https://www.douyin.com/aweme/v1/web/aweme/post/'
    form_data = {
        'device_platform': 'webapp',
        'aid': '6383',
        'channel': 'channel_pc_web',
        'sec_user_id': 'MS4wLjABAAAAaSfA0HM0mHsoLdNIiwcFfUUYmmD_xGE6IEni35uxzkE',
        'max_cursor': max_cursor_list[page],  # 变化的数据
        'locate_query': 'false',
        'show_live_replay_strategy': '1',
        'count': '10',
        'publish_video_strategy_type': '2',
        'pc_client_type': '1',
        'version_code': '170400',
        'version_name': '17.4.0',
        'cookie_enabled': 'true',
        'screen_width': '1707',
        'screen_height': '960',
        'browser_language': 'zh-CN',
        'browser_platform': 'Win32',
        'browser_name': 'Chrome',
        'browser_version': '86.0.4240.198',
        'browser_online': 'true',
        'engine_name': 'Blink',
        'engine_version': '86.0.4240.198',
        'os_name': 'Windows',
        'os_version': '10',
        'cpu_core_num': '12',
        'device_memory': '8',
        'platform': 'PC',
        'downlink': '10',
        'effective_type': '4g',
        'round_trip_time': '50',
        'webid': '7141719522314798633'
    }
    response = requests.get(url, headers=headers, params=form_data)
    json_data = response.json()
    for j in json_data['aweme_list']:
        video_info[j['desc']] = j['video']['play_addr']['url_list'][0]
        q.put(video_info)
        video_info = {}


def save_video():
    while True:
        data = q.get(timeout=3)
        print(f'当前队列数{q.qsize()}')
        for save_url in data:
            response_video = requests.get(data[save_url])
            name = save_url
            # print(name)
            with open(f"D:\爬虫\October 15（爬取抖音视频）\dy_video\{name}.mp4", "wb+") as f:
                f.write(response_video.content)
            print(f"'{name}'保存成功！")


for page in range(32):
    t1 = threading.Thread(target=get_video_info, args=(page,))
    t1.start()

for p in range(8):
    t2 = threading.Thread(target=save_video)
    t2.start()

# //v26-web.douyinvod.com/110cf306423011ff93dfb90bc3bd8d6b/6353d601/video/tos/cn/tos-cn-ve-15c001-alinc2/f5e0aba6bbfc4954bf28f65737c64ee5/?a=6383&ch=26&cr=3&dr=0&lr=all&cd=0%7C0%7C0%7C3&cv=1&br=1657&bt=1657&cs=0&ds=4&ft=t2zLrtjjM9wUxR6OBQN6~OtXnhbHrHCfxte4kagpky_KZ&mime_type=video_mp4&qs=0&rc=PDg0OWVoZzRpO2YzaTUzOkBpM2xwNTVzbmZkbzMzZGkzM0BeMl5eL2EuXzQxNGAtNTA0YSNpLjVfbDZwc3JfLS00LTBzcw%3D%3D&l=021666434841269fdbddc02002200224442112f40000025bb7dad




