# CosmicStoreScraper

A small Scrapy spider that scrapes every product from
[cosmiccomputing.com.np](https://cosmiccomputing.com.np/shop).

## Setup

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run

```powershell
cd CosmicScraper
scrapy crawl CosmicSpider -O products.json
```

Result: `CosmicScraper/products.json` (all 1279 products).

## How it works

1. The spider starts on `/shop` and reads every product card link.
2. It follows the `Load more` button (`/shop/page/2`, `/shop/page/3`, ...) until the last page.
3. For each product it opens the product page and reads the `Product` JSON-LD block
   (name, price, currency, stock, description, image).
4. `CleanProductPipeline` tidies the text and price.
5. `DuplicatePipeline` drops repeated URLs.
6. Scrapy writes everything to `products.json`.

`headers.txt` holds the User-Agent list; `RandomUserAgentMiddleware` picks a random one per request.

## Fields

`name`, `price`, `currency`, `in_stock`, `description`, `image`, `url`

## Project layout

```text
CosmicScraper/
├── scrapy.cfg
└── CosmicScraper/
    ├── headers.txt
    ├── items.py
    ├── middlewares.py
    ├── pipelines.py
    ├── settings.py
    └── spiders/
        └── CosmicSpider.py
```
