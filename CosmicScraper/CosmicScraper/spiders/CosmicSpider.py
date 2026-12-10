import scrapy


class CosmicspiderSpider(scrapy.Spider):
    name = "CosmicSpider"
    allowed_domains = ["cosmiccomputing.com.np"]
    start_urls = ["https://cosmiccomputing.com.np/shop"]

    def parse(self, response):
        pass
