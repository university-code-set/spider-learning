import requests

from lxml import etree
# <span><a href="/shiwenv_45c396367f59.aspx" target="_blank">行宫</a>(元稹)</span>
# <span><a href="/shiwenv_c90ff9ea5a71.aspx" target="_blank">登鹳雀楼</a>(王之涣)</span>
f = open("七言绝句.txt", "w", encoding="utf-8")
url1 = "https://so.gushiwen.cn/gushi/tangshi.aspx"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}
result1 = requests.get(url1, headers=headers)
html_data1 = etree.HTML(result1.text)
href_data = html_data1.xpath("//*[@id='html']/body/div[2]/div[1]/div[2]/div[1]/span/a/@href")[:29]

for url2 in href_data:
    result2 = requests.get(url=f"https://so.gushiwen.cn/{url2}", headers=headers)
    html_data2 = etree.HTML(result2.text)
    title = html_data2.xpath("//*[@id='sonsyuanwen']/div/h1/text()")
    author = html_data2.xpath("//*[@id='sonsyuanwen']/div[1]/p/a[1]/text()")
    content = html_data2.xpath("//*[@id='html']/head/meta[4]/@content")
    poetry = zip(title, author, content)
    for a, b, c in poetry:
        f.write(f'{a}\n{b}\n{c}\n\n')
f.close()






