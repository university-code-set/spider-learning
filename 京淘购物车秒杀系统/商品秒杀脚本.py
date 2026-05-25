import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service


class Shopping(object):
    def __init__(self, target_time):
        option = webdriver.EdgeOptions()
        option.add_experimental_option('detach', True)
        service = Service('engine/msedgedriver.exe')  # 以edge浏览器为引擎
        self.driver = webdriver.Edge(service=service, options=option)
        self.target_time = target_time  # 商品秒杀时间

    def jd_shopping(self):
        """京东秒杀"""
        self.driver.get('https://www.jd.com/')  # 打开京东首页
        self.driver.find_element(By.LINK_TEXT, '你好，请登录').click()
        print("请打开手机京东并扫码登录")
        # 判断用户是否登录
        while True:
            try:
                # 若能找到该元素，则用户未登录，跳过本次循环
                self.driver.find_element(By.CLASS_NAME, 'checked')
                continue
            except:
                # 若找不到该元素，则用户已登录，访问用户的购物车并结束循环
                self.driver.get('https://cart.jd.com/cart_index')
                print("我已进入您的购物车")
                break
        # 判断当前时间是否到达商品秒杀时间
        while True:
            if self.time_judge():
                self.driver.find_element(By.CLASS_NAME, 'common-submit-btn').click()
                print("已自动帮您抢购，记得提交订单哟！")
                break

    def tb_shopping(self):
        """淘宝秒杀"""
        self.driver.get('https://www.taobao.com/')  # 打开淘宝首页
        self.driver.find_element(By.LINK_TEXT, '登录').click()
        handles = self.driver.window_handles  # 获取所有句柄
        self.driver.switch_to.window(handles[1])  # 切换到第二个句柄
        self.driver.find_element(By.XPATH, '//*[@id="login"]/div[1]/i').click()  # 切换到二维码登录
        # 判断用户是否登录
        while True:
            try:
                # 若能找到该元素，则用户未登录，跳过本次循环
                self.driver.find_element(By.CLASS_NAME, 'light-link')
                continue
            except:
                # 若找不到该元素，则用户已登录，访问用户的购物车并结束循环
                time.sleep(6)
                self.driver.get('https://cart.taobao.com/cart.htm')
                print("我已进入您的购物车")
                break
        self.driver.find_element(By.XPATH, '//*[@id="J_SelectAll1"]/div/label').click()  # 全选购物车商品
        print("已自动全选购物车商品")
        # 判断当前时间是否到达商品秒杀时间
        while True:
            if self.time_judge():
                self.driver.find_element(By.XPATH, '//*[@id="J_Go"]/span').click()
                print("已自动帮您抢购，记得提交订单哟！")
                break

    def time_judge(self):
        """判断当前时间是否为商品秒杀时间"""
        while True:
            now_time = time.strftime('%Y-%m-%d %H:%M:%S')  # 获取当前时间
            if now_time == self.target_time:
                print(f"当前时间：{now_time}，抢购开始！")
                return True
            else:
                print(f"抢购时间未到，当前时间为：{now_time}")
                time.sleep(0.5)
                return False

    def __str__(self):
        return "购物车秒杀脚本类"


if __name__ == '__main__':
    shopping_time = '2023-01-04 21:08:30'  # 商品秒杀时间
    robot = Shopping(shopping_time)
    robot.tb_shopping()
