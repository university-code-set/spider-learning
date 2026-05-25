import re
import requests
from lxml import etree
url1 = "https://www.douguo.com/caipu/%E7%83%AD%E8%8F%9C"
headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36'
}
result1 = requests.get(url1, headers=headers)
# 获取菜的具体链接
href_data = re.findall('<a class="cook-img" href="(.*?)" style="background-size: cover;position: relative;" title=".*?" target="_blank">', result1.text)
f = open("豆果美食网数据.txt", "w", encoding="utf-8")
for url_i in href_data:
    # 新的url
    url2 = f"https://www.douguo.com/{url_i}"
    # 向服务器再次发起请求
    result2 = requests.get(url2, headers=headers)
    html_data = etree.HTML(result2.text)
    # 获取菜名
    title = re.findall('<h1 class="title text-lips"  style="display: inline-block">(.*?)</h1>', result2.text)
    # 获取配料
    materials = re.findall('<span class="scname"><a href=".*?" target="_blank">(.*?)</a></span>', result2.text)
    # 获取配料用量
    number = re.findall("<span class='right scnum'>(.*?)</span>", result2.text)
    # 获取制作步骤
    steps_datas = html_data.xpath('//*[@id="left"]/div[4]/div/div/text()')
    # 解析制作步骤
    a = "".join(steps_datas)
    b = re.findall('\S', a)# 去除空格
    steps = "".join(b)
    # 创建字典以储存配料及其用量
    dict_data = {}
    datas = zip(materials, number)
    # 异常处理，防止菜名中存在特殊符号从而影响程序的正常进行;若菜名异常则跳出本次循环
    try:
        f.write(f"菜名:{title[0]}\n")
    except:
        continue
    f.write(f"配料:")
    # 将配料及其用量存放在一个字典中
    for m, n in datas:
        dict_data[m] = n
    # 通过迭代，将字典里的数据以键值对的形式写入文件中
    for name in dict_data:
        f.write(f"{name,dict_data[name]}")
    f.write(f"\n制作步骤:\n{steps}")
    f.write("\n\n")
print("信息爬取成功！")
f.close()






