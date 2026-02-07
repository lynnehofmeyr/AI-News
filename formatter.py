from datetime import datetime


def format_digest(news_articles, summaries, trends, youtube_videos):
    """
    Formats the collected news articles, summaries, trends, and YouTube videos
    into a readable Markdown digest string.
    """
    today_date = datetime.now().strftime("%B %d, %Y")
    sections = [f"# AI News Digest - {today_date}\n"]

    # Trends Section
    sections.append("## Top AI Trends")
    if trends:
        sections.append(trends + "\n")
    else:
        sections.append("No major trends identified today.\n")

    # Summarized Articles Section
    sections.append("## Summarized News Articles")
    if news_articles and summaries:
        for i, article in enumerate(news_articles):
            if i < len(summaries):
                source = article.get("source", "")
                source_label = f" | Source: {source}" if source else ""
                category = article.get("category", "")
                category_label = f" | Category: {category}" if category else ""

                sections.append(f"\n### {article['title']}")
                sections.append(f"*{category_label}{source_label}*\n")
                sections.append(f"Summary: {summaries[i]}")
                sections.append(f"[Read more]({article['url']})")
                sections.append("---")
    else:
        sections.append("No news articles to summarize today.")

    # YouTube Videos Section
    sections.append("\n## Top AI YouTube Videos")
    if youtube_videos:
        for video in youtube_videos:
            sections.append(f"- [{video['title']}]({video['url']})")
    else:
        sections.append("No YouTube videos found today.")

    return "\n".join(sections)


if __name__ == "__main__":
    print("Testing Formatter module...")

    sample_news_articles = [
        {"title": "AI Breakthrough in Medical Imaging", "url": "http://example.com/ai-med",
         "description": "AI now detects diseases faster.", "source": "TechCrunch", "category": "Technology AI News"},
        {"title": "New Ethics Guidelines for LLMs", "url": "http://example.com/ai-ethics",
         "description": "Governments propose new rules for AI.", "source": "Wired", "category": "General AI News"},
    ]
    sample_summaries = [
        "AI is revolutionizing medical imaging by enabling faster disease detection.",
        "New ethical guidelines are being developed to regulate the use of large language models.",
    ]
    sample_trends = "1. Advancements in AI applications across various sectors.\n2. Growing focus on AI ethics and regulation."
    sample_youtube_videos = [
        {"title": "What is AI?", "url": "https://www.youtube.com/watch?v=test1"},
    ]

    formatted_output = format_digest(sample_news_articles, sample_summaries, sample_trends, sample_youtube_videos)
    print(formatted_output)
