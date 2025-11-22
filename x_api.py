import os
import tweepy
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the X API credentials from the environment
X_BEARER_TOKEN = os.getenv("X_BEARER_TOKEN")

# Authenticate with the X API using the Bearer Token (App-only authentication)
client = tweepy.Client(X_BEARER_TOKEN)

def get_ai_tweets(query='("Artificial Intelligence" OR AI) -is:retweet lang:en', max_results=10):
    """
    Fetches recent tweets based on a query.
    """
    if not X_BEARER_TOKEN:
        print("Error: X_BEARER_TOKEN not found. Please set it in your .env file.")
        return []

    all_tweets = []
    print(f"Searching X for: '{query}' (max {max_results} results)")
    try:
        response = client.search_recent_tweets(
            query,
            tweet_fields=["created_at", "author_id"],
            max_results=max_results
        )
        if response.data:
            for tweet in response.data:
                all_tweets.append({
                    "text": tweet.text,
                    "author_id": tweet.author_id,
                    "created_at": tweet.created_at
                })
        else:
            print("No tweets found for the given query.")
    except tweepy.TweepyException as e:
        print(f"Error fetching tweets: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    
    return all_tweets

# This block allows us to test the function directly
if __name__ == "__main__":
    print("Testing X API connection...")
    tweets = get_ai_tweets()
    if tweets:
        print(f"Successfully fetched {len(tweets)} tweets from X.")
        # Print the text of the fetched tweets
        for tweet in tweets:
            print(f"- {tweet['text']} (Author ID: {tweet['author_id']})")
    else:
        print("Failed to fetch any tweets from X.")
