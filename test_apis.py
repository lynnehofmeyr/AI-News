#!/usr/bin/env python3
"""
Test script to verify all API keys are working correctly.
Run this after adding your API keys to the .env file.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

def test_newsapi():
    """Test NewsAPI connection"""
    print("\n" + "="*50)
    print("Testing NewsAPI...")
    print("="*50)

    from news_api import get_ai_news
    articles = get_ai_news()

    if articles:
        print(f"✓ SUCCESS: Fetched {len(articles)} articles")
        print(f"\nSample article:")
        print(f"  Title: {articles[0]['title']}")
        print(f"  Source: {articles[0]['source']['name']}")
        return True
    else:
        print("✗ FAILED: Could not fetch articles")
        print("  Check your NEWS_API_KEY in .env file")
        return False

def test_youtube():
    """Test YouTube API connection"""
    print("\n" + "="*50)
    print("Testing YouTube API...")
    print("="*50)

    from youtube_api import get_ai_youtube_videos
    videos = get_ai_youtube_videos(max_results=3)

    if videos:
        print(f"✓ SUCCESS: Fetched {len(videos)} videos")
        print(f"\nSample video:")
        print(f"  Title: {videos[0]['title']}")
        print(f"  URL: {videos[0]['url']}")
        return True
    else:
        print("✗ FAILED: Could not fetch videos")
        print("  Check your YOUTUBE_API_KEY in .env file")
        return False

def test_openai():
    """Test OpenAI API connection (optional)"""
    print("\n" + "="*50)
    print("Testing OpenAI API (Optional)...")
    print("="*50)

    openai_key = os.getenv("OPENAI_API_KEY")
    if not openai_key or openai_key == "YOUR_OPENAI_API_KEY":
        print("⊘ SKIPPED: No OpenAI API key configured")
        print("  (This is optional - your app works without it)")
        return None

    from openai_analyzer import summarize_text
    test_text = "Artificial Intelligence is transforming how we work and live."
    summary = summarize_text(test_text)

    if "unavailable" not in summary.lower():
        print(f"✓ SUCCESS: OpenAI API is working")
        print(f"\nSample summary: {summary[:100]}...")
        return True
    else:
        print("✗ FAILED: Could not connect to OpenAI")
        print("  Check your OPENAI_API_KEY in .env file")
        return False

def main():
    print("\n" + "="*50)
    print("AI News Feed - API Connection Test")
    print("="*50)

    # Check if .env exists
    if not os.path.exists(".env"):
        print("\n✗ ERROR: .env file not found!")
        print("  Please create a .env file with your API keys")
        return

    # Test each API
    newsapi_ok = test_newsapi()
    youtube_ok = test_youtube()
    openai_ok = test_openai()

    # Summary
    print("\n" + "="*50)
    print("Test Summary")
    print("="*50)
    print(f"NewsAPI:  {'✓ Working' if newsapi_ok else '✗ Failed'}")
    print(f"YouTube:  {'✓ Working' if youtube_ok else '✗ Failed'}")
    print(f"OpenAI:   {'✓ Working' if openai_ok == True else '⊘ Skipped' if openai_ok is None else '✗ Failed'}")

    if newsapi_ok and youtube_ok:
        print("\n✓ Your app is ready to run!")
        print("\nTo start the app, run:")
        print("  streamlit run app.py")
    else:
        print("\n✗ Please fix the failing API keys before running the app")
        print("\nEdit the .env file and add your keys:")
        print("  NEWS_API_KEY=\"your_key_here\"")
        print("  YOUTUBE_API_KEY=\"your_key_here\"")

if __name__ == "__main__":
    main()
