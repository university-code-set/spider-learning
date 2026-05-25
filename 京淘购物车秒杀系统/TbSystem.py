from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium import webdriver
import TimeJudge


def TaoBao(target_time):
    # 启动浏览器
    s = Service("engine/msedgedriver.exe")
    driver = webdriver.Edge(service=s)
    driver.get('https://www.taobao.com/')
    # 创建行为链对象
    action = ActionChains(driver)
    # 向淘宝登录页面发起请求
    driver.get('https://login.taobao.com/member/login.jhtml?spm=a21bo.jianhua.0.0.5af911d92DbAzJ&f=top&redirectURL=http%3A%2F%2Fwww.taobao.com%2F')
    # 切换二维码登录
    QR_Code = driver.find_element(By.XPATH, '//*[@id="login"]/div[1]/i')
    QR_Code.click()
    # 提示用户登录账号
    input("请先登录淘宝账号(登录好请输入1并按下回车键)\n请输入1:")
    # 登录完毕后访问用户的购物车
    driver.get('https://cart.taobao.com/cart.htm?spm=a21bo.jianhua.1997525049.1.5af911d9kZseEX&from=mini&ad_id=&am_id=&cm_id=&pm_id=1501036000a02c5c3739')
    print("我已进入您的购物车")
    # 勾选全选按钮
    All_Select = driver.find_element(By.XPATH, '//*[@id="J_SelectAll1"]/div/label')
    All_Select.click()
    print("已自动勾选全选按钮")
    # 进入无限循环阶段，判断时间是否为秒杀商品对应的时间
    while True:
        # 调用判断时间函数
        TargetTime = TimeJudge.Time_Judge(target_time)
        if TargetTime:
            # 点击购物
            element_Shopping = driver.find_element(By.XPATH, '//*[@id="J_Go"]/span')
            # element_Shopping.click()
            action.move_to_element(element_Shopping)
            action.click(element_Shopping)
            print("已自动为您购买商品,请及时付款哟!")
            # 执行
            action.perform()
            break
    # 提示用户是否完成订单并关闭浏览器
    result_shopping = input("是否完成订单，完成请扣1:")
    if int(result_shopping) == 1:
        print('已关闭浏览器，祝您生活愉快！')
        exit()