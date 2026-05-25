import scrapy
import re
from lxml import etree
from ..items import QuotesItem


class QuoteSpider(scrapy.Spider):
    name = 'quote'
    allowed_domains = ['quotes.toscrape.com']
    start_urls = [f'http://quotes.toscrape.com/page/{page}/' for page in range(1, 4)]

    def parse(self, response):
        # 创建列表储存标签
        tags = []
        items = QuotesItem()
        # 获取内容
        content = re.findall('<span class="text" itemprop="text">“(.*?)”</span>', response.text)
        # 获取作者
        author = re.findall('<small class="author" itemprop="author">(.*?)</small>', response.text)
        # 获取标签
        html_data = etree.HTML(response.text)
        for j in range(1, 11):
            tag = html_data.xpath(f'/html/body/div[1]/div[2]/div/div[{j}]/div/a/text()')
            # 将这个表单的标签写入大标签列表中
            tags.append(tag)
        for a, b, c in zip(author, content, tags):
            items['author'] = a
            items['content'] = b
            items['tags'] = c
            yield items
