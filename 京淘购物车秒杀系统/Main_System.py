import time
import JdSystem
import TbSystem

print('<---欢迎进入京淘购物车秒杀系统--->')
time.sleep(2)
print("使用该系统前请先确保您的网络畅通哟！")
time.sleep(1.5)
now_time = time.strftime('%Y-%m-%d %H:%M:%S')
print(f"请参照时间标准格式:{now_time}(当前时间)")
time.sleep(2)
while True:
    # 提示用户选择京东或淘宝
    result = input("请选择京东或淘宝:京东-1 淘宝-2\n")
    # 用户选择京东
    if int(result) == 1:
        while True:
            target_time = input("请输入秒杀的时间(复制标准时间下来并修改):\n")
            if len(target_time) == 19:
                print("已自动为您打开京东！")
                break
            else:
                print("时间输入格式不正确哟，请重新输入！")
        # 调用相应函数并传入参数
        JdSystem.JingDong(target_time)
    # 用户选择淘宝
    elif int(result) == 2:
        while True:
            target_time = input("请输入秒杀的时间(复制标准时间下来并修改):\n")
            if len(target_time) == 19:
                print("已自动为您打开淘宝！")
                break
            else:
                print("时间输入格式不正确哟，请重新输入！")
        # 调用相应函数并传入参数
        TbSystem.TaoBao(target_time)
    # 当用户输入1和2以外的数字时返回提示说明
    else:
        result_select = input('您选择的平台该系统暂不支持哟！是否继续使用该系统？是-1 否-2:')
        if int(result_select) == 2:
            print("已安全退出系统")
            break



