from news_api import get_ai_news
from rss_feed import get_rss_ai_news
from formatter import format_digest
from openai_analyzer import summarize_text, identify_trends, classify_article
import time
from datetime import datetime
from youtube_api import get_ai_youtube_videos


MAX_ARTICLES = 10


def main():
    print("Starting AI News Feed data collection...\n")

    # --- Phase 1: Data Collection ---

    # Fetch news from NewsAPI
    news_articles = get_ai_news()
    print(f"Fetched {len(news_articles)} articles from NewsAPI.")
    time.sleep(1)

    # Fetch news from RSS feeds
    rss_articles = get_rss_ai_news()
    print(f"Fetched {len(rss_articles)} articles from RSS feeds.")
    time.sleep(1)

    # Merge and deduplicate articles by title
    seen_titles = set()
    all_articles = []
    for article in news_articles + rss_articles:
        title = article.get("title", "")
        if title and title not in seen_titles:
            seen_titles.add(title)
            all_articles.append(article)

    print(f"Total unique articles: {len(all_articles)}")

    # Fetch YouTube videos
    youtube_videos = get_ai_youtube_videos()
    print(f"Fetched {len(youtube_videos)} YouTube videos.")
    time.sleep(1)

    print("Data collection complete.\n")

    # --- Phase 2: AI-Powered Analysis ---
    print("--- Starting AI Analysis ---\n")

    summarized_articles_data = []
    all_article_titles = []

    if all_articles:
        print(f"Processing top {min(MAX_ARTICLES, len(all_articles))} articles:\n")

        for i, article in enumerate(all_articles[:MAX_ARTICLES]):
            title = article.get("title", "Untitled")
            print(f"  [{i+1}] Processing: {title}")

            # Get raw text for summarization
            raw_text = article.get("description") or article.get("content") or title

            # AI-powered summarization
            summary = summarize_text(raw_text)

            # AI-powered classification
            category = classify_article(f"{title}. {raw_text[:300]}")

            # Get source info
            source = article.get("source", {})
            source_name = source.get("name", "") if isinstance(source, dict) else str(source)

            summarized_articles_data.append({
                "title": title,
                "summary": summary,
                "url": article.get("url", "#"),
                "category": category,
                "source": source_name,
                "published_at": article.get("publishedAt", ""),
            })
            all_article_titles.append(title)

        # Select featured article (first one with the longest summary)
        featured_article = max(
            summarized_articles_data,
            key=lambda a: len(a["summary"]),
            default=None,
        )

        # AI-powered trend identification
        print("\n  Identifying trends...")
        trends = identify_trends(all_article_titles)
    else:
        print("No articles to analyze.")
        trends = "No trends identified."
        featured_article = None

    print("\n--- AI Analysis Complete ---\n")

    result_data = {
        "summarized_articles": summarized_articles_data,
        "trends": trends,
        "youtube_videos": youtube_videos,
        "featured_article": featured_article,
    }
    return result_data


if __name__ == "__main__":
    data = main()

    print("--- Generating Daily Digest ---\n")

    digest_content = format_digest(
        data["summarized_articles"],
        [item["summary"] for item in data["summarized_articles"]],
        data["trends"],
        data["youtube_videos"],
    )

    filename = f"daily_digest_{datetime.now().strftime('%Y-%m-%d')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(digest_content)
    print(f"Daily digest saved to {filename}\n")
    print("--- All tasks complete ---\n")
