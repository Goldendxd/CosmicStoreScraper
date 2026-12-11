import json

import scrapy

from CosmicScraper.items import ProductItem

BASE = "https://cosmiccomputing.com.np"


class CosmicspiderSpider(scrapy.Spider):
    name = "CosmicSpider"
    allowed_domains = ["cosmiccomputing.com.np"]
    start_urls = [BASE + "/shop"]

    def parse(self, response):
        # Every product card on this listing page.
        for href in response.css("a.tp-product-image-container::attr(href)").getall():
            yield response.follow(href, callback=self.parse_product)

        # "Load more" -> /shop/page/2, /shop/page/3, ...
        next_page = response.css("a.tp-load-more-btn::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)

    def parse_product(self, response):
        for raw in response.css('script[type="application/ld+json"]::text').getall():
            try:
                data = json.loads(raw, strict=False)
            except json.JSONDecodeError:
                continue

            entries = data if isinstance(data, list) else [data]
            for entry in entries:
                if isinstance(entry, dict) and entry.get("@type") == "Product":
                    yield self.to_item(entry, response)
                    return

    def to_item(self, product, response):
        offers = product.get("offers") or {}

        image = product.get("image")
        if isinstance(image, list):
            image = image[0] if image else None

        item = ProductItem()
        item["name"] = product.get("name")
        item["price"] = offers.get("price")
        item["currency"] = offers.get("priceCurrency")
        item["in_stock"] = str(offers.get("availability") or "").endswith("InStock")
        item["description"] = product.get("description")
        item["image"] = response.urljoin(image) if image else None
        item["url"] = response.url
        return item
