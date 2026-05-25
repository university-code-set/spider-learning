import requests
import websocket  # pip install websocket-client
import json
from spider.spider import rand_headers
from time import time
from time import sleep


def get_message_arg(room_id):
    """获取message数据中的可变参数"""
    url = 'https://www.4399youpai.com/s2/room/base.json'
    data = {
        'room_id': room_id,
        't': int(time() * 1000)
    }
    response = requests.get(url, headers=rand_headers(), params=data)
    # 获取参数
    token = response.json()['result']['token']
    tj_channel = response.json()['result']['tj_channel']
    room_channel = response.json()['result']['room_channel']
    channel = response.json()['result']['channel']

    return token, tj_channel, room_channel, channel


def struct_message(room_id):
    """构造message"""
    _token, channel1, channel2, channel3 = get_message_arg(room_id)
    message1 = {
        0: [{
            "method": "connect",
            "params": {
                "user": "0|116.11.230.232|0",
                "info": "",
                "timestamp": int(time()),
                "token": _token
            },
            "uid": "1"
        }]
    }
    message2 = {
        0: [
            {"method": "subscribe", "params": {"channel": channel1}, "uid": "2"},
            {"method": "subscribe", "params": {"channel": channel2}, "uid": "3"},
            {"method": "subscribe", "params": {"channel": channel3}, "uid": "4"},
            {"method": "subscribe", "params": {"channel": "global:yptv_common"}, "uid": "5"}
        ]
    }
    message3 = {
        0: [{"method": "history", "params": {"channel": channel3}, "uid": "6"}]
    }
    return json.dumps(message1), json.dumps(message2), json.dumps(message3)


def download(message1, message2, message3):
    """与服务器进行握手并抓包"""
    url = 'wss://ypchat.img4399.com/connection/869/bkfotwjb/websocket'  # url参数未解决

    # 与服务器进行握手
    ws = websocket.create_connection(url, timeout=10)

    # 向服务器发送数据
    ws.send(message1)
    ws.send(message2)
    ws.send(message3)

    # 不断接收服务器返回的数据
    while True:
        result = ws.recv()
        print(result)
        sleep(1)


if __name__ == '__main__':
    _message1, _message2, _message3 = struct_message(420465)
    download(_message1, _message2, _message3)
