import scrapy
import re
from lxml import etree
from ..items import ChianzImageItem


class ChinazImageSpider(scrapy.Spider):

    name = 'Chinaz_image'
    allowed_domains = ['sc.chinaz.com']
    start_urls = ['https://sc.chinaz.com/tupian/']

    def parse(self, response):
        item = ChianzImageItem()
        # 储存图片链接
        url_list = []
        html_data = etree.HTML(response.text)
        # 图片链接
        image_url = html_data.xpath('/html/body/div[3]/div[2]/div/img/@data-original')
        # 图片名字
        title = re.findall('<a class="name" href=".*?"  title=".*?" target="_blank">(.*?)</a>', response.text)
        for i in image_url:
            url_list.append(('https:' + i).replace('scpic.chinaz.net', 'downsc.chinaz.net').replace('_s', '_big'))
        item['image_urls'] = url_list
        item['title'] = title
        yield item
        # https://scpic.chinaz.net/files/default/imgs/2022-08-21/85de26ae63fd7bba_s.jpg
        # https://downsc.chinaz.net/files/default/imgs/2022-08-21/85de26ae63fd7bba_big.jpg