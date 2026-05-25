import requests
import urllib.parse as p
from queue import Queue
import threading

q = Queue(1600)
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
    'referer': 'https://pvp.qq.com/web201605/wallpaper.shtml',
    'path': '/cgi-bin/ams/module/ishow/V1.0/query/workList_inc.cgi?activityId=2735&sVerifyCode=ABCD&sDataType=JSON&iListNum=20&totalpage=0&page=0&iOrder=0&iSortNumClose=1&jsoncallback=jQuery111309858004054631053_1663897520920&iAMSActivityId=51991&_everyRead=true&iTypeId=2&iFlowId=267733&iActId=2735&iModuleId=2735&_=1663897520924',
    'cookie': 'RK=YmVZt4MRZI; ptcz=fa31e65c2e829defc4b9fe78a930d9611241927f2bc194711d2db78d0f0ce013; fqm_pvqid=c96330dc-7639-4d44-a422-8b686f642600; pgv_pvid=8468954912; eas_sid=x1i6g505p609b5z696B7T9y3q8; tvfe_boss_uuid=63593a37fe765b94; LW_uid=d1u6X6U2X644P0L557b9D2l9G7; luin=o1834763300; o_cookie=1834763300; lskey=0001000020f23e88f35f3b06f6785790c4f96aecf6b8e39416223b3a110459c55eef24e238a9e4a88620497e; pgv_info=ssid=s1660812270; LW_sid=F1k67673v8C907L5G178W707r9; pvpqqcomrouteLine=a20220914sfqsp_a20220914sfqsp_index_wallpaper'

}
url = "https://apps.game.qq.com/cgi-bin/ams/module/ishow/V1.0/query/workList_inc.cgi"

def image_url(page):
# for page in range(11):
    data = {
    'activityId': '2735',
    'sVerifyCode': 'ABCD',
    'sDataType': 'JSON',
    'iListNum': '20',
    'totalpage': '0',
    'page': f'{page}',
    'iOrder': '0',
    'iSortNumClose': '1',
    'iAMSActivityId': '51991',
    '_everyRead': 'true',
    'iTypeId': '2',
    'iFlowId': '267733',
    'iActId': '2735',
    'iModuleId': '2735'

}
    response = requests.get(url, headers=headers, params=data)
    for a in response.json()['List']:
        for b in range(2, 9):
            image_url = p.unquote(a[f'sProdImgNo_{b}']).replace("200", "0")
            q.put(image_url)

def save_image():
    while True:
        try:
            data = q.get(timeout=3)
            name = data.split("/")[-2]
            print(f"当前队列数{q.qsize()}")
            response = requests.get(data, headers=headers)
            with open(rf'王者荣耀壁纸\{name}', "wb+") as f:
                f.write(response.content)
        except:
            break




for page in range(11):
    t1 = threading.Thread(target=image_url, args=(page,))
    t1.start()

for i in range(11):
    t1 = threading.Thread(target=save_image)
    t1.start()


