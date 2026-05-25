from single import Single
from many import Many


def start():
    user_input = int(input("下载一个视频还是多个视频？ 1-单个  2-多个\n请输入："))
    if user_input == 1:
        _id = input("请输入视频id：")
        s = Single()
        s.download(_id)
    else:
        _id = input('请输入作者的id：')
        _pages = int(input("要下载多少页？\n请输入："))
        m = Many(_id)
        for _page in range(1, _pages+1):
            m.downloads(_page)


if __name__ == '__main__':
    start()
