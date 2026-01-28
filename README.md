# AI News Feed 🤖📰

A Streamlit web application that aggregates AI news from multiple sources and displays them in a beautiful dashboard.

## 🚀 Quick Start

### 1. Check Your Configuration
```bash
python check_config.py
```

### 2. Get Your API Keys
You need **2 API keys** to run this app (both are free):

- **NewsAPI** → https://newsapi.org/register (Free: 100 requests/day)
- **YouTube API** → https://console.cloud.google.com/ (Free: 10,000 units/day)
- **OpenAI** → https://platform.openai.com/api-keys (Optional, pay-as-you-go)

📖 See [SETUP_GUIDE.md](SETUP_GUIDE.md) for detailed instructions on getting API keys.

### 3. Configure Your .env File
Edit `.env` and replace the placeholder values:
```env
NEWS_API_KEY="your_actual_newsapi_key"
YOUTUBE_API_KEY="your_actual_youtube_key"
OPENAI_API_KEY="your_actual_openai_key"  # Optional
```

### 4. Test Your Setup
```bash
# Check if keys are configured
python check_config.py

# Test if the app can fetch data (requires internet)
python main.py
```

### 5. Run the Web App
```bash
streamlit run app.py
```

The app will open at: **http://localhost:8501**

---

## 📁 Project Structure

```
AI-News/
├── app.py                 # Streamlit web interface
├── main.py               # Main orchestration logic
├── news_api.py           # NewsAPI integration
├── youtube_api.py        # YouTube API integration
├── reddit_api.py         # Reddit API (currently disabled)
├── x_api.py              # X/Twitter API (currently disabled)
├── openai_analyzer.py    # OpenAI summarization (currently disabled)
├── formatter.py          # Output formatting
├── .env                  # API keys (YOU NEED TO EDIT THIS)
├── requirements.txt      # Python dependencies
├── check_config.py       # Configuration checker
├── test_apis.py          # API connection tester
└── SETUP_GUIDE.md        # Detailed setup instructions
```

---

## 🎯 Features

- ✅ Fetches AI news from major tech publications
- ✅ Displays YouTube videos about AI
- ✅ Categorizes content (General AI, Technology, Blogs, etc.)
- ✅ Featured article highlight
- ✅ Responsive card-based layout
- ✅ Cached data (refreshes every hour)
- ⏸️ Reddit integration (disabled, can be enabled)
- ⏸️ X/Twitter integration (disabled, can be enabled)
- ⏸️ AI-powered summarization (disabled, can be enabled)

---

## 💰 Cost Breakdown

**Current Configuration (Free)**:
- NewsAPI: Free tier (100 requests/day)
- YouTube API: Free tier (10,000 units/day)
- **Total: $0/month**

**If You Enable OpenAI**:
- ~$0.006 per run with GPT-4o-mini
- ~$0.18 for 30 runs/month
- Only needed if you want AI-generated summaries

---

## 🔧 Troubleshooting

### "Cannot fetch articles"
- Check that your NEWS_API_KEY is correct in .env
- Verify you have internet connectivity
- NewsAPI free tier may have rate limits

### "YouTube videos not loading"
- Check that your YOUTUBE_API_KEY is correct in .env
- Ensure YouTube Data API v3 is enabled in Google Cloud Console

### "Module not found" errors
- Run: `pip install -r requirements.txt`

### App won't start
- Make sure Streamlit is installed: `pip install streamlit`
- Check if port 8501 is already in use

---

## 📝 Current Status

✅ **Working**: NewsAPI, YouTube API, Streamlit interface
⏸️ **Disabled**: OpenAI summarization, Reddit, X/Twitter (code exists but commented out)

The app is fully functional with just NewsAPI and YouTube API keys!

---

## 🎨 Customization

### Add More News Sources
Edit `news_api.py` and add domains to the `domains` parameter:
```python
"domains": "techcrunch.com,venturebeat.com,your-site.com"
```

### Change Categories
Edit `app.py` to modify the category list and styling.

### Enable AI Summarization
1. Add OpenAI API key to .env
2. Uncomment the OpenAI code in `main.py`
3. The app will use GPT-4o-mini for article summaries

---

## 📚 Resources

- [NewsAPI Documentation](https://newsapi.org/docs)
- [YouTube Data API Documentation](https://developers.google.com/youtube/v3)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [OpenAI API Documentation](https://platform.openai.com/docs)

---

## 🤝 Next Steps

1. Run `python check_config.py` to see what's missing
2. Get your API keys (see SETUP_GUIDE.md)
3. Update your .env file
4. Run `python main.py` to test
5. Run `streamlit run app.py` to start the web app

Enjoy your AI news feed! 🎉
