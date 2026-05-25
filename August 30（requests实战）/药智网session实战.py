import requests

url1 = "https://www.yaozh.com/login"
url2 = 'https://www.yaozh.com/member/'
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.5112.102 Safari/537.36 Edg/104.0.1293.70",
}
data = {
    'type': '0',
    'username': '18670221752',
    'pwd': 'a13641481495',
    'country': '86_zh-CN',
    'formhash': '4BA22BA1E2',
    'backurl': 'https%3A%2F%2Fwww.yaozh.com%2F'
}
session = requests.Session()
result1 = session.post(url1, headers=headers, data=data)
result2 = session.get(url2, headers=headers)
print(result1.text)
print(result2.text)
