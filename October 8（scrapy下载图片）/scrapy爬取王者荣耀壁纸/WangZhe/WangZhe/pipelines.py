# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter

from scrapy.pipelines.images import ImagesPipeline
class WangzhePipeline(ImagesPipeline):
    # def process_item(self, item, spider):
    #     return item
    def get_media_requests(self, item, info):
        data = super().get_media_requests(item, info)
        for index, i in enumerate(data):
            i.title = item['title'][index]
        return data

    def file_path(self, request, response=None, info=None, *, item=None):
        return f'/{request.title}'

