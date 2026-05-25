import requests
from lxml import etree
f = open("豆瓣电影Top250.txt", "w+", encoding="utf-8")
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36 Edg/105.0.1343.27'
}
rank = 1
for i in range(0, 250, 25):
    url = f"https://movie.douban.com/top250?start={i}&filter="
    result = requests.get(url, headers=headers)
    html_data = etree.HTML(result.text)
    # 获取一页的电影数
    length = len(html_data.xpath("//*[@id='content']/div/div[1]/ol/li"))
    # 标题
    title = html_data.xpath(f"//*[@id='content']/div/div[1]/ol/li/div/div[2]/div[1]/a/span[1]/text()")
    # 评分
    score = html_data.xpath(f"//*[@id='content']/div/div[1]/ol/li/div/div[2]/div[2]/div/span[2]/text()")
    datas = zip(title, score)
    for a, b in datas:
        f.write(f"电影名:《{a}》\t电影评分:{b}\t排名:{rank}\n")
        print(f"电影名:《{a}》\t电影评分:{b}\t排名:{rank}")
        rank = rank + 1
f.close()



