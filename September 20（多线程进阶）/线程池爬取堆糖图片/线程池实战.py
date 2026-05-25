import time
from concurrent.futures import ThreadPoolExecutor
from queue import Queue
import requests

# q = Queue(100)
p1 = ThreadPoolExecutor(10)
p2 = ThreadPoolExecutor(15)
def get_url(page):
    url = f'https://www.duitang.com/napi/blogv2/list/by_search/?kw=%E7%BE%8E%E5%A5%B3&after_id={page}'
    headers = {
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36',
    }
    response = requests.get(url, headers=headers)
    json_data = response.json()
    for i in json_data['data']['object_list']:
        p2.submit(save_image, i['photo']['path'])

def save_image(url):

        name = url.split("/")[-1]
        image_response = requests.get(url)
        with open(f'image\\{name}', "wb") as f:
                f.write(image_response.content)
        print(f"{name}保存成功")



start = time.time()


for page in range(0, 73, 24):
    p1.submit(get_url, page)

p1.shutdown(True)
p2.shutdown(True)
end = time.time()
print(end - start)
