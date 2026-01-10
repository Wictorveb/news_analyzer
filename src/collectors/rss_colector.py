import feedparser
from datetime import datetime
from collectors.base_collector import BaseCollector
from config.settings import MAX_ARTICLES_PER_SOURCE

class RSSCollector(BaseCollector):
    # Colector generico para fuentes RSS

    def __int__(self, source_name: str, rss_url: str):
        super().__init__(source_name)
        self.rss_url = rss_url

    def fetch(self) -> list[dict]:
        feed = feedparser.parse(self.rss_url) # feedparser.parse() descarga y parsea RSS automaticamente. Evita usar request + BeatifulShop de inicio
        articles = []

        for entry in feed.entries[:MAX_ARTICLES_PER_SOURCE]:
            article = {
                "source": self.source_name,
                "title": entry.get("title", "").strip(), # .get("campo", "") evita errores si el RSS no tiene ese campo
                "url": entry.get("link", ""),
                "published": self._parse_date(entry),
            }
            articles.append(article)

        return articles

    def _parse_date(self, entry): # RSS no siempre tiene fecha, convertimos todo a ISO 8601 -> estandar universal
        # Convierte la fecha RSS a ISO string si existe

        if hasattr(entry, "published_parsed") and entry.published_parsed:
            return datetime(*entry.published_parsed[:6]).isoformat()
        return None