from lxml import etree
import requests


url1 = "https://pvp.qq.com/web201605/herolist.shtml"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}
result1 = requests.get(url1, headers=headers)
result1.encoding = result1.apparent_encoding
html_data = etree.HTML(result1.text)
# 获取英雄图片对应的路径
href_data = html_data.xpath('//*[@class="herolist clearfix"]/li/a/img/@src')
i = 1
for i_url in href_data:
         # 新的url/
        url2 = f"https:{i_url}"
        result2 = requests.get(url2, headers=headers)
        # 构造文件名字
        name = url2.split("/")[-1]
        f = open(f'D:\爬虫\September 8\爬取王者荣耀英雄头像\头像\{name}.jpg', "wb+")
        f.write(result2.content)
        print(f"第{i}张图片爬取成功！")
        i = i + 1
        f.close()


