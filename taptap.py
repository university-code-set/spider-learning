import requests
from queue import Queue
from concurrent.futures import ThreadPoolExecutor
import time
import pymysql
import random

q = Queue(50)

headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}

list_type = [
    'hot',
    'new',
    'action',
    'strategy',
    'idle',
    'single',
    'casual',
    'sandbox_survival',
    'management',
    'unriddle',
    'shooter',
    'multiplayer',
    'acgn',
    'music',
    'scenario',
    'swordsman',
    'otome',
    'independent',
    'roguelike',
    'reserve',
    'pop',
    'sell',
    'content',
    'game',
    'manufacturer',
]
# select_list = ['0-hot', '1-new', '2-action', '3-strategy', '4-idle', '5-single', '6-casual', '7-sandbox_survival',
#                '8-management', '9-unriddle', '10-shooter', '11-multiplayer', '12-acgn', '13-music', '14-scenario',
#                '15-swordsman', '16-otome', '17-independent', '18-roguelike', '19-reserve', '20-pop', '21-sell',
#                '22-content', '23-game', '24-manufacturer']

class taptap(object):
    def __init__(self):
        # 为每个线程连接数据库
        self.db = pymysql.connect(user="root", password='000000', host="localhost", database='taptap')
        self.cursor = self.db.cursor()

    def request_search(self):
        """获取热搜榜json数据"""
        url = 'https://www.taptap.cn/webapiv2/sidebar/v2/list?type=rankings&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10'
        response = requests.get(url, headers=headers)
        json_data = response.json()
        self.clear_data_search(json_data)  # 调用数据解析函数

    def request_game(self, page):
        """获取游戏榜json数据"""
        url = f'https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from={page}&limit=10&platform=android&type_name={self.rank_type}&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10'
        response = requests.get(url, headers=headers)
        json_data = response.json()
        self.clear_data_game(json_data)  # 调用数据解析函数

    def request_manufacturer(self):
        """获取厂商榜json数据"""
        url = 'https://www.taptap.cn/webapiv2/developer-top/v1/hits?X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10'
        response = requests.get(url, headers=headers)
        json_data = response.json()
        self.clear_data_manufacturer(json_data)  # 调用数据解析函数

    def clear_data_game(self, json_data):
        """过滤游戏榜的json数据"""
        tag_list = []  # 用于储存标签
        for i in json_data['data']['list']:
            for j in i['app']['tags']:
                tag_list.append(j['value'])
            tag_list = []  # 每次将标签加入列表后重置列表
            # 加入队列
            q.put([
                i['app']['title'],
                i['identification'],
                i['app']['id'],
                i['app']['identifier'],
                i['app']['stat']['rating']['score'],
                tag_list,
                f"{self.rank_type}_rank"
            ])

    def clear_data_search(self, json_data):
        """过滤热搜榜的json数据"""
        if self.rank_type == 'game':
            for i in json_data['data'][0]['data']['data'][0]['list']:
                q.put([i['keyword'], "game_hot_search"])
        else:
            for i in json_data['data'][0]['data']['data'][1]['list']:
                q.put([i['keyword'], "content_hot_search"])
        self.save_data()  # 调用保存数据函数

    def clear_data_manufacturer(self, json_data):
        """清洗厂商榜中的json数据"""
        for i in json_data['data']['list']:
            name = i['name']
            id = i['id']
            fans_count = i['stat']['fans_count']
            review_count = i['stat']['review_count']
            website = i['website']
            try:  # 有些厂商没有这个属性，所以加个异常处理
                app_count = i['stat']['app_count']
            except:
                app_count = ""  # 如果该厂商没有这个属性，那么就默认为空

            q.put([name, id, app_count, fans_count, review_count, website, "manufacturer_rank"])
        self.save_data()  # 调用保存数据函数

    def save_data(self):
        """保存数据"""
        while True:
            try:
                data = q.get(timeout=5)
                data_table = data[-1]  # 要插入的数据表
                # 热搜榜数据
                if len(data) == 2:
                    rank = 1
                    name = data[0]  # 游戏的名字

                    sql = f"insert into {data_table} values (%s, %s)"
                    try:
                        self.cursor.execute(sql, (name, rank))
                        self.db.commit()
                        print("成功")
                        rank += 1
                    except Exception as e:
                        print(f"失败{e}")
                        self.db.rollback()

                # 厂商榜数据
                elif len(data) == 7 and not isinstance(data[len(data) - 2], list):
                    rank = 1
                    name = data[0]  # 厂商名
                    id = data[1]  # 厂商的id
                    app_count = data[2]  # 厂商的app数量
                    fans_count = data[3]  # 厂商的粉丝数
                    review_count = data[4]  # 厂商的评论数
                    website = data[5]  # 厂商的网站

                    sql = f"insert into {data_table} values (%s,%s,%s,%s,%s,%s,%s)"
                    try:
                        self.cursor.execute(sql, (name, id, app_count, fans_count, review_count, website, rank))
                        self.db.commit()
                        print("成功")
                        rank += 1

                    except Exception as e:
                        print(f"失败{e}")
                        self.db.rollback()

                # 游戏榜数据
                elif len(data) == 7 and isinstance(data[len(data) - 2], list):
                    name = data[0]  # 游戏的名字
                    identification = data[1]  # 游戏的证书
                    id = data[2]  # 游戏的id
                    identifier = data[3]  # 游戏的网站
                    score = data[4]  # 游戏的评分
                    tags = str(data[5]).replace('[', '').replace(']', '').replace(',', '').replace("'", '')  # 游戏的标签

                    sql = f"insert into {data_table} values (%s,%s,%s,%s,%s,%s)"
                    try:
                        self.cursor.execute(sql, (name, identification, id, identifier, score, tags))
                        self.db.commit()
                        print("成功")
                    except Exception as e:
                        print(f"失败{e}")
                        self.db.rollback()
            except:
                self.db.close()
                break

    def start(self):
        """主函数，调用各个子函数"""
        p1 = ThreadPoolExecutor(9)  # 该线程池用于获取数据
        p2 = ThreadPoolExecutor(11)  # 该线程池用于保存数据
        for user_input in range(0, 26):
            self.rank_type = list_type[user_input]
            # 热搜榜
            if user_input == 22 or user_input == 23:
                self.request_search()
            # 厂商榜
            elif user_input == 24:
                self.request_manufacturer()
            # 游戏榜
            else:
                # 总榜和新榜
                if user_input == 1 or user_input == 0 or user_input == 19:
                    for page in range(0, 151, 10):
                        p1.submit(self.request_game, page)
                    p2.submit(self.save_data)
                # 音乐榜
                elif user_input == 13:
                    for page in range(0, 31, 10):
                        p1.submit(self.request_game, page)
                    p2.submit(self.save_data)
                # 热卖榜
                elif user_input == 21:
                    for page in range(0, 71, 10):
                        p1.submit(self.request_game, page)
                    p2.submit(self.save_data)
                else:
                    for page in range(0, 41, 10):
                        p1.submit(self.request_game, page)
                    p2.submit(self.save_data)
            t = random.randint(3, 5)
            time.sleep(t)  # 每次采集完一个榜的数据就随机暂停3-5秒

tap_start = taptap()
tap_start.start()

# action动作 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=action&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# strategy策略 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=strategy&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# idle放置 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=idle&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# single单机 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=single&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# casual休闲 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=casual&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# sandbox_survival沙盒生存 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=sandbox_survival&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# management模拟经营 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=management&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# unriddle解谜 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=unriddle&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# shooter射击 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=shooter&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# multiplayer多人 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=multiplayer&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# acgn二次元 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=acgn&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# music音乐 max_form = 30 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=music&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# scenario剧情 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=scenario&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# swordsman武侠 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=swordsman&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# otome女性向 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=otome&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# independent独立游戏 max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=independent&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# roguelike max_form = 40 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&platform=android&type_name=roguelike&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# reserve预约 max_form = 140 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&type_name=reserve&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# pop热玩 max_form = 140 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&type_name=pop&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10

# sell热卖 max_form = 70 min_form = 0
# https://www.taptap.cn/webapiv2/app-top/v2/hits?dataSource=Android&from=10&limit=10&type_name=sell&X-UA=V%3D1%26PN%3DWebApp%26LANG%3Dzh_CN%26VN_CODE%3D93%26VN%3D0.1.0%26LOC%3DCN%26PLT%3DPC%26DS%3DAndroid%26UID%3D0c2b1fbf-bd19-487f-93a2-69ea112bdf52%26DT%3DPC%26OS%3DWindows%26OSV%3D10
