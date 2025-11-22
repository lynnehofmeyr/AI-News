import os
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the API key from the environment
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
NEWS_API_URL = "https://newsapi.org/v2/everything"

def get_ai_news():
    """
    Fetches the latest AI news from the NewsAPI.org service.
    """
    if not NEWS_API_KEY:
        print("Error: NEWS_API_KEY not found. Please set it in your .env file.")
        return []

    params = {
        "q": '"Artificial Intelligence" OR "AI"',
        "sortBy": "publishedAt",
        "language": "en",
        "apiKey": NEWS_API_KEY,
        "domains": "techcrunch.com,venturebeat.com,wired.com,theverge.com,arstechnica.com,spectrum.ieee.org,sciencedaily.com,deepmind.com,openai.com,microsoft.com,deeplearning.ai,marktechpost.com,kdnuggets.com,bair.berkeley.edu,ai.googleblog.com,machinelearningmastery.com,towardsdatascience.com,aws.amazon.com,news.mit.edu,distill.pub"
    }

    try:
        response = requests.get(NEWS_API_URL, params=params)
        response.raise_for_status()  # Raise an HTTPError for bad responses (4xx or 5xx)
        data = response.json()
        return data.get("articles", [])
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        # The response text might contain more details from the API
        if response.text:
            print(f"API Response: {response.text}")
        return []
    except requests.exceptions.RequestException as req_err:
        print(f"A request error occurred: {req_err}")
        return []

# This block allows us to test the function directly
if __name__ == "__main__":
    print("Testing get_ai_news function...")
    articles = get_ai_news()
    if articles:
        print(f"Successfully fetched {len(articles)} articles.")
        # Print the titles of the first 5 articles
        for article in articles[:5]:
            print(f"- {article['title']}")
    else:
        print("Failed to fetch articles.")
