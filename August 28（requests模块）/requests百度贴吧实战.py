import requests
kw = {
    "kw": "王者荣耀"
}
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36"
}
proxies = {
    "HTTP": "43.132.132.54:8118"
}
url = "https://tieba.baidu.com/f"
html = requests.get(url, params=kw, headers=headers, proxies=proxies)
print(html.text)