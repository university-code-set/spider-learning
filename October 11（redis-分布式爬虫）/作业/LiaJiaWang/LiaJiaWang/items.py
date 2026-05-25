# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class LiajiawangItem(scrapy.Item):
    # define the fields for your item here like:
    title = scrapy.Field()
    house_local = scrapy.Field()
    house_info = scrapy.Field()
    total_price = scrapy.Field()
    single_square = scrapy.Field()

