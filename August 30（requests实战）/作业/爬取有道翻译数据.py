import requests
url = "https://fanyi.youdao.com/translate_o?smartresult=dict&smartresult=rule"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36',
    'Referer': 'https://fanyi.youdao.com/',
    'Cookie': 'OUTFOX_SEARCH_USER_ID=-1701062341@10.108.162.139; OUTFOX_SEARCH_USER_ID_NCOO=290409184.03515255; ___rl__test__cookies=1661863333006',
}
data = {
    'i': '苹果',
    'from': 'AUTO',
    'to': 'AUTO',
    'smartresult': 'dict',
    'client': 'fanyideskweb',
    'salt': '16618633330096',
    'sign': '7ed8d6777ed84da665bdfc3eb5816bab',
    'lts': '1661863333009',
    'bv': 'b396e111b686137a6ec711ea651ad37c',
    'doctype': 'json',
    'version': '2.1',
    'keyfrom': 'fanyi.web',
    'action': 'FY_BY_REALTlME'
}
result = requests.post(url, headers=headers, data=data)
# print(result.json())
# 获取翻译前的信息
Chinese = result.json()['translateResult'][0][0]['src']
# 获取翻译后的信息
English = result.json()['translateResult'][0][0]['tgt']

print(f"输入的结果为:{Chinese}")
print(f"翻译后的结果为:{English}")