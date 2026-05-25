# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class DoubanPipeline:
    def __init__(self):
        self.f = open("movie_data.txt", "w+", encoding='utf-8')
    def process_item(self, item, spider):
        self.f.write(f"电影名:{item['title']}\n评分:{item['score']}\n\n")
    def __del__(self):
        self.f.close()



