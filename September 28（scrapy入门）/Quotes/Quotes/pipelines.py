# Define your item pipelines here
#
# Don't forget to add your pipeline to the ITEM_PIPELINES setting
# See: https://docs.scrapy.org/en/latest/topics/item-pipeline.html


# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class QuotesPipeline:
    def __init__(self):
        # pass
        self.f = open('文本.txt', "w+", encoding='utf-8')
    def process_item(self, item, spider):
        # pass
        self.f.write(f"by.{item['author']}\ncontents:{item['content']}\ntags:{item['tags']}\n\n")
        return item
    def __del__(self):
        # pass
        self.f.close()