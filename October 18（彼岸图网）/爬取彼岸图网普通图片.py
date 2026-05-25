import requests
import re
import threading
from queue import Queue

q = Queue(100)
headers_page_1 = {
    'cookie': '__yjs_duid=1_4418040db095be4b6c4ab282583ad07c1665800241285; yjs_js_security_passport=23f3c06ace5fb0729931c08ea445afb1cf81695c_1666152165_js; Hm_lvt_c59f2e992a863c2744e1ba985abaea6c=1665800244,1665999088,1666059251,1666152168; Hm_lpvt_c59f2e992a863c2744e1ba985abaea6c=1666152168',
    'referer': 'https://pic.netbian.com/index_3.html',
    'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}
headers = {
        'cookie': '__yjs_duid=1_4418040db095be4b6c4ab282583ad07c1665800241285; yjs_js_security_passport=23f3c06ace5fb0729931c08ea445afb1cf81695c_1666152165_js; Hm_lvt_c59f2e992a863c2744e1ba985abaea6c=1665800244,1665999088,1666059251,1666152168; Hm_lpvt_c59f2e992a863c2744e1ba985abaea6c=1666152168',
        'Referer': 'https://pic.netbian.com/index.html',
        'user-agent': 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.198 Safari/537.36'
}

def get_url(page):
    if page == 1:
        url = 'https://pic.netbian.com/index.html'
        response = requests.get(url, headers=headers_page_1)
        response.encoding = response.apparent_encoding
        # print(response.text)
        # 子页面链接
        href_data = re.findall('<li><a href="(.*?)" title=".*?" target="_blank"><span><img src=".*?" alt=".*?" /></span><b>.*?</b></a></li>', response.text)
        for j in href_data:
            image_info = {}
            response_href = requests.get('https://pic.netbian.com' + j, headers=headers)
            response_href.encoding = response_href.apparent_encoding
            # 图片链接
            image_url = re.findall('<a href="" id="img"><img src="(.*?)" data-pic=".*?" alt=".*?">', response_href.text)
            # 图片名字
            name = re.findall('<a href="" id="img"><img src=".*?" data-pic=".*?" alt="(.*?)" title=".*?">', response_href.text)
            image_info[name[0]] = image_url[0]
            q.put(image_info)

    else:


        url = f'https://pic.netbian.com/index_{page}.html'
        response = requests.get(url, headers=headers)
        response.encoding = response.apparent_encoding
        # 子页面链接
        href_data = re.findall('<li><a href="(.*?)" target="_blank"><img src=".*?" alt=".*?" /><b>.*?</b></a></li>', response.text)

        for j in href_data:
            image_info = {}
            response_href = requests.get('https://pic.netbian.com' + j, headers=headers)
            response_href.encoding = response_href.apparent_encoding
            # 图片链接
            image_url = re.findall('<a href="" id="img"><img src="(.*?)" data-pic=".*?" alt=".*?" title=".*?"></a>', response_href.text)
            # 图片名字
            name = re.findall('<a href="" id="img"><img src=".*?" data-pic=".*?" alt=".*?" title="(.*?)"></a>', response_href.text)
            image_info[name[0]] = image_url[0]
            q.put(image_info)


def save_image():
    while True:
        try:
            data = q.get(timeout=3)
            # print(data)
            # print(f"当前队列数:{q.qsize()}")
            for a in data:
                # print("https://pic.netbian.com/" + data[a])
                response_image = requests.get("https://pic.netbian.com/" + data[a], headers=headers)

                try:
                    with open(f'D:\爬虫\October 18（彼岸图网）\image\{a}.jpg', "wb+") as f:
                        f.write(response_image.content)
                    print(f"'{a}'保存成功")
                except:
                    break

        except:
            break


for page in range(1, 6):
    t1 = threading.Thread(target=get_url, args=(page,))
    t1.start()

for save_robot in range(10):
    t2 = threading.Thread(target=save_image)
    t2.start()
