from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium import webdriver
import TimeJudge


def JingDong(target_time):
    # 启动浏览器
    s = Service("engine/chromedriver.exe")
    driver = webdriver.Chrome(service=s)
    # 进入京东官网
    driver.get('https://www.jd.com/')
    # 创建行为链对象
    action = ActionChains(driver)
    # 点击登录
    element_login = driver.find_element(By.LINK_TEXT, "你好，请登录")
    element_login.click()
    # 提示用户登录账号
    input("请先登录京东账号(登录好请输入1并按下回车键)\n请输入1:")
    # 登录完毕后访问用户的购物车
    driver.get('https://cart.jd.com/cart_index')
    print("我已进入您的购物车")
    # 进入无限循环阶段，判断时间是否为秒杀商品对应的时间
    while True:
        # 调用判断时间函数
        TargetTime = TimeJudge.Time_Judge(target_time)
        if TargetTime:
            element_Shopping = driver.find_element(By.CLASS_NAME, 'common-submit-btn')
            action.move_to_element(element_Shopping)
            action.click(element_Shopping)
            # 执行
            action.perform()
            break
    # 提示用户是否完成订单并关闭浏览器
    result_shopping = input("是否完成订单，完成请扣1:")
    if int(result_shopping) == 1:
        print('已关闭浏览器，祝您生活愉快！')
        exit()