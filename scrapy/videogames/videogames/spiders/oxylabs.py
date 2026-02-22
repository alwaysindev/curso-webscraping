import scrapy
from ..items import VideogamesItem

class OxylabsSpider(scrapy.Spider):
    name = "oxylabs"
    allowed_domains = ["sandbox.oxylabs.io"]
    start_urls = [f"https://sandbox.oxylabs.io/products?page={i}" for i in range(1,94)]

    def parse(self, response):
        videojuegos = response.css("div[class*='product-card']")

        for v in videojuegos:
            item = VideogamesItem()
            item['title'] = v.css("h4[class*='title']::text").get()
            item['price'] = v.css("div[class*='price-wrapper']::text").get()
            yield item

