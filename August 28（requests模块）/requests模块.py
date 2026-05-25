import requests
url1 = "https://movie.douban.com"
html = requests.get(url1)
print(html.text)# 打印网页源代码
print(html.status_code)# 打印状态码
if html.status_code < 400:
    print("数据请求成功")
else:
    print("数据请求失败")

# html.content # 转换字节流
print(html.url)# 访问的网址
print(html.request.headers)# 输出请求头信息