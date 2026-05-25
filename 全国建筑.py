import requests
import execjs
import json
import pymysql


url = 'https://jzsc.mohurd.gov.cn/APi/webApi/dataservice/query/comp/list'

headers = {
    'Referer': 'https://jzsc.mohurd.gov.cn/data/company',
    'Cookie': 'Hm_lvt_b1b4b9ea61b6f1627192160766a9c55c=1684938118,1685430244; Hm_lpvt_b1b4b9ea61b6f1627192160766a9c55c=1685443676',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}

with open('全国建筑.js', 'r', encoding='utf-8') as f:
    js_code = f.read()


def save_data(pg, connect, cursor):
    params = {
        'pg': pg,
        'pgsz': 15,
        'total': 450
    }

    data = requests.get(url, params=params, headers=headers).text
    js_data = execjs.compile(js_code)
    json_data = json.loads(js_data.call('main', data))
    for i in json_data['data']['list']:
        try:
            qy_name = i['QY_NAME']
        except KeyError:
            qy_name = ''
        try:
            qy_fr_name = i['QY_FR_NAME']
        except KeyError:
            qy_fr_name = ''
        try:
            qy_region_name = i['QY_REGION_NAME']
        except KeyError:
            qy_region_name = ''

        sql = 'insert into build_data_table (qy_name, qy_fr_name, qy_region_name) values (%s,%s,%s)'
        try:
            cursor.execute(sql, (qy_name, qy_fr_name, qy_region_name))
            connect.commit()
            print("成功")
        except:
            connect.rollback()
            print("失败", i)


if __name__ == '__main__':
    connect = pymysql.connect(user='root', password='000000', host='localhost', port=3306, database='build_data')

    cursor = connect.cursor()
    for pg in range(30):
        save_data(pg, connect, cursor)

    print('保存成功')
