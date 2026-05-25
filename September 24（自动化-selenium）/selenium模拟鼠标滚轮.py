from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import time

s = Service(r"D:\爬虫\chromedriver.exe")
driver = webdriver.Chrome(service=s)
driver.get('https://www.duitang.com/search/?kw=%E7%BE%8E%E5%A5%B3&type=feed')
# 下滑操作
for i in range(1, 200, 5):  # 实现网页下拉
    js = 'window.scrollTo(0,%s)' % (i * 100)
    driver.execute_script(js)
    time.sleep(0.3)
