import scrapy
from lxml import etree
from ..items import CubeItem
from scrapy_redis.spiders import RedisSpider

class CubeResultSpider(RedisSpider):
    name = 'Cube_Result'
    allowed_domains = ['cubing.com']
    # start_urls = ['https://cubing.com/results/rankings?region=World&event=333&gender=all&type=single&page=1']
    page = 1
    scrapy_redis = 'Cube_Result:start_urls'

    def parse(self, response):
        item = CubeItem()
        html_data = etree.HTML(response.text)
        # 姓名
        name = html_data.xpath('//*[@id="yw1"]/table/tbody/tr/td[3]/a/text()')
        # 国家
        region = html_data.xpath('//*[@id="yw1"]/table/tbody/tr/td[4]/text()')
        # 成绩
        result = html_data.xpath('//*[@id="yw1"]/table/tbody/tr/td[5]/text()')
        # 比赛地点
        competition_local = html_data.xpath('//*[@id="yw1"]/table/tbody/tr/td[6]/a/text()')
        # 比赛时间
        competition_time = html_data.xpath('//*[@id="yw1"]/table/tbody/tr/td[7]/text()')
        item['name'] = name
        item['region'] = region
        item['result'] = result
        item['competition_local'] = competition_local
        item['competition_time'] = competition_time
        yield item
        self.page += 1
        url = f'https://cubing.com/results/rankings?region=World&event=333&gender=all&type=single&page={self.page}'
        yield scrapy.Request(url, callback=self.parse, dont_filter=True)