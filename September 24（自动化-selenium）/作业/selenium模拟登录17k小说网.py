from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
# 导入行为链
from selenium.webdriver.common.action_chains import ActionChains

s = Service(r"D:\爬虫\chromedriver.exe")
driver = webdriver.Chrome(service=s)  # Chrome浏览器
driver.get('https://passport.17k.com/')
# 创建行为链对象
action = ActionChains(driver)
# 跳转至嵌套页面
element_iframe = driver.find_element(By.XPATH, '/html/body/iframe')
driver.switch_to.frame(element_iframe)
# 勾选选项
element_frame = driver.find_element(By.ID, 'protocol')
action.move_to_element(element_frame)
action.click(element_frame)
# 输入账号
element_agent = driver.find_element(By.XPATH, '/html/body/form/dl/dd[2]/input')
action.move_to_element(element_agent)
action.send_keys_to_element(element_agent, '19167820287')
# 输入密码
element_password = driver.find_element(By.XPATH, '/html/body/form/dl/dd[3]/input')
action.move_to_element(element_password)
action.send_keys_to_element(element_password, '-+52th20040218*')
# 点击登录
element_login = driver.find_element(By.XPATH, '/html/body/form/dl/dd[5]/input')
action.move_to_element(element_login)
action.click()
# 执行
action.perform()




