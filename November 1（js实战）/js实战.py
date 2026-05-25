import requests
import random
import execjs
import json
from pprint import pprint
import pymysql
from concurrent.futures import ThreadPoolExecutor
from queue import Queue

q = Queue(70)

url = 'https://www.newrank.cn/xdnphb/main/v1/weibo_day/rank'

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
}

# 打开js文件
f = open("wb.js", "r")

# # 连接数据库
db = pymysql.connect(user="root", password='000000', host="localhost", database="new_rank")
# 获取游标
cursor = db.cursor()
def get_data(date):
    date = f'2022-10-{date}'
    # 读取js代码
    js_data = f.read()
    # 对js代码进行编码
    js_code = execjs.compile(js_data)
    # 调用js函数并接收返回值
    nonce = js_code.call('j')
    h = f'/xdnphb/main/v1/weibo_day/rank?AppKey=joker&end={date}&rank_name=个人认证&rank_name_group=&start={date}&nonce={nonce}'
    # 调用js函数并接收返回值
    xyz = js_code.call('define', h)
    # 表单信息
    data = {
        'end': f'{date}',
        'rank_name': '个人认证',
        'rank_name_group': '',
        'start': f'{date}',
        'nonce': f'{nonce}',
        'xyz': f'{xyz}'
    }
    response = requests.post(url, headers=headers, data=data)
    json_data = response.json()

    for i in json_data['value']['datas']:
        # 将数据加入队列
        q.put([
            i['name'],
            i['followers_count'],
            i['article_count'],
            i['avg_article_likes_count'],
            i['avg_article_comment_count'],
            i['avg_article_repost_count'],
            i['newrank_index']
        ])
rank = 1
def save_data():
    while True:

        for j in range(0, len(name_list)):
            sql = "insert into weibo_day_october_29 values (%s,%s,%s,%s,%s,%s,%s,%s)"
            try:
                cursor.execute(sql, (
                    name_list[j],
                    followers_list[j],
                    article_list[j],
                    likes_list[j],
                    comment_list[j],
                    repost_list[j],
                    newrank_index[j],
                    rank
                ))
                db.commit()
                print("成功")
                rank += 1
            except Exception as e:
                print(f"失败{e}")
                db.rollback()
db.close()
# url = 'https://www.newrank.cn/xdnphb/nr/xinshi/video/getMainIndexRank?'
# headers = {
#     'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
#     'content-type': 'application/json;charset=UTF-8'
# }
# data = {
#     'interval': "week",
#     'rank_date': "2022-10-17",
#     'size': 50,
#     'start': 1,
#     'type': "搞笑",
# }
# response = requests.post(url, headers=headers, data=json.dumps(data))
# print(response.json())
