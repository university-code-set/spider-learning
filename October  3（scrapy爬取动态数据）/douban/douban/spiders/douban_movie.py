import scrapy
from ..items import DoubanItem

class DoubanMovieSpider(scrapy.Spider):
    name = 'douban_movie'
    allowed_domains = ['movie.douban.com']
    start_urls = [f'https://movie.douban.com/j/chart/top_list?type=0' \
                  f'&interval_id=100%3A90&action=&start={page}&limit=20'
                  for page in range(0, 201, 10)]

    def parse(self, response):
        items = DoubanItem()
        # 获取json文件
        json_data = response.json()
        for i in json_data:
            # 获取标题
            items['title'] = i['title']
            # 获取评分
            items['score'] = i['score']
            yield items



