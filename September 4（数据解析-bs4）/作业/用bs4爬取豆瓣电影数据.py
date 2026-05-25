"""
1、导演，2、演员，3、类型
4、国家，5、语言，6、上映时间
"""
from bs4 import BeautifulSoup
import requests
from lxml import etree
url = "https://movie.douban.com/subject/1292052/"
headers = {
'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}
result = requests.get(url, headers=headers)
result.encoding = result.apparent_encoding

html_data = etree.HTML(result.text)
data = BeautifulSoup(result.text, "lxml")

# 获取导演
data_result = data.find_all('span', class_="attrs")[0]
director = data_result.text
print(director)

# 获取演员
data_result = data.find_all('span', class_="attrs")[2]
actors = data_result.text
print(actors)

# 获取电影类型
data_result = data.find_all('span', property="v:genre")
type1 = data_result[0]
type2 = data_result[1]
types = type2.text + type1.text
print(types)

# 获取电影产地
local = html_data.xpath("//*[@id='info']/text()[8]")[0]
print(local)

# 获取电影语言
language = html_data.xpath("//*[@id='info']/text()[10]")[0]
print(language)

# 获取电影上映时间
time = data.find_all("span", property="v:initialReleaseDate")[1].text
print(time)





