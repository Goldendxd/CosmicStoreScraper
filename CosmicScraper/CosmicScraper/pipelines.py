import re

from scrapy.exceptions import DropItem


def clean(value):
    text = str(value or "")
    return re.sub(r"\s+", " ", text).strip()


class CleanProductPipeline:
    def process_item(self, item, spider):
        name = clean(item.get("name"))
        if not name:
            raise DropItem("product has no name")

        item["name"] = name
        item["description"] = clean(item.get("description")) or None
        item["image"] = item.get("image") or None

        price = item.get("price")
        item["price"] = float(price) if price not in (None, "") else None

        return item


class DuplicatePipeline:
    def __init__(self):
        self.seen = set()

    def process_item(self, item, spider):
        url = item.get("url")
        if url in self.seen:
            raise DropItem(f"duplicate: {url}")
        self.seen.add(url)
        return item
