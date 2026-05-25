import requests
url = "https://fanyi.baidu.com/v2transapi"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/104.0.5112.102 Safari/537.36 Edg/104.0.1293.70",
    "Cookie": "BAIDUID_BFESS=D03C802CDF9FF6E75C93749CCAF3FFC3:FG=1; BIDUPSID=D03C802CDF9FF6E75C93749CCAF3FFC3; PSTM=1659410203; ZFY=nw1YPjtajEi6vFf:BsyQFFxfEDkSYJvNQYVQB:ABBIsHg:C; BDRCVFR[pRfErA7L2lD]=9xWipS8B-FspA7EnHc1QhPEUf; delPer=0; PSINO=7; H_PS_PSSID=; Hm_lvt_64ecd82404c51e03dc91cb9e8c025574=1661832536; APPGUIDE_10_0_2=1; REALTIME_TRANS_SWITCH=1; FANYI_WORD_SWITCH=1; HISTORY_SWITCH=1; SOUND_SPD_SWITCH=1; SOUND_PREFER_SWITCH=1; ab_sr=1.0.1_NDhkMTY5M2UzMmM2MWNlNjI2ZDNiMGM1ZjRlZmIzZTE2M2Q2NDk5ZTI1NGNjNmM2M2M2NWUzYzE5ZjNmYmJjM2NhNzU2YTViYWQyMTkxZDZlNDNiY2YzYzk2YTg2NzM3ZTliMDUwYjc2YzcyYTcwNTIwMzZlOTE2YTlhZTBiNzRkNzllZmZiMDQ3ZGIxMTM5MGZmMWQyNWFiYTk1N2Q2Zg==; Hm_lpvt_64ecd82404c51e03dc91cb9e8c025574=1661832552",
    "Acs-Token": "1661756568966_1661832552967_10zFJU9WnjdYmtJQQGvCunUV5/EN5i5e6AdkEy7fJiDSrcjBJjTojS+14//l8BZ7Ie8vDKj7pCffuFfQEOr5Aaj4IYnQFOiqTXP9tAdtZRgGi6aHOKOCIRkiUjP4rHCX8KLb6eBVxFeI9Hl9dP75HQCpOpKMkniZkGzbPsChNIRPqtxfsF6ig95kExI2OdTevaLrOqvF1A/gi717Trw3iOfvrXLLFt/1JHYQuIAWHAKllAW9HIMeUcj08eajK/nZg8cvgflb7uXMC4aY1FgO+CJNJczf105nLev+Len0xTAbr5xl6ccA8n7sBvP8rZAjX0Tv0nWK7NdNibM4PL2a0RgqjPkYyQQkjX3BElPiu9/F8ZHSaRtCL1513fanYE+L3m/ZuKys2tsbAY2rVT5nIw==",
    "Referer": "https://fanyi.baidu.com/?aldtype=16047"
}
data = {
    'from': 'zh',
    'to': 'en',
    'query': '苹果',
    'simple_means_flag': '3',
    'sign': '927377.705952',
    'token': 'f99de7274312b8a875baf47acac0e5c9',
    'domain': 'common'
}
html_data = requests.post(url, headers=headers, data=data)
dict_data = html_data.json()['trans_result']['data'][0]
print(dict_data['dst'])
print(dict_data['src'])