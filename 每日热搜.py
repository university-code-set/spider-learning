import requests
from spider.spider import rand_headers

"""
0-百度热搜 1-微博热搜 2-知乎热搜 3-b站热搜 4-抖音热搜
"""
user_input = int(input("请选择热搜榜:0-百度热搜 1-微博热搜 2-知乎热搜 3-b站热搜 4-抖音热搜\n"))
url = 'https://soso-b-api.cqttech.com/api/v1/hot_list?'
headers = rand_headers()
print("热搜榜如下:")
json_data = requests.get(url, headers=headers).json()['data']['list'][user_input]['data']
for i in json_data:
    print("标题:" + i['title'])
    print("链接:" + i['url'])
    print()

input("\n\n按下回车键退出……")