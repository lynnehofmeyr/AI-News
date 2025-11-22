from datetime import datetime

def format_digest(news_articles, summaries, trends, youtube_videos):
    """
    Formats the collected news articles, summaries, trends, and YouTube videos into a readable digest string.
    """
    digest_content = ""

    # Header
    today_date = datetime.now().strftime("%B %d, %Y")
    digest_content += f"# AI News Digest - {today_date}\n"
    digest_content += "\n"

    # Trends Section
    digest_content += "## Top AI Trends\n"
    if trends:
        digest_content += trends + "\n\n"
    else:
        digest_content += "No major trends identified today.\n\n"

    # Summarized Articles Section
    digest_content += "## Summarized News Articles\n"
    if news_articles and summaries:
        # Assuming summaries are in the same order as the first 5 news_articles
        for i, article in enumerate(news_articles):
            if i < len(summaries):
                digest_content += f"\n### {article['title']}\n"
                digest_content += f"Summary: {summaries[i]}\n"
                digest_content += f"[Read more]({article['url']})\n"
                digest_content += "---\n"
    else:
        digest_content += "No news articles to summarize today.\n"

    # YouTube Videos Section
    digest_content += "\n## Top AI YouTube Videos\n"
    if youtube_videos:
        for video in youtube_videos:
            digest_content += f"\n- [{video['title']}]({video['url']})\n"
    else:
        digest_content += "No YouTube videos found today.\n"

    return digest_content

# This block allows us to test the function directly
if __name__ == "__main__":
    print("Testing Formatter module...")
    
    # Sample Data for Testing
    sample_news_articles = [
        {"title": "AI Breakthrough in Medical Imaging", "url": "http://example.com/ai-med", "description": "AI now detects diseases faster."},
        {"title": "New Ethics Guidelines for LLMs", "url": "http://example.com/ai-ethics", "description": "Governments propose new rules for AI."},
        {"title": "Robotics and AI in Manufacturing", "url": "http://example.com/ai-robotics", "description": "Factories adopting more AI-powered robots."},
        {"title": "AI in Creative Arts", "url": "http://example.com/ai-art", "description": "AI generating music and paintings."},
        {"title": "Quantum Computing Meets AI", "url": "http://example.com/quantum-ai", "description": "New research on combining quantum and AI."}
    ]
    sample_summaries = [
        "AI is revolutionizing medical imaging by enabling faster disease detection.",
        "New ethical guidelines are being developed to regulate the use of large language models.",
        "Manufacturing is seeing increased adoption of AI-powered robotics for efficiency.",
        "AI is making significant strides in generating creative content like music and art.",
        "Researchers are exploring the powerful synergy between quantum computing and artificial intelligence."
    ]
    sample_trends = "1. Advancements in AI applications across various sectors.\n2. Growing focus on AI ethics and regulation.\n3. Interdisciplinary research in AI."
    sample_youtube_videos = [
        {"title": "What is AI?", "url": "https://www.youtube.com/watch?v=test1"},
        {"title": "AI Explained in 5 Mins", "url": "https://www.youtube.com/watch?v=test2"}
    ]

    formatted_output = format_digest(sample_news_articles, sample_summaries, sample_trends, sample_youtube_videos)
    print(f"Length of formatted output: {len(formatted_output)}")
    print("\n--- Formatted Digest Output ---")
    print(formatted_output)

