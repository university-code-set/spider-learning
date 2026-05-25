"""
小红书的加密方式是通过请求头的方式进行加密的，翻页是通过游标的方式进行翻页的（与快手的几乎一致）
需要解密的请求头包含x-s、x-t、x-s-common
请求接口的时候，需要带上的请求头有cookie、x-s、x-t

cookie只需粘贴上即可
x-s是主要解密对象
x-t就是时间戳了
x-s-common实际上就是将一个对象进行base64的编码

其中x-s是比较复杂的，它是由一个函数生成的一个加密参数，并且这个函数是一个匿名函数，包含在一个父函数的返回值里的匿名函数，
再一个比较棘手的就是Et这个对象，这个匿名函数大量调用这个Et对象里的函数。经过仔细的调试，发现这个函数一共被调用了大概4次，
每一次传入的参数都不一样，而真正的x-s值，就包含在第二次调用的返回值里，其他几次的调用都不是正确的结果，这也是比较棘手的地方。
这个函数每一次接收的参数很明显是一个经过md5之后的值，这个md5的值会跟随时间戳的变化而改变，并且每一次的md5对象都不同，这也是需要注意的地方
其中js代码也是有很多地方需要改写和简化的，有很多地方的值都是固定的，因此需要将那些固定的值写死，这样就会减少调用函数的时间，
像现在的js代码就是经过重写的，比原来的js代码要简洁的多。
"""
import hashlib
import time
import requests
import execjs
from spider.spider import rand_headers


class LittleRedBook:
    def __init__(self, content_url):
        with open('xiaohongshu.js', 'r', encoding='utf-8') as f:
            self.js_data = f.read()
        self.note_id = content_url.split('/')[-1]  # 小红书作品id
        self.x_t = str(int(time.time() * 1000))
        self.key = f"{self.x_t}test/api/sns/web/v2/comment/page?note_id={self.note_id}&cursor="
        self.url = 'https://edith.xiaohongshu.com/api/sns/web/v2/comment/page'  # 主评论url
        self.sub_url = 'https://edith.xiaohongshu.com/api/sns/web/v2/comment/sub/page'  # 子评论url
        self.headers = {
            'cookie': 'gid.ss=gSMQ9UOnDuZwH2oRGJG6BW6e4grs67TaYpnrW+8Wmd2QlteL7LDbrlJd2tMGn/fv; timestamp2=1672303732853c8769727c652205f26c95f3df04641a6fba2efe2d9c47bf68c; timestamp2.sig=-Knu68XtzMtheaH_Cu-u7GY5MlTBg7jahsK6-SUx7Yk; xhsTrackerId=80f2a041-cb23-4d13-9d8d-3b2be1905981; xhsTrackerId.sig=uyotZBiT9gWa74eziQ8-p4DZHdxZvUU8YodSmOjOzn0; a1=186318a876dd29qo0rj2xlbc325hg86yl7ki6jwqj50000206952; webId=0579675a2d17ec757c36ef3c971d954c; gid=yYKqyY002d18yYKqyY0YWWVEKffJjAl8FVJCTAV1DSqJ2328xkYKvK888J8Kj2J82Sj2dWWD; gid.sign=AxWDf0g71++HtLtIcMXTEJeBCLU=; xsecappid=xhs-pc-web; extra_exp_ids=yamcha_0327_exp,h5_1208_exp3,ques_exp2; extra_exp_ids.sig=tP-EUqmkBBQjAxiuz_uTOZ2UHKu0CJkOe3bWvplEOns; xhsTracker=url=explore&searchengine=baidu; xhsTracker.sig=u1cFYHAwm89lKbFLL1Y8vp9JcskioXWTa56RKaAB2ys; webBuild=2.5.2; websectiga=59d3ef1e60c4aa37a7df3c23467bd46d7f1da0b1918cf335ee7f2e9e52ac04cf; sec_poison_id=430e7a42-6355-4086-a19f-403055cbec6b; web_session=0400698c5dd43f1460c0b23c55364b61e02412',
            'x-s': self.struct_parameter(),
            'x-t': self.x_t,
        }
        # 翻页的参数
        self.params = {
            'note_id': self.note_id,
            'cursor': ''
        }
        # 评论的参数
        self.comment_params = {
            'note_id': self.note_id,
            'root_comment_id': '',
            'num': '10',
            'cursor': ''
        }
        self.headers.update(rand_headers())

    def struct_parameter(self):
        """构造请求参数"""
        m = hashlib.md5()
        js_code = execjs.compile(self.js_data)
        m.update(self.key.encode())
        md5_data = m.hexdigest()
        return js_code.call('param', md5_data)

    def output_comment(self, json_data):
        """输出评论"""
        if json_data['data'].get('comments'):
            for comment in json_data['data']['comments']:
                print(f"用户名：{comment['user_info']['nickname']}  评论：{comment['content']}")
                # 获取子评论
                try:
                    for sub_comment in comment['sub_comments']:
                        print(f"\t用户名：{sub_comment['user_info']['nickname']}  评论：{sub_comment['content']}")
                except KeyError:
                    continue
                self.get_sub_comment(comment)  # 获取下拉的子评论
        else:
            print("cookie已过期，请登录后再更新第35行的cookie信息")
            exit()

    def get_sub_comment(self, comment):
        """获取下拉子评论"""
        x_t = int(time.time() * 1000)
        sub_comment_cursor = comment['sub_comment_cursor']  # 请求子评论的游标
        root_comment_id = comment['id']  # 主评论用户对应的id
        self.key = f"{x_t}test/api/sns/web/v2/comment/sub/page?" \
                   f"note_id={self.note_id}&root_comment_id={root_comment_id}&num=10&cursor={sub_comment_cursor}"
        self.comment_params['root_comment_id'] = root_comment_id
        self.comment_params['cursor'] = sub_comment_cursor
        self.headers['x-t'] = str(x_t)
        self.headers['x-s'] = self.struct_parameter()
        json_data = requests.get(self.sub_url, headers=self.headers, params=self.comment_params).json()
        while json_data['data']['comments']:
            for sub_comment in json_data['data']['comments']:
                print(f"\t用户名：{sub_comment['user_info']['nickname']}  评论：{sub_comment['content']}")
            # 更新请求参数
            self.update_parameters(json_data, 'next_comment', root_comment_id=root_comment_id)
            json_data = requests.get(self.sub_url, headers=self.headers, params=self.comment_params).json()

    def update_parameters(self, json_data, mode, root_comment_id=None):
        """更新请求参数"""
        x_t = int(time.time() * 1000)
        next_cursor = json_data['data']['cursor']
        if mode == 'next_page':
            self.params['cursor'] = next_cursor
            self.key = f"{x_t}test/api/sns/web/v2/comment/page?note_id={self.note_id}&cursor={next_cursor}"
        elif mode == 'next_comment':
            self.comment_params['cursor'] = next_cursor
            self.key = f"{x_t}test/api/sns/web/v2/comment/sub/page?" \
                       f"note_id={self.note_id}&root_comment_id={root_comment_id}&num=10&cursor={next_cursor}"
        else:
            print('没有该模式')
            exit(0)
        self.headers['x-t'] = str(x_t)
        self.headers['x-s'] = self.struct_parameter()

    def main(self):
        """主函数"""
        json_data = requests.get(self.url, headers=self.headers, params=self.params).json()
        self.output_comment(json_data)
        while True:
            user_choice = input('是否继续往下翻页？ 1-是 2-否：')
            if user_choice == '2':
                break
            try:
                self.update_parameters(json_data, 'next_page')  # 翻页需要更新请求参数
            except KeyError:
                print("所有评论信息获取完毕，翻页失败")
                break
            json_data = requests.get(self.url, headers=self.headers, params=self.params).json()
            self.output_comment(json_data)


if __name__ == '__main__':
    x = LittleRedBook('https://www.xiaohongshu.com/explore/6446282b0000000012031d31')
    x.main()
