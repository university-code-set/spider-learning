import requests
from lxml import etree
url = "https://www.shixiseng.com/interns?keyword=web&city=%E5%85%A8%E5%9B%BD&type=intern"
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/105.0.0.0 Safari/537.36'
}
response = requests.get(url, headers=headers)
html = etree.HTML(response.text)
total_days = html.xpath('//*[@id="__layout"]/div/div[2]/div[2]/div[1]/div[1]/div[1]/div/div[1]/div[1]/p[1]/a/text()')
print(total_days)
