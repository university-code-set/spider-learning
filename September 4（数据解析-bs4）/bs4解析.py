from bs4 import BeautifulSoup
import re
f = open("链家网二手房数据.html", "r", encoding="utf-8")
data = f.read()
f.close()
data1 = BeautifulSoup(data, "lxml")
print(data1.title)
print(data1.html.attrs)  # 获取html的属性
print(data1.meta.attrs)  # 获取meta里的属性
print(data1.meta['content'])  # 获取meta里的具体数据
print(data1.meta.get('content'))  # 获取meta里的具体数据，尽量用这种方法
print(data1.title.string)  # 获取注释
print(data1.title.text)  # 获取注释
print(data1.find())  # 提取最近一个满足要求的数据
# print(data1.find_all('标签', '属性'))
