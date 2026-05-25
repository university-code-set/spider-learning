"""
检查数据是否在链接中
"""
import urllib.parse as p
import urllib.request as r
dict_data = {
    "wd":"宝马"
}
result1 = p.urlencode(dict_data)# 编码
result2 = p.unquote(result1)# 解码
print(f"编码的结果为:{result1}")
print(f"解码的结果为:{result2}")

url = "https://www.baidu.com"
result_url = r.Request(url=url)
html = r.urlopen(result_url)
print(html)