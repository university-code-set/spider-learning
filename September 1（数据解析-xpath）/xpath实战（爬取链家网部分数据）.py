from lxml import etree
import requests

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36'
}
f = open("链家网二手房部分数据.txt", "w+", encoding="utf-8")
for i in range(1, 100, 1):
    url = f"https://cs.lianjia.com/ershoufang/pg{i}"
    result = requests.get(url, headers=headers)
    html_data = etree.HTML(result.text)
    # 标题
    title = html_data.xpath("//*[@id='content']/div[1]/ul/li/div[1]/div[1]/a/text()")

    # 位置
    local = html_data.xpath("//*[@id='content']/div[1]/ul/li/div[1]/div[2]/div/a[1]/text()")

    # 价格
    price1 = html_data.xpath("//*[@id='content']/div[1]/ul/li/div[1]/div[6]/div[1]/span/text()")

    # 一平米价格
    price2 = html_data.xpath("//*[@id='content']/div[1]/ul/li/div[1]/div[6]/div[2]/span/text()")
    datas = zip(title, local, price1, price2)
    for a, b, c, d in datas:
        f.write(f"房名：{a}\t位置：{b}\t总价格：{c}\t一平米价格：{d}\n")


f.close()










