from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
# 导入行为链
from selenium.webdriver.common.action_chains import ActionChains

s = Service(r"D:\爬虫\chromedriver.exe")
driver = webdriver.Chrome(service=s)  # Chrome浏览器
driver.get('https://www.baidu.com/')

# 创建行为链对象
action = ActionChains(driver)
# 获取输入框
element = driver.find_element(By.ID, 'kw')
# 将鼠标移动至输入框
action.move_to_element(element)
# 输入内容
action.send_keys_to_element(element, '你好百度')
# 获取搜索按钮对应的标签
button = driver.find_element(By.ID, 'su')
# 点击按钮
action.click(button)
# 执行
action.perform()
