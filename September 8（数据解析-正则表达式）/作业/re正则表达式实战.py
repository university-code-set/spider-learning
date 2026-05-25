import requests
import re
url1 = "https://so.gushiwen.cn/gushi/tangshi.aspx"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}
f = open("re正则抓取七言绝句.txt", "w", encoding="utf-8")
result1 = requests.get(url1, headers=headers)
href_data = re.findall('<a href="(.*?)" target="_blank">.*?</a>', result1.text)[:29]

for i_url in href_data:
    url2 = f"https://so.gushiwen.cn/{i_url}"
    result2 = requests.get(url2, headers=headers)
    title = re.findall('<h1 style="font-size:20px; line-height:22px; height:22px; margin-bottom:10px;">(.*?)</h1>', result2.text)[:29]
    author = re.findall('<p class="source"><a href=".*?">(.*?)</a> <a href=".*?">.*?</a></p>', result2.text)[:29]
    content = re.findall('<meta name="description" content="(.*?)" />', result2.text)[:29]
    poetry = zip(title, author, content)
    for a, b, c in poetry:
        f.write(f"{a}\n{b}\n{c}\n\n")
f.close()


