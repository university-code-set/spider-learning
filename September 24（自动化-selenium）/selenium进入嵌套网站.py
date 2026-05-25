from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By

s = Service(r"D:\爬虫\chromedriver.exe")
driver = webdriver.Chrome(service=s)
# 向网站发出请求
driver.get('https://tieba.baidu.com/')
# 找到对应的标签
element = driver.find_element(By.ID, 'iframeu6739266_0')
# 跳到另一个页面
driver.switch_to.frame(element)
# 找到另一个网页对应的标签
bottom = driver.find_element(By.ID, 'title0')
# 点击
bottom.click()
