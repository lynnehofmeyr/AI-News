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
        print("Warning: X_BEARER_TOKEN not found. Returning mock data.")
        return [
            {
                "text": "Just tried the new GPT-5 model and it's mind-blowing! #AI #Tech",
                "author_id": "123456789",
                "created_at": "2023-10-27T12:00:00Z"
            },
            {
                "text": "The rapid advancement of AI agents is going to change how we work forever. #FutureOfWork",
                "author_id": "987654321",
                "created_at": "2023-10-27T11:30:00Z"
            },
            {
                "text": "Anyone else experimenting with local LLMs? The performance on consumer hardware is getting impressive. #LocalAI",
                "author_id": "112233445",
                "created_at": "2023-10-27T10:45:00Z"
            }
        ]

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
