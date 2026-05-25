import scrapy
from lxml import etree
from ..items import LiajiawangItem

from scrapy_redis.spiders import RedisSpider
class ErshoufangInfoSpider(RedisSpider):
    name = 'ErShouFang_info'
    allowed_domains = ['bh.lianjia.com']
    start_page = 1
    # start_urls = [f'https://bh.lianjia.com/ershoufang/pg1/']
    scrapy_redis = 'ErShouFang_info:start_urls'

    def parse(self, response):
        item = LiajiawangItem()
        html_data = etree.HTML(response.text)
        house_local = []
        # 获取房名
        title = html_data.xpath('//*[@id="content"]/div[1]/ul/li/div[1]/div[1]/a/text()')
        local1 = html_data.xpath('//*[@id="content"]/div[1]/ul/li/div[1]/div[2]/div/a[1]/text()')
        local2 = html_data.xpath('//*[@id="content"]/div[1]/ul/li/div[1]/div[2]/div/a[2]/text()')
        local_data = zip(local1, local2)
        for i, j in local_data:
            # 获取房子的地址
            house_local.append(f"{i}- {j}")
        # 房子的信息
        house_info = html_data.xpath('//*[@id="content"]/div[1]/ul/li/div[1]/div[3]/div/text()')
        # 房子的总价格
        total_price = html_data.xpath('//*[@id="content"]/div[1]/ul/li/div[1]/div[6]/div[1]/span/text()')
        # 房子每平米的价格
        single_square = html_data.xpath('//*[@id="content"]/div[1]/ul/li/div[1]/div[6]/div[2]/span/text()')
        item['title'] = title
        item['house_local'] = house_local
        item['house_info'] = house_info
        item['total_price'] = total_price
        item['single_square'] = single_square
        yield item
        self.start_page += 1
        url = f'https://bh.lianjia.com/ershoufang/pg{self.start_page}/'
        yield scrapy.Request(url=url, callback=self.parse, dont_filter=True)