import requests
import time
import hashlib

# 有道翻译支持的翻译类型
Chinese_list = ['中文-英语', '英语-中文', '中文-日语', '日语-中文', '中文-韩语', '韩语-中文', '中文-法语', '法语-中文', '中文-德语', '德语-中文', '中文-俄语', '俄语-中文', '中文-西班牙语', '西班牙语-中文', '中文-葡萄牙语', '葡萄牙语-中文', '中文-意大利语', '意大利语-中文', '中文-越南语', '越南语-中文', '中文-印尼语', '印尼语-中文', '中文-阿拉伯语', '阿拉伯语-中文', '中文-荷兰语', '荷兰语-中文', '中文-泰语', '泰语-中文']
English_list = ['zh-CHS-en', 'en-zh-CHS', 'zh-CHS-ja', 'ja-zh-CHS', 'zh-CHS-ko', 'ko-zh-CHS', 'zh-CHS-fr', 'fr-zh-CHS', 'zh-CHS-de', 'de-zh-CHS', 'zh-CHS-ru', 'ru-zh-CHS', 'zh-CHS-es', 'es-zh-CHS', 'zh-CHS-pt', 'pt-zh-CHS', 'zh-CHS-it', 'it-zh-CHS', 'zh-CHS-vi', 'vi-zh-CHS', 'zh-CHS-id', 'id-zh-CHS', 'zh-CHS-ar', 'ar-zh-CHS', 'zh-CHS-nl', 'nl-zh-CHS', 'zh-CHS-th', 'th-zh-CHS']

def parse_lts():
    """解析lts数据"""
    lts = str(int(time.time() * 1000))  # time.time()获取时间戳
    return lts

def parse_salt(lts):
    """解析salt数据"""
    salt = lts + '6'
    return salt

def parse_sign(user_input, salt):
    """解析sign数据"""
    hash_before_sign = f"fanyideskweb{user_input}{salt}Ygy_4c=r#e#4EX^NUGUc5"
    m = hashlib.md5()
    m.update(hash_before_sign.encode('utf-8'))
    sign = m.hexdigest()
    return sign

def Request(user_input, salt, sign, lts, from_language, to_language):
    """向有道翻译发送请求"""
    YouDao_url = 'https://fanyi.youdao.com/translate_o?smartresult=dict&smartresult=rule'
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.100 Safari/537.36',
        'Referer': 'https://fanyi.youdao.com/',
        'Cookie': 'OUTFOX_SEARCH_USER_ID=-1701062341@10.108.162.139; OUTFOX_SEARCH_USER_ID_NCOO=290409184.03515255; ___rl__test__cookies=1661863333006',
    }
    data = {
        'i': user_input,
        'from': from_language,
        'to': to_language,
        'smartresult': 'dict',
        'client': 'fanyideskweb',
        'salt': salt,
        'sign': sign,
        'lts': lts,
        'bv': 'b396e111b686137a6ec711ea651ad37c',
        'doctype': 'json',
        'version': '2.1',
        'keyfrom': 'fanyi.web',
        'action': 'FY_BY_REALTlME'
    }
    response = requests.post(YouDao_url, headers=headers, data=data)
    return response

def Translate_Later(response):
    """返回翻译后的结果"""
    translate_later = response.json()['translateResult'][0][0]['tgt']
    return translate_later

def youdao_main():
    """调用各个函数"""
    from_language = ''
    to_language = ''
    print("以下为有道翻译支持的翻译类型:")
    print('0-中文-英语\t1-英语-中文\t2-中文-日语\n3-日语-中文\t4-中文-韩语\t5-韩语-中文\t6-中文-法语\n7-法语-中文\t8-中文-德语\t9-德语-中文\n10-中文-俄语\t11-俄语-中文\t12-中文-西班牙语\n13-西班牙语-中文\t14-中文-葡萄牙语\t15-葡萄牙语-中文\n16-中文-意大利语\t17-意大利语-中文\t18-中文-越南语\n19-越南语-中文\t20-中文-印尼语\t21-印尼语-中文\n22-中文-阿拉伯语\t23-阿拉伯语-中文\t24-中文-荷兰语\n25-荷兰语-中文\t26-中文-泰语\t27-泰语-中文')
    user_select = input("请输入序号:")
    if English_list[int(user_select)].startswith('zh-CHS'):
        from_language = 'zh-CHS'
        to_language = English_list[int(user_select)][len('zh-CHS') + 1:]
    elif not English_list[int(user_select)].startswith('zh-CHS'):
        from_language = English_list[int(user_select)].split('-')[0]
        to_language = 'zh-CHS'
    user_input = input("请输入你想翻译的字/词/句子:")
    print("正在为您翻译中……")
    lts = parse_lts()
    salt = parse_salt(lts)
    sign = parse_sign(user_input, salt)
    response = Request(user_input, salt, sign, lts, from_language, to_language)
    result = Translate_Later(response)
    print(f"您的输入为:{user_input}")
    print(f"翻译后的结果为:{result}")
    return result







