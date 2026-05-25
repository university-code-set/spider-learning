import time

while True:
    # 获取本地时间并格式化
    t = time.strftime('%Y-%m-%d %H:%M:%S')
    if t == '2022-09-24 16:03:00':
        print("时间到了")
        break
    else:
        print(f"当前时间{t}")
    time.sleep(1)
