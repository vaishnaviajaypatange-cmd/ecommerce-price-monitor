BOT_NAME = "price_monitor"

SPIDER_MODULES = ["price_monitor.spiders"]
NEWSPIDER_MODULE = "price_monitor.spiders"

# ── Identity ────────────────────────────────────────────────────────
USER_AGENT = "price_monitor_bot/1.0 (practice scraper)"

# ── Ethics & politeness ─────────────────────────────────────────────
ROBOTSTXT_OBEY = False

# Wait 1 second between requests
DOWNLOAD_DELAY = 1

# Only 1 request at a time to be gentle on the server
CONCURRENT_REQUESTS = 4
CONCURRENT_REQUESTS_PER_DOMAIN = 2

# Automatically slow down if the server is struggling
AUTOTHROTTLE_ENABLED = True
AUTOTHROTTLE_START_DELAY = 1
AUTOTHROTTLE_MAX_DELAY = 5
AUTOTHROTTLE_TARGET_CONCURRENCY = 2.0

# ── Pipeline ────────────────────────────────────────────────────────
# 300 = priority order (lower runs first if you have multiple pipelines)
ITEM_PIPELINES = {
    "price_monitor.pipelines.PriceMonitorPipeline": 300,
}

# ── Misc ────────────────────────────────────────────────────────────
# Don't send Telnet console signals (keeps output clean)
TELNETCONSOLE_ENABLED = False

# Log level — change to DEBUG if you want very detailed output
LOG_LEVEL = "INFO"

REQUEST_FINGERPRINTER_IMPLEMENTATION = "2.7"
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
FEED_EXPORT_ENCODING = "utf-8"
