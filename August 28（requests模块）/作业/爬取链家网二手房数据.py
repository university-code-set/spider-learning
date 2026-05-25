import requests
url = "https://cs.lianjia.com/ershoufang/"
# 伪装成浏览器
headers = {
"User-Agent":"Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36"
}
# 代理IP
proxies = {
    "HTTP":"43.132.132.54:8118"
}
result = requests.get(url, headers=headers, proxies=proxies)
if result.status_code < 400:
    with open("../../September 4（数据解析-bs4）/链家网二手房数据.html", "w+", encoding="utf-8") as f:
        f.write(result.text)
        print("信息爬取成功")
else:
    print("信息爬取失败")

