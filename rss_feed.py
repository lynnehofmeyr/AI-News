import xml.etree.ElementTree as ET
import requests

# Curated list of AI-focused RSS feeds
RSS_FEEDS = [
    "https://news.mit.edu/topic/artificial-intelligence2/rss.xml",
    "https://blog.google/technology/ai/rss/",
    "https://openai.com/blog/rss/",
    "https://deepmind.google/blog/rss.xml",
    "https://feeds.feedburner.com/nvlogging",
]

MAX_PER_FEED = 5


def fetch_rss_feed(url):
    """Fetch and parse a single RSS feed, returning a list of article dicts."""
    articles = []
    try:
        response = requests.get(url, timeout=10, headers={"User-Agent": "AI-News-Digest/1.0"})
        response.raise_for_status()
        root = ET.fromstring(response.content)

        # Handle both RSS 2.0 (<item>) and Atom (<entry>) feeds
        items = root.findall(".//item") or root.findall(
            ".//{http://www.w3.org/2005/Atom}entry"
        )

        for item in items[:MAX_PER_FEED]:
            title = _get_text(item, "title") or _get_text(
                item, "{http://www.w3.org/2005/Atom}title"
            )
            link = _get_text(item, "link") or _get_attr(
                item, "{http://www.w3.org/2005/Atom}link", "href"
            )
            description = (
                _get_text(item, "description")
                or _get_text(item, "{http://www.w3.org/2005/Atom}summary")
                or ""
            )
            pub_date = (
                _get_text(item, "pubDate")
                or _get_text(item, "{http://www.w3.org/2005/Atom}published")
                or ""
            )

            if title and link:
                articles.append({
                    "title": title.strip(),
                    "url": link.strip(),
                    "description": description.strip()[:500],
                    "content": description.strip()[:500],
                    "publishedAt": pub_date,
                    "source": {"name": _extract_domain(url)},
                })
    except Exception as e:
        print(f"  Warning: Could not fetch RSS feed {url}: {e}")

    return articles


def _get_text(element, tag):
    """Safely get text content of a child element."""
    child = element.find(tag)
    return child.text if child is not None and child.text else None


def _get_attr(element, tag, attr):
    """Safely get an attribute from a child element."""
    child = element.find(tag)
    return child.get(attr) if child is not None else None


def _extract_domain(url):
    """Extract a readable domain name from a URL."""
    try:
        from urllib.parse import urlparse
        parsed = urlparse(url)
        domain = parsed.netloc.replace("www.", "")
        return domain.split(".")[0].capitalize()
    except Exception:
        return "RSS"


def get_rss_ai_news():
    """Fetch AI news from all configured RSS feeds."""
    all_articles = []
    for feed_url in RSS_FEEDS:
        articles = fetch_rss_feed(feed_url)
        all_articles.extend(articles)
    return all_articles


if __name__ == "__main__":
    print("Testing RSS feed fetcher...")
    articles = get_rss_ai_news()
    print(f"Fetched {len(articles)} articles from RSS feeds.")
    for article in articles[:5]:
        print(f"  - [{article['source']['name']}] {article['title']}")
