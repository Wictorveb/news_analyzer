# Version de prueba
from collectors.rss_collector import RSSColector
import yaml

def load_sources():
    with open("config/sources.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)

def main():
    sources = loadSources()
    all_articles = []

    for source_name, config in sources.items():
        print(f"\nRecogiendo noticias de {source_name}...")
        collector = RSSColector(source_name, config["rss"])
        articles = collector.fetch()
        all_articles.extend(articles)

        for art in articles:
            print(" -", art["title"])

    print(f"Total de noticias recogidas: {len(all_articles)}")

if __name__ == "main":
    main()