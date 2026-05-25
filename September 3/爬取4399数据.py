import requests
from lxml import etree
url = "https://www.4399.com/"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}
result = requests.get(url, headers=headers)
result.encoding = result.apparent_encoding
html_data = etree.HTML(result.text)
name = html_data.xpath("//*[@id='skinbody']/div[10]/div[1]/div[1]/ul/li/a/text()")
f = open("4399数据.txt", "w+", encoding="utf-8")
for i in name:
    f.write(f'{i}\n')
f.close()
