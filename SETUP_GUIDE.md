# AI News Feed - Setup Guide

## Quick Start

This guide will help you get your AI News Feed app running with the necessary API keys.

---

## Prerequisites

- Python 3.7+ installed
- Internet connection
- Email addresses for API signups

---

## Step 1: Get Your API Keys

### 1️⃣ NewsAPI Key (REQUIRED)

**Purpose**: Fetches AI news from major tech publications

**Steps to get it**:
1. Go to: https://newsapi.org/register
2. Fill in your details:
   - Email address
   - Choose "For educational or personal projects"
3. Verify your email
4. Log in and copy your API key from the dashboard
5. **Free tier**: 100 requests/day (sufficient for testing)

---

### 2️⃣ YouTube Data API Key (REQUIRED)

**Purpose**: Fetches AI-related YouTube videos

**Steps to get it**:
1. Go to: https://console.cloud.google.com/
2. Sign in with your Google account
3. Create a new project:
   - Click "Select a project" → "New Project"
   - Name it "AI News Feed"
   - Click "Create"
4. Enable YouTube Data API v3:
   - In the search bar, type "YouTube Data API v3"
   - Click on it and press "Enable"
5. Create credentials:
   - Click "Credentials" in the left sidebar
   - Click "Create Credentials" → "API Key"
   - Copy the API key that appears
   - (Optional) Click "Restrict Key" to limit it to YouTube Data API v3
6. **Free tier**: 10,000 units/day (your app uses ~5 units per run)

---

### 3️⃣ OpenAI API Key (OPTIONAL)

**Purpose**: AI-powered summarization (currently disabled in code)

**Steps to get it**:
1. Go to: https://platform.openai.com/api-keys
2. Sign up or log in
3. Click "Create new secret key"
4. Name it "AI News Feed"
5. Copy the key immediately (you won't see it again!)
6. **Cost**: Pay-as-you-go (~$0.002 per article with GPT-4o-mini)

**Note**: The app currently works without this key because the OpenAI features are disabled in the code.

---

## Step 2: Configure Your .env File

1. Open the `.env` file in a text editor
2. Replace the placeholder values with your actual API keys:

```env
# Replace with your actual API keys
NEWS_API_KEY="your_newsapi_key_here"
YOUTUBE_API_KEY="your_youtube_api_key_here"
OPENAI_API_KEY="your_openai_key_here"
```

**Important**: Keep the quotes around the values!

---

## Step 3: Test Your Setup

Run the test script to verify your API keys work:

```bash
python test_apis.py
```

You should see:
- ✓ SUCCESS for NewsAPI
- ✓ SUCCESS for YouTube
- ⊘ SKIPPED for OpenAI (if you didn't add a key)

---

## Step 4: Run the App

If all tests pass, start the Streamlit app:

```bash
streamlit run app.py
```

The app will:
1. Open in your browser at http://localhost:8501
2. Fetch AI news articles
3. Fetch YouTube videos
4. Display everything in a nice dashboard

---

## Troubleshooting

### "HTTP error occurred: 401"
- **Problem**: Invalid API key
- **Solution**: Double-check you copied the key correctly in .env

### "HTTP error occurred: 429"
- **Problem**: Rate limit exceeded
- **Solution**: Wait an hour or upgrade to a paid plan

### "No articles found"
- **Problem**: NewsAPI might be down or filtering too aggressively
- **Solution**: Check https://newsapi.org/status

### YouTube videos not loading
- **Problem**: Invalid YouTube API key or quota exceeded
- **Solution**: Verify the key in Google Cloud Console

---

## Cost Estimates

**NewsAPI** (Free Tier):
- 100 requests/day = 100 app runs/day
- $0/month

**YouTube API** (Free Tier):
- 10,000 units/day = ~2,000 app runs/day
- $0/month

**OpenAI** (Pay-as-you-go):
- If enabled: ~$0.006 per app run
- ~$0.18 for 30 runs/month
- Currently disabled, so $0/month

**Total Monthly Cost**: $0 (with free tiers)

---

## Next Steps

- Run `streamlit run app.py` to start the app
- Customize the categories in `app.py`
- Add more news sources in `news_api.py`
- Enable OpenAI summarization in `main.py` (requires uncommenting code)

---

## Support

If you run into issues:
1. Run `python test_apis.py` to diagnose
2. Check the console output for error messages
3. Verify your API keys in the .env file
4. Ensure you have internet connectivity

Happy news reading! 🤖📰
