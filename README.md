# E-commerce Price Monitor
### Scrapy project | Target: books.toscrape.com

---

## Setup & Run (3 steps)

### Step 1 — Install dependency
```
pip install scrapy
```

### Step 2 — Run the spider
```
cd price_monitor
scrapy crawl price_spider
```
This will crawl all 50 pages and save ~1000 books into `products.db`

### Step 3 — View the data
```
python view_data.py
```
Or open `products.db` with DB Browser for SQLite (https://sqlitebrowser.org/)

---

## Project Structure

```
price_monitor/
├── scrapy.cfg                        ← Scrapy config (don't touch)
├── view_data.py                      ← Bonus: pretty-print the database
└── price_monitor/
    ├── __init__.py
    ├── items.py                      ← BookItem blueprint (5 fields)
    ├── pipelines.py                  ← Saves data to SQLite (products.db)
    ├── settings.py                   ← Speed, delay, ethics config
    ├── middlewares.py                ← Default file, no changes needed
    └── spiders/
        ├── __init__.py
        └── price_spider.py           ← THE MAIN SPIDER (start here)
```

---

## What each file does

| File | Role |
|------|------|
| `spiders/price_spider.py` | Crawls pages, extracts data with CSS selectors, follows pagination |
| `items.py` | Defines the 5 fields: title, price, rating, availability, url |
| `pipelines.py` | Receives each item, inserts it into SQLite, logs summary at end |
| `settings.py` | Sets DOWNLOAD_DELAY, AUTOTHROTTLE, ROBOTSTXT_OBEY, enables pipeline |
| `view_data.py` | Reads products.db and prints top books + rating breakdown |

---

## Interview pitch for this project

> "I built a Scrapy spider that crawls all 50 pages of books.toscrape.com,
> extracting title, price, rating and availability using CSS selectors and
> automatic pagination via response.follow(). Each item passes through a
> custom SQLite pipeline that stores ~1000 records. I configured
> DOWNLOAD_DELAY and AUTOTHROTTLE for ethical crawling and set
> ROBOTSTXT_OBEY = True throughout."
