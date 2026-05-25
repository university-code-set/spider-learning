from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

s = Service(r"D:\爬虫\chromedriver.exe")
driver = webdriver.Chrome(service=s)
driver.get('https://kyfw.12306.cn/otn/regist/init')
# 获取表单对应的标签
element = driver.find_element(By.ID, 'cardType')
# 选择标签
select_element = Select(element)
# 获取表单内容
# select_element.select_by_visible_text('港澳台居民居住证')# 通过文本来获取表单
# select_element.select_by_index(1)# 通过下标来获取下拉表单
select_element.select_by_value('C')  # 通过值来获取
