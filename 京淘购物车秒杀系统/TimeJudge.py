import time


def Time_Judge(target_time):
    while True:
        # 持续获取当前时间
        now_time = time.strftime('%Y-%m-%d %H:%M:%S')
        if now_time == target_time:
            print(f"当前时间:{now_time},秒杀开始!")
            return True
        else:
            print(f"秒杀时间未到,当前时间为:{now_time}")
            time.sleep(1)
            return False

now_time = time.strftime('%Y-%m-%d %H:%M:%S')
print(now_time)