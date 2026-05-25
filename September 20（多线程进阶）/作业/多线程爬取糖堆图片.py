from threading import BoundedSemaphore
import requests
from queue import Queue
import threading

lock = BoundedSemaphore(10)

q = Queue(720)
url = "https://www.duitang.com/napi/blogv2/list/by_search/"
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}
def image_url(page):
    data = {
        'kw': '美女',
        'after_id': f'{page*24}',
    }
    result = requests.get(url, headers=headers, params=data)
    image_url = result.json()['data']['object_list']
    for a in image_url:
        # 图片链接
        page_ulr = a['photo']['path']
        q.put(page_ulr)

def save_image():
    while True:
        try:
            data = q.get(timeout=3)
            print(data)
        except:
            break
            # print(data)
        # print(f'当前队列数{q.qsize()}')
        # result = requests.get(data, headers=headers)
        # name = data.split("/")[-1]
        # with open(f"D:\爬虫\September 20（多线程进阶）\作业\image\{name}", "wb+") as f:
        #     f.write(result.content)



# 线程数不宜过多，否则会得不偿失，小于20即可
for page in range(3):
    lock.acquire()
    t1 = threading.Thread(target=image_url, args=(page,))
    t1.start()
    lock.release()

for Threading in range(7):
    t2 = threading.Thread(target=save_image)
    t2.start()

