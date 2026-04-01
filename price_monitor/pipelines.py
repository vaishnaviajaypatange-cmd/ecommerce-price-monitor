import sqlite3


class PriceMonitorPipeline:
    """
    Saves every scraped BookItem into a local SQLite database (products.db).
    Scrapy calls:
        open_spider()   — once when the spider starts
        process_item()  — for every item yielded
        close_spider()  — once when the spider finishes
    """

    def open_spider(self, spider):
        self.conn = sqlite3.connect("products.db")
        self.cursor = self.conn.cursor()
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS books (
                id           INTEGER PRIMARY KEY AUTOINCREMENT,
                title        TEXT,
                price        TEXT,
                rating       INTEGER,
                availability TEXT,
                url          TEXT UNIQUE
            )
        """)
        self.conn.commit()
        spider.logger.info("Database ready: products.db")

    def process_item(self, item, spider):
        try:
            self.cursor.execute("""
                INSERT OR IGNORE INTO books
                    (title, price, rating, availability, url)
                VALUES (?, ?, ?, ?, ?)
            """, (
                item.get("title"),
                item.get("price"),
                item.get("rating"),
                item.get("availability"),
                item.get("url"),
            ))
            self.conn.commit()
        except Exception as e:
            spider.logger.error(f"DB insert failed: {e}")
        return item

    def close_spider(self, spider):
        # Print a quick summary before closing
        self.cursor.execute("SELECT COUNT(*) FROM books")
        count = self.cursor.fetchone()[0]
        spider.logger.info(f"Finished. Total books saved: {count}")
        self.conn.close()
