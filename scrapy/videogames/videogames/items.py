# Define here the models for your scraped items
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/items.html

import scrapy


class VideogamesItem(scrapy.Item):
    # define the fields for your item here like:
    image = scrapy.Field()
    title = scrapy.Field()
    category = scrapy.Field()
    rating = scrapy.Field()
    description = scrapy.Field()
    price = scrapy.Field()
    stock_tag = scrapy.Field()
    
