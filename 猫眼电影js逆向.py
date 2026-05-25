"""
猫眼电影的网站一共有3个需要js逆向的参数
    第一个是timeStamp，但是经过观察，实际上这是个时间戳，因此该参数不考虑在逆向的过程中
    第二个是index，该参数是一个没有规律的整数，经过逆向分析，实际上就是一个随机数，随机数就可以写成一个固定的数
    第三个就是signKey，这个是重点破解参数，它是由多个键值对拼接成的字符串进行md5后的结果
"""
import re
import time
import base64
from hashlib import md5
import requests
from spider.spider import format_headers, rand_headers


class MaoYanMovie:
    def __init__(self):
        self.url = 'https://piaofang.maoyan.com/i/api/getBoxList'
        self.uid, self.User_Agent = self.get_user_info()
        self.timeStamp = int(time.time()*1000)

    @staticmethod
    def get_user_info():
        """获取uid和UA"""
        user_agent = rand_headers()
        main_page_url = 'https://piaofang.maoyan.com/box-office?ver=normal%E8%BF%99%E4%B8%AA%E5%9C%B0%E5%9D%80'
        html = requests.get(main_page_url, headers=user_agent).text
        try:
            uid = re.findall('<meta name="csrf" content="(.*?)" />', html)[0]
            # user_agent = re.findall('<meta name="csrfTest" content="(.*?)" />', html)[0]
        except IndexError:
            print(f'检测到被网站反爬，请前往"{main_page_url}"进行滑块验证，然后重启此程序。')
            exit()

        return uid, user_agent

    def struct_parameters(self):
        """构造请求参数"""
        b64_user_agent = base64.b64encode(str(self.User_Agent).encode('utf-8')).decode('utf-8')
        index = 455  # 随机数，写死
        key = 'A013F70DB97834C0A5492378BD76C53A'  # 定值

        m = md5()
        m.update(f'method=GET&timeStamp={self.timeStamp}&User-Agent={b64_user_agent}&index={index}&channelId=40009'
                 f'&sVersion=2&key={key}'.encode('utf-8'))
        sign_key = m.hexdigest()

        params = f'''
            date: 1
            isSplit: true
            timeStamp: {self.timeStamp}
            User-Agent: {b64_user_agent}
            index: {index}
            channelId: 40009
            sVersion: 2
            signKey: {sign_key}
        '''

        headers = f"""
            Referer: https://piaofang.maoyan.com/box-office?ver=normal%E8%BF%99%E4%B8%AA%E5%9C%B0%E5%9D%80
            uid: {self.uid}
            User-Agent: {self.User_Agent['User-Agent']}
        """

        headers = format_headers(headers)
        params = format_headers(params)

        return headers, params

    def main(self):
        """发起请求解析数据"""
        headers, params = self.struct_parameters()
        json_data = requests.get(self.url, headers=headers, params=params).json()

        print(f'数据获取时间：{json_data["boxOffice"]["data"]["updateInfo"]["date"]} '
              f'{json_data["boxOffice"]["data"]["updateInfo"]["time"]}')

        for rank, data in enumerate(json_data['boxOffice']['data']['list'], start=1):
            movie_name = data['movieInfo']['movieName']  # 电影名
            release_info = data['movieInfo']['releaseInfo']  # 上映天数
            box_desc = data['boxDesc']  # 综合票房
            box_rate = data['boxRate']  # 综合票房占比
            show_count_rate = data['showCountRate']  # 排片占比
            seat_count_rate = data['seatCountRate']  # 排座占比
            print(
                f'排名：{rank}  '
                f'电影名：{movie_name}  '
                f'上映天数：{release_info}  '
                f'综合票房：{box_desc}  '
                f'综合票房占比：{box_rate}  '
                f'排片占比：{show_count_rate}  '
                f'排座占比：{seat_count_rate}  '
            )


if __name__ == '__main__':
    maoyan = MaoYanMovie()
    maoyan.main()
