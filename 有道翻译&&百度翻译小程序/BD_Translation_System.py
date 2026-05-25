import requests
import execjs
import time

# 百度翻译支持的翻译类型
English_List = ['zh-jp', 'zh-jpka', 'zh-th', 'zh-fra', 'zh-en', 'zh-spa', 'zh-kor', 'zh-tr', 'zh-vie', 'zh-ms', 'zh-de',
                 'zh-ru', 'zh-ir', 'zh-ara', 'zh-est', 'zh-be', 'zh-bul', 'zh-hi', 'zh-is', 'zh-pl', 'zh-fa', 'zh-dan', 'zh-tl',
                 'zh-fin', 'zh-nl', 'zh-ca', 'zh-cs', 'zh-hr', 'zh-lv', 'zh-lt', 'zh-rom', 'zh-af', 'zh-no', 'zh-pt_BR',
                 'zh-pt', 'zh-swe', 'zh-sr', 'zh-eo', 'zh-sk', 'zh-slo', 'zh-sw', 'zh-uk', 'zh-iw', 'zh-el', 'zh-hu', 'zh-hy',
                 'zh-it', 'zh-id', 'zh-sq', 'zh-am', 'zh-as', 'zh-az', 'zh-eu', 'zh-bn', 'zh-bs', 'zh-gl', 'zh-ka', 'zh-gu',
                 'zh-ha', 'zh-ig', 'zh-iu', 'zh-ga', 'zh-zu', 'zh-kn', 'zh-kk', 'zh-ky', 'zh-lb', 'zh-mk', 'zh-mt', 'zh-mi',
                 'zh-mr', 'zh-ne', 'zh-or', 'zh-pa', 'zh-qu', 'zh-tn', 'zh-si', 'zh-ta', 'zh-tt', 'zh-te', 'zh-ur', 'zh-uz',
                 'zh-cy', 'zh-yo', 'zh-yue', 'zh-wyw', 'zh-cht',
                 'jp-zh', 'jpka-zh', 'th-zh', 'fra-zh', 'en-zh', 'spa-zh', 'kor-zh', 'tr-zh', 'vie-zh', 'ms-zh', 'de-zh',
                 'ru-zh', 'ir-zh', 'ara-zh', 'est-zh', 'be-zh', 'bul-zh', 'hi-zh', 'is-zh', 'pl-zh', 'fa-zh', 'dan-zh', 'tl-zh',
                 'fin-zh', 'nl-zh', 'ca-zh', 'cs-zh', 'hr-zh', 'lv-zh', 'lt-zh', 'rom-zh', 'af-zh', 'no-zh', 'pt_BR-zh',
                 'pt-zh', 'swe-zh', 'sr-zh', 'eo-zh', 'sk-zh', 'slo-zh', 'sw-zh', 'uk-zh', 'iw-zh', 'el-zh', 'hu-zh', 'hy-zh',
                 'it-zh', 'id-zh', 'sq-zh', 'am-zh', 'as-zh', 'az-zh', 'eu-zh', 'bn-zh', 'bs-zh', 'gl-zh', 'ka-zh', 'gu-zh',
                 'ha-zh', 'ig-zh', 'iu-zh', 'ga-zh', 'zu-zh', 'kn-zh', 'kk-zh', 'ky-zh', 'lb-zh', 'mk-zh', 'mt-zh', 'mi-zh',
                 'mr-zh', 'ne-zh', 'or-zh', 'pa-zh', 'qu-zh', 'tn-zh', 'si-zh', 'ta-zh', 'tt-zh', 'te-zh', 'ur-zh', 'uz-zh',
                 'cy-zh', 'yo-zh', 'yue-zh', 'wyw-zh', 'cht-zh']

Chinese_List = ['中文-日语', '中文-日语假名', '中文-泰语', '中文-法语', '中文-英语', '中文-西班牙语', '中文-韩语', '中文-土耳其语', '中文-越南语', '中文-马来语', '中文-德语',
                 '中文-俄语', '中文-伊朗语', '中文-阿拉伯语', '中文-爱沙尼亚语', '中文-白俄罗斯语', '中文-保加利亚语', '中文-印地语', '中文-冰岛语', '中文-波兰语', '中文-波斯语',
                 '中文-丹麦语', '中文-菲律宾语', '中文-芬兰语', '中文-荷兰语', '中文-加泰罗尼亚语', '中文-捷克语', '中文-克罗地亚语', '中文-拉脱维亚语', '中文-立陶宛语', '中文-罗马尼亚语',
                 '中文-南非语', '中文-挪威语', '中文-巴西语', '中文-葡萄牙语', '中文-瑞典语', '中文-塞尔维亚语', '中文-世界语', '中文-斯洛伐克语', '中文-斯洛文尼亚语', '中文-斯瓦希里语',
                 '中文-乌克兰语', '中文-希伯来语', '中文-希腊语', '中文-匈牙利语', '中文-亚美尼亚语', '中文-意大利语', '中文-印尼语', '中文-阿尔巴尼亚语', '中文-阿姆哈拉语', '中文-阿萨姆语',
                 '中文-阿塞拜疆语', '中文-巴斯克语', '中文-孟加拉语', '中文-波斯尼亚语', '中文-加利西亚语', '中文-格鲁吉亚语', '中文-古吉拉特语', '中文-豪萨语', '中文-伊博语',
                 '中文-因纽特语', '中文-爱尔兰语', '中文-祖鲁语', '中文-卡纳达语', '中文-哈萨克语', '中文-吉尔吉斯语', '中文-卢森堡语', '中文-马其顿语', '中文-马耳他语', '中文-毛利语',
                 '中文-马拉提语', '中文-尼泊尔语', '中文-奥利亚语', '中文-旁遮普语', '中文-凯楚亚语', '中文-塞茨瓦纳语', '中文-僧加罗语', '中文-泰米尔语', '中文-塔塔尔语', '中文-泰卢固语',
                 '中文-乌尔都语', '中文-乌兹别克语', '中文-威尔士语', '中文-约鲁巴语', '中文-粤语', '中文-文言文', '中文-中文繁体',
                 '日语-中文', '日语假名-中文', '泰语-中文', '法语-中文', '英语-中文', '西班牙语-中文', '韩语-中文', '土耳其语-中文', '越南语-中文', '马来语-中文', '德语-中文',
                 '俄语-中文', '伊朗语-中文', '阿拉伯语-中文', '爱沙尼亚语-中文', '白俄罗斯语-中文', '保加利亚语-中文', '印地语-中文', '冰岛语-中文', '波兰语-中文', '波斯语-中文',
                 '丹麦语-中文', '菲律宾语-中文', '芬兰语-中文', '荷兰语-中文', '加泰罗尼亚语-中文', '捷克语-中文', '克罗地亚语-中文', '拉脱维亚语-中文', '立陶宛语-中文', '罗马尼亚语-中文',
                 '南非语-中文', '挪威语-中文', '巴西语-中文', '葡萄牙语-中文', '瑞典语-中文', '塞尔维亚语-中文', '世界语-中文', '斯洛伐克语-中文', '斯洛文尼亚语-中文', '斯瓦希里语-中文',
                 '乌克兰语-中文', '希伯来语-中文', '希腊语-中文', '匈牙利语-中文', '亚美尼亚语-中文', '意大利语-中文', '印尼语-中文', '阿尔巴尼亚语-中文', '阿姆哈拉语-中文', '阿萨姆语-中文',
                 '阿塞拜疆语-中文', '巴斯克语-中文', '孟加拉语-中文', '波斯尼亚语-中文', '加利西亚语-中文', '格鲁吉亚语-中文', '古吉拉特语-中文', '豪萨语-中文', '伊博语-中文',
                 '因纽特语-中文', '爱尔兰语-中文', '祖鲁语-中文', '卡纳达语-中文', '哈萨克语-中文', '吉尔吉斯语-中文', '卢森堡语-中文', '马其顿语-中文', '马耳他语-中文', '毛利语-中文',
                 '马拉提语-中文', '尼泊尔语-中文', '奥利亚语-中文', '旁遮普语-中文', '凯楚亚语-中文', '塞茨瓦纳语-中文', '僧加罗语-中文', '泰米尔语-中文', '塔塔尔语-中文', '泰卢固语-中文',
                 '乌尔都语-中文', '乌兹别克语-中文', '威尔士语-中文', '约鲁巴语-中文', '粤语-中文', '文言文-中文', '中文繁体-中文']

list2 = ['0-中文-日语', '1-中文-日语假名', '2-中文-泰语', '3-中文-法语', '4-中文-英语', '5-中文-西班牙语', '6-中文-韩语', '7-中文-土耳其语', '8-中文-越南语', '9-中文-马来语', '10-中文-德语', '11-中文-俄语', '12-中文-伊朗语', '13-中文-阿拉伯语', '14-中文-爱沙尼亚语', '15-中文-白俄罗斯语', '16-中文-保加利亚语', '17-中文-印地语', '18-中文-冰岛语', '19-中文-波兰语', '20-中文-波斯语', '21-中文-丹麦语', '22-中文-菲律宾语', '23-中文-芬兰语', '24-中文-荷兰语', '25-中文-加泰罗尼亚语', '26-中文-捷克语', '27-中文-克罗地亚语', '28-中文-拉脱维亚语', '29-中文-立陶宛语', '30-中文-罗马尼亚语', '31-中文-南非语', '32-中文-挪威语', '33-中文-巴西语', '34-中文-葡萄牙语', '35-中文-瑞典语', '36-中文-塞尔维亚语', '37-中文-世界语', '38-中文-斯洛伐克语', '39-中文-斯洛文尼亚语', '40-中文-斯瓦希里语', '41-中文-乌克兰语', '42-中文-希伯来语', '43-中文-希腊语', '44-中文-匈牙利语', '45-中文-亚美尼亚语', '46-中文-意大利语', '47-中文-印尼语', '48-中文-阿尔巴尼亚语', '49-中文-阿姆哈拉语', '50-中文-阿萨姆语', '51-中文-阿塞拜疆语', '52-中文-巴斯克语', '53-中文-孟加拉语', '54-中文-波斯尼亚语', '55-中文-加利西亚语', '56-中文-格鲁吉亚语', '57-中文-古吉拉特语', '58-中文-豪萨语', '59-中文-伊博语', '60-中文-因纽特语', '61-中文-爱尔兰语', '62-中文-祖鲁语', '63-中文-卡纳达语', '64-中文-哈萨克语', '65-中文-吉尔吉斯语', '66-中文-卢森堡语', '67-中文-马其顿语', '68-中文-马耳他语', '69-中文-毛利语', '70-中文-马拉提语', '71-中文-尼泊尔语', '72-中文-奥利亚语', '73-中文-旁遮普语', '74-中文-凯楚亚语', '75-中文-塞茨瓦纳语', '76-中文-僧加罗语', '77-中文-泰米尔语', '78-中文-塔塔尔语', '79-中文-泰卢固语', '80-中文-乌尔都语', '81-中文-乌兹别克语', '82-中文-威尔士语', '83-中文-约鲁巴语', '84-中文-粤语', '85-中文-文言文', '86-中文-中文繁体', '87-日语-中文', '88-日语假名-中文', '89-泰语-中文', '90-法语-中文', '91-英语-中文', '92-西班牙语-中文', '93-韩语-中文', '94-土耳其语-中文', '95-越南语-中文', '96-马来语-中文', '97-德语-中文', '98-俄语-中文', '99-伊朗语-中文', '100-阿拉伯语-中文', '101-爱沙尼亚语-中文', '102-白俄罗斯语-中文', '103-保加利亚语-中文', '104-印地语-中文', '105-冰岛语-中文', '106-波兰语-中文', '107-波斯语-中文', '108-丹麦语-中文', '109-菲律宾语-中文', '110-芬兰语-中文', '111-荷兰语-中文', '112-加泰罗尼亚语-中文', '113-捷克语-中文', '114-克罗地亚语-中文', '115-拉脱维亚语-中文', '116-立陶宛语-中文', '117-罗马尼亚语-中文', '118-南非语-中文', '119-挪威语-中文', '120-巴西语-中文', '121-葡萄牙语-中文', '122-瑞典语-中文', '123-塞尔维亚语-中文', '124-世界语-中文', '125-斯洛伐克语-中文', '126-斯洛文尼亚语-中文', '127-斯瓦希里语-中文', '128-乌克兰语-中文', '129-希伯来语-中文', '130-希腊语-中文', '131-匈牙利语-中文', '132-亚美尼亚语-中文', '133-意大利语-中文', '134-印尼语-中文', '135-阿尔巴尼亚语-中文', '136-阿姆哈拉语-中文', '137-阿萨姆语-中文', '138-阿塞拜疆语-中文', '139-巴斯克语-中文', '140-孟加拉语-中文', '141-波斯尼亚语-中文', '142-加利西亚语-中文', '143-格鲁吉亚语-中文', '144-古吉拉特语-中文', '145-豪萨语-中文', '146-伊博语-中文', '147-因纽特语-中文', '148-爱尔兰语-中文', '149-祖鲁语-中文', '150-卡纳达语-中文', '151-哈萨克语-中文', '152-吉尔吉斯语-中文', '153-卢森堡语-中文', '154-马其顿语-中文', '155-马耳他语-中文', '156-毛利语-中文', '157-马拉提语-中文', '158-尼泊尔语-中文', '159-奥利亚语-中文', '160-旁遮普语-中文', '161-凯楚亚语-中文', '162-塞茨瓦纳语-中文', '163-僧加罗语-中文', '164-泰米尔语-中文', '165-塔塔尔语-中文', '166-泰卢固语-中文', '167-乌尔都语-中文', '168-乌兹别克语-中文', '169-威尔士语-中文', '170-约鲁巴语-中文', '171-粤语-中文', '172-文言文-中文', '173-中文繁体-中文']

def parse(user_input):
    """解析js函数并返回sign参数"""
    # 读取js文件并返回读取结果
    f = open('baidu_js.js', 'r', encoding='utf-8')
    js_data = f.read()
    f.close()
    # 对js文件进行编码
    js_code = execjs.compile(js_data)
    # 返回js函数运行结果
    sign = js_code.call('exports', user_input)
    return sign


def Request(user_input, sign, from_language, to_language):
    """请求函数(向百度翻译发起请求)"""
    BaiDu_url = 'https://fanyi.baidu.com/v2transapi'
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/106.0.0.0 Safari/537.36",
        "Cookie": "BAIDUID_BFESS=D03C802CDF9FF6E75C93749CCAF3FFC3:FG=1; BIDUPSID=D03C802CDF9FF6E75C93749CCAF3FFC3; PSTM=1659410203; ZFY=nw1YPjtajEi6vFf:BsyQFFxfEDkSYJvNQYVQB:ABBIsHg:C; BDRCVFR[pRfErA7L2lD]=9xWipS8B-FspA7EnHc1QhPEUf; delPer=0; PSINO=7; H_PS_PSSID=; Hm_lvt_64ecd82404c51e03dc91cb9e8c025574=1661832536; APPGUIDE_10_0_2=1; REALTIME_TRANS_SWITCH=1; FANYI_WORD_SWITCH=1; HISTORY_SWITCH=1; SOUND_SPD_SWITCH=1; SOUND_PREFER_SWITCH=1; ab_sr=1.0.1_NDhkMTY5M2UzMmM2MWNlNjI2ZDNiMGM1ZjRlZmIzZTE2M2Q2NDk5ZTI1NGNjNmM2M2M2NWUzYzE5ZjNmYmJjM2NhNzU2YTViYWQyMTkxZDZlNDNiY2YzYzk2YTg2NzM3ZTliMDUwYjc2YzcyYTcwNTIwMzZlOTE2YTlhZTBiNzRkNzllZmZiMDQ3ZGIxMTM5MGZmMWQyNWFiYTk1N2Q2Zg==; Hm_lpvt_64ecd82404c51e03dc91cb9e8c025574=1661832552",
        "Acs-Token": "1661756568966_1661832552967_10zFJU9WnjdYmtJQQGvCunUV5/EN5i5e6AdkEy7fJiDSrcjBJjTojS+14//l8BZ7Ie8vDKj7pCffuFfQEOr5Aaj4IYnQFOiqTXP9tAdtZRgGi6aHOKOCIRkiUjP4rHCX8KLb6eBVxFeI9Hl9dP75HQCpOpKMkniZkGzbPsChNIRPqtxfsF6ig95kExI2OdTevaLrOqvF1A/gi717Trw3iOfvrXLLFt/1JHYQuIAWHAKllAW9HIMeUcj08eajK/nZg8cvgflb7uXMC4aY1FgO+CJNJczf105nLev+Len0xTAbr5xl6ccA8n7sBvP8rZAjX0Tv0nWK7NdNibM4PL2a0RgqjPkYyQQkjX3BElPiu9/F8ZHSaRtCL1513fanYE+L3m/ZuKys2tsbAY2rVT5nIw==",
        "Referer": "https://fanyi.baidu.com/?aldtype=16047"
    }
    data = {
        'from': from_language,
        'to': to_language,
        'query': user_input,
        'simple_means_flag': '3',
        'sign': sign,
        'token': 'f99de7274312b8a875baf47acac0e5c9',
        'domain': 'common'
    }
    response = requests.post(BaiDu_url, headers=headers, data=data)
    return response


def Translate_Later(response):
    """解析json文件函数(返回翻译后的结果)"""
    translate_later = response.json()['trans_result']['data'][0]['dst']
    return translate_later


def baidu_main():
    """调用各个函数"""
    print("以下为百度翻译支持的翻译类型:")
    time.sleep(1)
    # 迭代
    j = 0
    for i in list2:
        print(i, end="\t")
        if j % 5 == 0:
            print("")
        j = j + 1
    user_select = input("\n请输入序号:")
    if English_List[int(user_select)].startswith('zh'):
        from_language = 'zh'
        to_language = English_List[int(user_select)].split('-')[1]
    else:
        from_language = English_List[int(user_select)].split('-')[0]
        to_language = 'zh'
    user_input = input("请输入你想翻译的字/词/句子:")
    print("正在为您翻译中……")
    sign = parse(user_input)
    response = Request(user_input, sign, from_language, to_language)
    result = Translate_Later(response)
    print(f"您的输入为:{user_input}")
    print(f"翻译后的结果为:{result}")
    return result








