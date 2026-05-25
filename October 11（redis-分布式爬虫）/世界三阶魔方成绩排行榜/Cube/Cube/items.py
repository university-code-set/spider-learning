# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class CubeItem(scrapy.Item):
    # define the fields for your item here like:
    name = scrapy.Field()
    region = scrapy.Field()
    result = scrapy.Field()
    competition_local = scrapy.Field()
    competition_time = scrapy.Field()



