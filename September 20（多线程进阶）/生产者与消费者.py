import random
import threading
lock = threading.Lock()
g_money = 100000
# 挣钱函数
def add_money(i):
        global g_money
        m1 = random.randint(1000, 10000)# 挣的钱
        lock.acquire()
        g_money = g_money + m1
        lock.release()
        print(f"第{i}个人挣了{m1}钱")

# 减钱函数
def reduce_money():
    global g_money
    m2 = random.randint(1000, 10000)  # 花的钱
    lock.acquire()
    g_money = g_money - m2
    lock.release()

# 两个人在挣钱
for i in range(1, 3):
    t1 = threading.Thread(target=add_money, args=(i,))
    t1.start()

# 三个人在花钱
for i in range(3):
    t1 = threading.Thread(target=reduce_money)
    t1.start()