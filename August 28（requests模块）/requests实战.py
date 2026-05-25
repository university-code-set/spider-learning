import requests

url = "https://movie.douban.com"

# 将爬虫伪装成浏览器，这样才能正常向浏览器发起请求
headers = {
    "User-Agent":"Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36"
}
html = requests.get(url, headers=headers)

print(f"状态码为:{html.status_code}")
# print(html.text)# 打印网页源代码
# 将数据写入文件中
with open("html_data.html", "w+", encoding="utf-8") as f:
    f.write(html.text)