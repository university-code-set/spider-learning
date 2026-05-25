import pymysql
import requests
from lxml import etree

# 获取网页数据
url = "https://movie.douban.com/cinema/nowplaying/changsha/"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}
result = requests.get(url, headers=headers)
html_data = etree.HTML(result.text)
# 电影名
title = html_data.xpath('//*[@class="lists"]/li/@data-title')[:26]
# 电影评分
score = html_data.xpath('//*[@class="lists"]/li/@data-score')

# 打开数据库连接
db = pymysql.connect(host='localhost',
                     user='root',
                     password='000000',
                     database='Movie_data'
                     )

# 使用cursor()方法获取操作游标
cursor = db.cursor()

for i in range(len(title)):
    # SQL 插入语句
    sql = "insert into movie_data values (%s, %s)"
    try:
        # 执行sql语句
        cursor.execute(sql, (title[i], score[i]))
        # 提交到数据库执行
        db.commit()
        print('成功')
    except:
        # 如果发生错误则回滚
        db.rollback()
        print('失败')

# 关闭数据库连接
db.close()








