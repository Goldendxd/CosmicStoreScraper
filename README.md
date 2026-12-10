# CosmicStoreScraper

A Scrapy project for building a Cosmic Store scraper. The project scaffold is
in the `CosmicScraper/` directory; add spiders under
`CosmicScraper/CosmicScraper/spiders/`.

## Setup

From the repository root, create and activate a virtual environment, then
install the project dependencies:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Add and run a spider

Change to the Scrapy project directory and generate a spider. Replace
`example.com` with the target domain when you create your own spider:

```powershell
cd CosmicScraper
scrapy genspider cosmic_store example.com
scrapy crawl cosmic_store
```

To export scraped items to a JSON file:

```powershell
scrapy crawl cosmic_store -O output.json
```
