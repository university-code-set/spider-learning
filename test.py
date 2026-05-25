# import requests
# from concurrent.futures import ThreadPoolExecutor
# from spider.spider import rand_headers
# from lxml import etree
# import os
#
#
# class Novels:
#     def __init__(self, novel_page):
#         self.novel_page = novel_page
#         self.executor = ThreadPoolExecutor()
#
#     def downloads(self):
#         response = requests.get(self.novel_page, headers=rand_headers())
#         response.encoding = response.apparent_encoding
#         tree = etree.HTML(response.text)
#         novel_title = tree.xpath('/html/body/div[5]/h1/text()')[0]
#         if not os.path.exists(f'novels/{novel_title}'):
#             os.mkdir(f'novels/{novel_title}')
#         hrefs = tree.xpath('/html/body/div[5]/dl/dd/a/@href')
#         hrefs = map(lambda x: 'https://www.17k.com' + x, hrefs)
#         for href in hrefs:
#             self.executor.submit(self.save_novel, href, novel_title)
#
#     def save_novel(self, href, novel_title):
#         response = requests.get(href, headers=rand_headers())
#         response.encoding = response.apparent_encoding
#         tree = etree.HTML(response.text)
#         try:
#             chapter_title = tree.xpath('//*[@id="readArea"]/div[1]/h1/text()')[0]
#             contents = tree.xpath('//*[@id="readArea"]/div[1]/div[2]/p/text()')[:-2]
#             with open(f'novels/{novel_title}/{chapter_title}.txt', 'w', encoding='utf-8') as f:
#                 f.write(f'{chapter_title}\n')
#                 for content in contents:
#                     f.write(f'{content}\n')
#                 print(chapter_title, '保存成功')
#         except Exception as exception:
#             print(href, '保存失败', exception)
#
#     def __del__(self):
#         self.executor.shutdown()
#
#
# if __name__ == '__main__':
#     novel = Novels('https://www.17k.com/list/3554647.html')
#     novel.downloads()

