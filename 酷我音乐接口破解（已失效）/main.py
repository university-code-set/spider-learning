from source_code import UrlDownload, SearchDownload


if __name__ == '__main__':
    print('------音乐下载小程序------')
    user_choice = input('你想要搜索歌曲进行下载还是指定歌曲链接下载呢？ 1-指定歌曲下载  2-搜索歌曲下载\n请输入你的选择：')
    if user_choice == '1':
        page_url = input('请输入歌曲链接：')
        single_download = UrlDownload()
        single_download.download(page_url.split('/')[-1])
    else:
        search_key = input('请输入搜索的关键字：')
        print("为您搜索到的歌曲信息如下：")
        search_download = SearchDownload(search_key)
        search_download.main()
