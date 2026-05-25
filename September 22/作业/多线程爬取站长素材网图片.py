import re
import requests
from queue import Queue
import threading

q = Queue(400)
headers = {
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}

def image_url(page):
# for page in range(1, 3):
        url_page_1 = f"https://sc.chinaz.com/tupian/index_{page}.html"
        # 第一页的图片链接
        if page == 1:
            url_page_1 = 'https://sc.chinaz.com/tupian/index.html'
            html_page_1 = requests.get(url_page_1, headers=headers)
            html_page_1.encoding = html_page_1.apparent_encoding
            url_image_1 = re.findall('<a class="name" href="(.*?)"  title=".*?" target="_blank">.*?</a>', html_page_1.text)

            for i in url_image_1:
                url_page = 'https://sc.chinaz.com' + i

                html_page = requests.get(url_page, headers=headers)
                image_url = re.findall('<p class="bg-bull btn-p com-right-down-btn" js-do="downUrl"><a href="(.*?)" target="_blank">.*?</a></p>', html_page.text)[0]
                q.put(image_url)

        else:
            # 2-10页的数据
            html = requests.get(url_page_1, headers=headers)
            html.encoding = html.apparent_encoding
            # 2-10页的图片链接
            url_image = re.findall('<a class="name" href="(.*?)"  title=".*?" target="_blank">.*?</a>', html.text)
            for i in url_image:
                url_page = 'https://sc.chinaz.com' + i
                html_page = requests.get(url_page, headers=headers)
                image_url = re.findall('<p class="bg-bull btn-p com-right-down-btn" js-do="downUrl"><a href="(.*?)" target="_blank">.*?</a></p>', html_page.text)[0]
                q.put(image_url)



def save_image():
    while True:
        try:
            data = q.get(timeout=3)
            print(f"当前队列数{q.qsize()}")
            image_data = requests.get(data, headers=headers)
            name = data.split("/")[-1]
            with open(name, "wb+") as f:
                f.write(image_data.content)
        except:
            break

for page in range(1, 11):
    t1 = threading.Thread(target=image_url, args=(page,))
    t1.start()
for a in range(400):
    t2 = threading.Thread(target=save_image)
    t2.start()



