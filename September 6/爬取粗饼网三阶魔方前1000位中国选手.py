import requests
from lxml import etree
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}
rank = 1
f = open("中国三阶魔方前1000选手.csv", "w", encoding="gbk")
f.write("姓名,成绩,排名\n")
for i in range(1, 11, 1):
    url = f"https://cubing.com/results/rankings?page={i}"
    result = requests.get(url, headers=headers)
    html_data = etree.HTML(result.text)
    name = html_data.xpath("//*[@id='yw1']/table/tbody/tr/td[3]/a/text()")
    finall = html_data.xpath("//*[@id='yw1']/table/tbody/tr/td[5]/text()")
    datas = zip(name, finall)
    for a, b in datas:
        f.write(f"{a},{b},{rank}\n")
        rank = rank + 1
f.close()

