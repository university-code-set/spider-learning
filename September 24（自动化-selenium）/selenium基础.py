from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

s = Service(r"D:\爬虫\chromedriver.exe")
driver = webdriver.Chrome(service=s)
# 向网页发送请求
driver.get("https://www.baidu.com")
# 找元素
element = driver.find_element(By.ID, "kw")
# 点击元素
element.click()
# 写入内容
element.send_keys("百度一下")
# 找到百度一下这个按钮
bottom = driver.find_element(By.ID, "su")
# 点击按钮
bottom.click()
# 打印网页资源
# 输出的网页资源不是源代码，而是动态元素页
# print(driver.page_source)

# 新建标签页
js = "window.open('https://www.4399.com/')"
driver.execute_script(js)

# 获取当前所有标签页的列表
current_windows = driver.window_handles
# 根据标签页句柄列表进行切换
driver.switch_to.window(current_windows[0])# 第一个标签页

# 退出当前iframe页面返回主页面
driver.switch_to.default_content()