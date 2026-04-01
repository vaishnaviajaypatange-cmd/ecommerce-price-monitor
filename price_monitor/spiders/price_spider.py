import scrapy
from price_monitor.items import BookItem


class PriceSpider(scrapy.Spider):
    name = "price_spider"
    start_urls = ["https://books.toscrape.com/"]

    # Rating words on the site map to numbers
    RATING_MAP = {
        "One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5
    }

    def parse(self, response):
        for book in response.css("article.product_pod"):
            item = BookItem()

            # Title — lives inside the <a> tag's title attribute
            item["title"] = book.css("h3 a::attr(title)").get(default="N/A").strip()

            # Price — e.g. "£12.99"
            item["price"] = book.css("p.price_color::text").get(default="N/A").strip()

            # Rating — class is like "star-rating Three", we extract the word
            raw_rating = book.css("p.star-rating::attr(class)").get(default="")
            rating_word = raw_rating.replace("star-rating", "").strip()
            item["rating"] = self.RATING_MAP.get(rating_word, 0)

            # Availability — e.g. "In stock"
            item["availability"] = book.css(
                "p.availability::text"
            ).getall()
            item["availability"] = " ".join(item["availability"]).strip()

            # Full URL of the book detail page
            relative_url = book.css("h3 a::attr(href)").get()
            item["url"] = response.urljoin(relative_url)

            yield item

        # ── Pagination ──────────────────────────────────────────────
        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield response.follow(next_page, callback=self.parse)
