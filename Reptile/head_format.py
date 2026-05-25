from re import findall


def head_format(header_data):  # 请求数据格式化函数
    head_dict = {}
    for data in header_data.splitlines():  # 将文本以行进行分割
        if not data:  # 过滤掉空的数据
            continue
        data = data.lstrip()  # 去重字符串左边的空格
        if data[0] == ':':  # 去重字符串的第一个冒号
            data = data[1:]
        html = findall('([a-zA-Z-]*?)\s*:\s*(.*?$)', data)
        for k, v in html:
            head_dict[k] = v
    return head_dict


data = """
ali-swift-global-savetime: 1672714446
cache-control: max-age=0
content-encoding: gzip
content-type: text/css
date: Tue, 03 Jan 2023 02:54:06 GMT
eagleid: 7110d6b016727144460018520e
expires: Tue, 03 Jan 2023 02:54:06 GMT
last-modified: Thu, 29 Dec 2022 05:31:33 GMT
server: Tengine
status: 304
strict-transport-security: max-age=5184000
timing-allow-origin: *
vary: Accept-Encoding, Accept-Encoding
via: cache32.l2cn3014[35,35,200-0,M], cache42.l2cn3014[36,0], ens-vcache27.cn4796[81,81,304-0,M], ens-vcache36.cn4796[86,0]
x-cache: MISS TCP_IMS_HIT dirn:-2:-2

"""

headers = head_format(data)
print(headers)
