import requests
import time
import hashlib
import execjs

url = "https://fanyi.youdao.com/translate_o?smartresult=dict&smartresult=rule"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36',
    'Referer': 'https://fanyi.youdao.com/',
    'Cookie': 'OUTFOX_SEARCH_USER_ID=-1701062341@10.108.162.139; OUTFOX_SEARCH_USER_ID_NCOO=290409184.03515255; ___rl__test__cookies=1661863333006',
}
# 用户输入的值
e = '香蕉'
# lts参数
r = str(int(time.time()*1000))
# salt参数
i = r + '5'
sign = "fanyideskweb" + e + i + "Ygy_4c=r#e#4EX^NUGUc5"
# 将sign进行哈希
m = hashlib.md5()
m.update(sign.encode('utf-8'))

data = {
    'i': e,
    'from': 'AUTO',
    'to': 'AUTO',
    'smartresult': 'dict',
    'client': 'fanyideskweb',
    'salt': i,
    'sign': m.hexdigest(),
    'lts': r,
    'bv': 'b396e111b686137a6ec711ea651ad37c',
    'doctype': 'json',
    'version': '2.1',
    'keyfrom': 'fanyi.web',
    'action': 'FY_BY_REALTlME'
}
result = requests.post(url, headers=headers, data=data)
translate_before = result.json()['translateResult'][0][0]['src']
translate_later = result.json()['translateResult'][0][0]['tgt']
print(f"用户输入:{translate_before}")
print(f"翻译结果:{translate_later}")
