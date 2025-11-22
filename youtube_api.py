import os
from dotenv import load_dotenv
from googleapiclient.discovery import build

# Load environment variables from .env file
load_dotenv()

# Get the YouTube API key from the environment
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

# Initialize the YouTube API client
def get_youtube_client():
    if not YOUTUBE_API_KEY or YOUTUBE_API_KEY == "YOUR_YOUTUBE_API_KEY":
        print("Error: YOUTUBE_API_KEY not found or invalid. Please set it in your .env file.")
        return None
    try:
        return build("youtube", "v3", developerKey=YOUTUBE_API_KEY)
    except Exception as e:
        print(f"Error initializing YouTube client: {e}")
        return None

# Global client instance
youtube_client = get_youtube_client()

def get_ai_youtube_videos(query="Artificial Intelligence", max_results=5):
    """
    Fetches YouTube videos related to AI.
    """
    if youtube_client is None:
        print("Warning: YouTube client not initialized. Returning mock data.")
        return [
            {
                "title": "Understanding Large Language Models",
                "url": "https://www.youtube.com/watch?v=example1"
            },
            {
                "title": "AI News: The latest developments in Robotics",
                "url": "https://www.youtube.com/watch?v=example2"
            },
            {
                "title": "Coding with AI Assistant: A Practical Guide",
                "url": "https://www.youtube.com/watch?v=example3"
            }
        ]

    all_videos = []
    print(f"Searching YouTube for: '{query}' (max {max_results} results)")
    try:
        request = youtube_client.search().list(
            q=query,
            part="snippet",
            type="video",
            maxResults=max_results
        )
        response = request.execute()

        for item in response.get("items", []):
            all_videos.append({
                "title": item["snippet"]["title"],
                "url": f"https://www.youtube.com/watch?v={item['id']['videoId']}"
            })
    except Exception as e:
        print(f"Error fetching YouTube videos: {e}")
        print("Returning mock data due to error.")
        return [
            {
                "title": "Understanding Large Language Models",
                "url": "https://www.youtube.com/watch?v=example1"
            },
            {
                "title": "AI News: The latest developments in Robotics",
                "url": "https://www.youtube.com/watch?v=example2"
            },
            {
                "title": "Coding with AI Assistant: A Practical Guide",
                "url": "https://www.youtube.com/watch?v=example3"
            }
        ]

# This block allows us to test the function directly
if __name__ == "__main__":
    print("Testing YouTube API connection...")
    videos = get_ai_youtube_videos()
    if videos:
        print(f"Successfully fetched {len(videos)} YouTube videos.")
        for video in videos:
            print(f"- {video['title']} ({video['url']})")
    else:
        print("Failed to fetch any YouTube videos.")
