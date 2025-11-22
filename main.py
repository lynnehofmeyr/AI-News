from news_api import get_ai_news
from reddit_api import get_ai_subreddits_posts
from x_api import get_ai_tweets
from formatter import format_digest # New import
import time
from datetime import datetime # New import for filename
from youtube_api import get_ai_youtube_videos # New import

def main():
    print("Starting AI News Feed data collection...\n") # Added newline for consistency

    # Fetch news from NewsAPI
    news_articles = get_ai_news()
    print(f"Fetched {len(news_articles)} articles from NewsAPI.")
    time.sleep(2) # Pause for 2 seconds

    # Fetch posts from Reddit
    # reddit_posts = get_ai_subreddits_posts()
    # print(f"Fetched {len(reddit_posts)} posts from Reddit.")
    # time.sleep(2) # Pause for 2 seconds

    # Fetch tweets from X
    # tweets = get_ai_tweets()
    # print(f"Fetched {len(tweets)} tweets from X.")

    # Fetch YouTube videos
    youtube_videos = get_ai_youtube_videos()
    print(f"Fetched {len(youtube_videos)} YouTube videos.")
    time.sleep(2) # Pause for 2 seconds

    print("Data collection complete.\n") # Added newline for consistency

    # --- Phase 2: AI-Powered Analysis ---
    print("--- Starting AI Analysis ---\n") # Added newline for consistency

    summarized_articles_data = [] # To store summarized articles for formatting
    all_article_titles = [] # To store all titles for trend identification

    # Summarize News Articles
    if news_articles:
        print("Processing News Articles:\n") # Added newline for consistency
        categories = ["General AI News", "Technology AI News", "Blogs AI News"]
        for i, article in enumerate(news_articles[:3]): # Process top 3 articles
            print(f"  Processing: {article['title']}")
            summary = (article['description'] or article['content'] or article['title'])[:200] + "..." # Use description as summary
            category = categories[i] # Assign a different category to each article
            
            summarized_articles_data.append({
                "title": article['title'],
                "summary": summary,
                "url": article['url'],
                "category": category, # Add category to data
            })
            all_article_titles.append(article['title'])

        # Select a featured article (for now, just the first one)
        featured_article = summarized_articles_data[0] if summarized_articles_data else None

        # Identify Trends from News Articles
        trends = "Trend analysis disabled for demo."
    else:
        print("No news articles to analyze.")
        trends = "No trends identified." # Default if no articles
    
    print("\n--- AI Analysis Complete ---\n") # Added newline for consistency

    # Return the collected and analyzed data
    result_data = {
        "summarized_articles": summarized_articles_data,
        "trends": trends,
        "youtube_videos": youtube_videos, # New: Include YouTube videos
        "featured_article": featured_article # New: Include featured article
    }
    print(f"DEBUG: main.main() returning type: {type(result_data)}\n") # Debug print
    return result_data


if __name__ == "__main__":
    # When main.py is run directly, it will still save to file for testing
    # In app.py, it will call main() and get the returned data
    data = main()
    
    # --- Phase 4: Output and Presentation (for direct run) ---\n") # Added newline for consistency
    print("--- Generating Daily Digest (for direct run) ---\n") # Added newline for consistency
    
    # Format the digest content
    digest_content = format_digest(data["summarized_articles"], [item['summary'] for item in data["summarized_articles"]], data["trends"], data["youtube_videos"])

    # Save to file
    filename = f"daily_digest_{datetime.now().strftime('%Y-%m-%d')}.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(digest_content)
    print(f"Daily digest saved to {filename}\n") # Added newline for consistency

    print("--- All tasks complete (for direct run) ---\n") # Added newline for consistency