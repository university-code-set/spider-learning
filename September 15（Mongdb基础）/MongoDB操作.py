from spider import Crawler as c
import pymongo


url = "https://movie.douban.com/cinema/nowplaying/changsha/"
result = c.requests_function(url)
title = c.xpath_function(result.text, '//*[@class="lists"]/li/@data-title')[:27]
score = c.xpath_function(result.text, '//*[@class="lists"]/li/@data-score')[:27]

movie_data = zip(title, score)
db = pymongo.MongoClient('127.0.0.1', 27017)
db = db.datadb
table = db.data

flag = 1
for a, b in movie_data:
    dict_data = {
        "电影名": a,
        "评分": b
    }
    try:
        table.insert_one(dict_data)
        print(f"第{flag}条数据插入成功！")
    except Exception as e:
        print("失败")
        print(e)
    flag = flag + 1

print(list(table.find()))



