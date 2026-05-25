import scrapy
from ..items import DuitangItem


class DuitangImagesSpider(scrapy.Spider):
    name = 'Duitang_images'
    allowed_domains = ['www.duitang.com']
    start_urls = [f'https://www.duitang.com/napi/blogv2/list/by_search/?kw=%E7%BE%8E%E5%A5%B3&after_id={page}&type=feed&include_fields=top_comments%2Cis_root%2Csource_link%2Citem%2Cbuyable%2Croot_id%2Cstatus%2Clike_count%2Clike_id%2Csender%2Calbum%2Creply_count%2Cfavorite_blog_id&_type=&_=1665232134909' for page in range(0, 241, 24)]

    def parse(self, response):
        item = DuitangItem()
        # 用于存储图片url
        url_list = []
        # 用于存储图片名字
        title_list = []
        for i in response.json()['data']['object_list']:
            url_list.append(i['photo']['path'])
            title_list.append(i['photo']['path'].split("/")[-1])
        item['image_urls'] = url_list
        item['title'] = title_list
        yield item

