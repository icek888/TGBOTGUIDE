import asyncio
from datetime import datetime

import feedparser

# Разрешённые RSS-ленты
ALLOWED_FEEDS = [
    "https://habr.com/ru/rss/news/?fl=ru",
    "https://lenta.ru/rss/news",
]


async def fetch_allowed_rss(limit: int = 5) -> list[str]:
    items = []
    for url in ALLOWED_FEEDS:
        try:
            feed = await asyncio.to_thread(feedparser.parse, url)
            for entry in feed.entries[:limit]:
                items.append(f"{entry.title}: {entry.link}")
        except Exception:
            continue
    return items
