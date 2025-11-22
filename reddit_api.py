import os
import praw
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the Reddit API credentials from the environment
REDDIT_CLIENT_ID = os.getenv("REDDIT_CLIENT_ID")
REDDIT_CLIENT_SECRET = os.getenv("REDDIT_CLIENT_SECRET")
REDDIT_USER_AGENT = os.getenv("REDDIT_USER_AGENT")

# Authenticate with the Reddit API
reddit = praw.Reddit(
    client_id=REDDIT_CLIENT_ID,
    client_secret=REDDIT_CLIENT_SECRET,
    user_agent=REDDIT_USER_AGENT,
)

def get_ai_subreddits_posts(subreddit_names=["ArtificialInteligence", "MachineLearning", "Futurology"]):
    """
    Fetches the top posts from a list of AI-related subreddits.
    """
    if not all([REDDIT_CLIENT_ID, REDDIT_CLIENT_SECRET, REDDIT_USER_AGENT]):
        print("Error: Reddit API credentials not found. Please set them in your .env file.")
        return []

    all_posts = []
    print(f"Fetching posts from subreddits: {', '.join(subreddit_names)}")
    for sub_name in subreddit_names:
        try:
            subreddit = reddit.subreddit(sub_name)
            # Using .hot() to get popular posts. limit=5 gets the top 5.
            hot_posts = subreddit.hot(limit=3)
            for post in hot_posts:
                all_posts.append({
                    "subreddit": sub_name,
                    "title": post.title,
                    "score": post.score,
                    "url": post.url
                })
        except Exception as e:
            print(f"Could not fetch posts from r/{sub_name}. Error: {e}")
    
    return all_posts

# This block allows us to test the function directly
if __name__ == "__main__":
    print("Testing Reddit API connection...")
    posts = get_ai_subreddits_posts()
    if posts:
        print(f"Successfully fetched {len(posts)} posts from Reddit.")
        # Print the titles of the fetched posts
        for post in posts:
            print(f"- [r/{post['subreddit']}] {post['title']} (Score: {post['score']})")
    else:
        print("Failed to fetch any posts from Reddit.")
