"""
view_data.py — Run this AFTER the spider to see what was scraped.

Usage:
    python view_data.py
"""

import sqlite3
import os


def view_database():
    if not os.path.exists("products.db"):
        print("products.db not found.")
        print("Run the spider first:  scrapy crawl price_spider")
        return

    conn = sqlite3.connect("products.db")
    cursor = conn.cursor()

    # Total count
    cursor.execute("SELECT COUNT(*) FROM books")
    total = cursor.fetchone()[0]
    print(f"\n Total books scraped: {total}")
    print("-" * 70)

    # Top 10 cheapest books
    print("\n Top 10 cheapest books:\n")
    cursor.execute("""
        SELECT title, price, rating, availability
        FROM books
        ORDER BY CAST(REPLACE(REPLACE(price, '£', ''), 'Â', '') AS REAL)
        LIMIT 10
    """)
    for i, row in enumerate(cursor.fetchall(), 1):
        title, price, rating, avail = row
        stars = "★" * rating + "☆" * (5 - rating)
        print(f"  {i:2}. {title[:45]:<45} {price}  {stars}  {avail}")

    # Rating breakdown
    print("\n Books by rating:\n")
    cursor.execute("""
        SELECT rating, COUNT(*) as count
        FROM books
        GROUP BY rating
        ORDER BY rating DESC
    """)
    for row in cursor.fetchall():
        rating, count = row
        stars = "★" * rating + "☆" * (5 - rating)
        bar = "█" * (count // 5)
        print(f"  {stars}  {count:3} books  {bar}")

    conn.close()
    print("\n" + "-" * 70)
    print(" Tip: Open products.db in DB Browser for SQLite for a full view.")
    print(" Download: https://sqlitebrowser.org/\n")


if __name__ == "__main__":
    view_database()
