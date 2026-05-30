import feedparser
from database import SessionLocal, Article

RSS_FEEDS = [
    "https://feeds.feedburner.com/TheHackersNews",
    "https://www.bleepingcomputer.com/feed/",
]


def fetch_articles():
    db = SessionLocal()

    for feed_url in RSS_FEEDS:
        feed = feedparser.parse(feed_url)

        for entry in feed.entries[:10]:
            exists = db.query(Article).filter(
                Article.link == entry.link
            ).first()

            if exists:
                continue

            article = Article(
                title=entry.title,
                link=entry.link,
                summary=entry.summary,
                category="Uncategorized"
            )

            db.add(article)

    db.commit()
    db.close()


if __name__ == "__main__":
    fetch_articles()