import time
from concurrent.futures import ThreadPoolExecutor

def a(i):
    """打印 i"""
    print(i)
    time.sleep(5)
def b(j):
    """打印 j"""
    print(j)
    time.sleep(5)
# 创建一个并发数为5的线程池
p1 = ThreadPoolExecutor(5)
p2 = ThreadPoolExecutor(5)

for i in range(5):
    p1.submit(a, i) # 第一个为函数名，后面全是函数的参数

for j in range(5):
    p2.submit(b, j)
# 关闭线程池
p1.shutdown(True)
p2.shutdown(True)

# 如果停留时间为10秒，那么就不是多线程，如果停留时间为5秒，那么就属于多线程