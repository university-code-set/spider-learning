import requests
url = "https://www.baidu.com/img/PCtm_d9c8750bed0b3c7d089fa7d55720d6cf.png"
# 获取图片的名字
image_name = url.split("/")[-1]
headers = {
"User-Agent":"Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36"
}
html = requests.get(url, headers=headers)
# 图片这些二进制数据不需要编码
with open(image_name, "wb+") as f:
    # 爬取图片、视频等字节流数据保存时需要用content
    f.write(html.content)