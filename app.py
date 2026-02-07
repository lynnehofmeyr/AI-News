import streamlit as st
import main
import datetime

st.set_page_config(
    page_title="The AI Digest",
    page_icon="",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown("""
<style>
/* Layout */
h1 { font-size: 2.4em; font-weight: 700; }
h2 { font-size: 1.6em; font-weight: 600; margin-top: 1.5rem; }
h3 { font-size: 1.3em; }

/* Cards */
.card {
    border: 1px solid #e0e0e0;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 16px;
    background: #ffffff;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    display: flex;
    flex-direction: column;
    height: 100%;
    transition: box-shadow 0.2s;
}
.card:hover { box-shadow: 0 4px 12px rgba(0,0,0,0.12); }

.featured-card {
    border: 2px solid #fbc02d;
    border-radius: 8px;
    padding: 20px;
    margin-bottom: 20px;
    background: linear-gradient(135deg, #fffde7 0%, #fff9c4 100%);
    box-shadow: 0 2px 8px rgba(251,192,45,0.15);
}

.card-category {
    border-radius: 12px;
    padding: 3px 10px;
    font-size: 0.75em;
    font-weight: 600;
    margin-bottom: 8px;
    display: inline-block;
    text-transform: uppercase;
    letter-spacing: 0.5px;
}

/* Category Colors */
.card-category.General-AI-News { background-color: #e0f7fa; color: #006064; }
.card-category.Technology-AI-News { background-color: #e8f5e9; color: #2e7d32; }
.card-category.Blogs-AI-News { background-color: #fff3e0; color: #e65100; }
.card-category.AI-Personalities-News { background-color: #f3e5f5; color: #6a1b9a; }
.card-category.Social-Videos { background-color: #ffebee; color: #c62828; }
.card-category.Featured { background-color: #fffde7; color: #f57f17; }
.card-category.Uncategorized { background-color: #f5f5f5; color: #424242; }

.card-title {
    font-size: 1.1em;
    font-weight: 600;
    margin-bottom: 6px;
    line-height: 1.3;
}

.card-source {
    font-size: 0.78em;
    color: #888;
    margin-bottom: 6px;
}

.card-summary {
    font-size: 0.9em;
    color: #555;
    line-height: 1.5;
    flex-grow: 1;
}

.card-read-more {
    margin-top: 12px;
    text-align: right;
}
.card-read-more a {
    font-size: 0.85em;
    font-weight: 600;
    text-decoration: none;
    color: #1976d2;
}
.card-read-more a:hover { text-decoration: underline; }

/* Trends */
.trends-box {
    background: #f5f5f5;
    border-radius: 8px;
    padding: 16px;
    margin-bottom: 20px;
    border-left: 4px solid #1976d2;
}

/* Stats bar */
.stats-bar {
    display: flex;
    gap: 24px;
    margin-bottom: 16px;
    flex-wrap: wrap;
}
.stat-item {
    font-size: 0.9em;
    color: #666;
}
.stat-item strong {
    color: #333;
    font-size: 1.4em;
}

/* Video grid */
.video-item {
    padding: 8px 0;
    border-bottom: 1px solid #eee;
}
.video-item:last-child { border-bottom: none; }
</style>
""", unsafe_allow_html=True)

# --- Data Fetching ---
@st.cache_data(ttl=3600)
def get_data():
    return main.main()

with st.spinner("Fetching and analyzing AI news..."):
    data = get_data()

summarized_articles = data["summarized_articles"]
trends = data["trends"]
youtube_videos = data["youtube_videos"]
featured_article = data["featured_article"]

# --- Sidebar ---
st.sidebar.title("The AI Digest")
st.sidebar.caption(f"Updated {datetime.datetime.now().strftime('%B %d, %Y at %H:%M')}")

st.sidebar.markdown("---")
st.sidebar.header("Filter by Category")

# Build category list from actual data
categories = sorted(set(a.get("category", "Uncategorized") for a in summarized_articles))
category_options = ["All AI News"] + categories
selected_category = st.sidebar.radio("", category_options, index=0)

# Search
st.sidebar.markdown("---")
st.sidebar.header("Search")
search_query = st.sidebar.text_input("Search articles", placeholder="e.g. GPT, robotics, ethics...")

st.sidebar.markdown("---")
st.sidebar.header("Connect With Us")
st.sidebar.write("Email: info@ainexus.com")
st.sidebar.write("Follow: @AINexusDigest")

# --- Main Content ---
st.title("The AI Digest")

# Stats bar
article_count = len(summarized_articles)
video_count = len(youtube_videos)
category_count = len(categories)
st.markdown(f"""
<div class="stats-bar">
    <div class="stat-item"><strong>{article_count}</strong> Articles</div>
    <div class="stat-item"><strong>{video_count}</strong> Videos</div>
    <div class="stat-item"><strong>{category_count}</strong> Categories</div>
</div>
""", unsafe_allow_html=True)

# --- Trends Section ---
if trends and trends != "No trends identified.":
    st.markdown("## Trending Topics")
    st.markdown(f'<div class="trends-box">{trends}</div>', unsafe_allow_html=True)

# --- Featured Article ---
st.markdown("## Featured Highlight")
if featured_article:
    cat_class = featured_article.get("category", "Uncategorized").replace(" ", "-").replace("&", "")
    st.markdown(f"""
    <div class="featured-card">
        <div class="card-category Featured">FEATURED</div>
        <div class="card-category {cat_class}" style="margin-left: 4px;">{featured_article.get('category', '')}</div>
        <div class="card-title" style="font-size: 1.3em; margin-top: 8px;">{featured_article['title']}</div>
        <div class="card-source">{featured_article.get('source', '')}</div>
        <div class="card-summary">{featured_article['summary']}</div>
        <div class="card-read-more"><a href="{featured_article['url']}" target="_blank">Read Full Article &rarr;</a></div>
    </div>
    """, unsafe_allow_html=True)
else:
    st.info("No featured article available today.")

# --- Articles Grid ---
st.markdown("## Latest AI Insights")

# Filter articles
filtered_articles = summarized_articles
if selected_category != "All AI News":
    filtered_articles = [a for a in filtered_articles if a.get("category") == selected_category]
if search_query:
    query_lower = search_query.lower()
    filtered_articles = [
        a for a in filtered_articles
        if query_lower in a.get("title", "").lower()
        or query_lower in a.get("summary", "").lower()
        or query_lower in a.get("source", "").lower()
    ]

if filtered_articles:
    cols_per_row = 3
    for i in range(0, len(filtered_articles), cols_per_row):
        cols = st.columns(cols_per_row)
        for j in range(cols_per_row):
            idx = i + j
            if idx < len(filtered_articles):
                article = filtered_articles[idx]
                cat_class = article.get("category", "Uncategorized").replace(" ", "-").replace("&", "")
                with cols[j]:
                    st.markdown(f"""
                    <div class="card">
                        <div class="card-category {cat_class}">{article.get('category', 'Uncategorized')}</div>
                        <div class="card-title">{article['title']}</div>
                        <div class="card-source">{article.get('source', '')}</div>
                        <div class="card-summary">{article['summary']}</div>
                        <div class="card-read-more"><a href="{article['url']}" target="_blank">Read More &rarr;</a></div>
                    </div>
                    """, unsafe_allow_html=True)
else:
    if search_query:
        st.warning(f'No articles matching "{search_query}" in this category.')
    else:
        st.info("No articles found for this category.")

st.markdown("---")

# --- YouTube Videos ---
st.markdown("## Top AI YouTube Videos")
if youtube_videos:
    vid_cols = st.columns(min(len(youtube_videos), 3))
    for i, video in enumerate(youtube_videos):
        with vid_cols[i % 3]:
            video_id = video["url"].split("v=")[-1] if "v=" in video["url"] else ""
            if video_id:
                st.markdown(f"""
                <div class="card" style="text-align: center;">
                    <img src="https://img.youtube.com/vi/{video_id}/mqdefault.jpg"
                         style="width:100%; border-radius:4px; margin-bottom:8px;">
                    <div class="card-title" style="font-size:0.95em;">{video['title']}</div>
                    <div class="card-read-more"><a href="{video['url']}" target="_blank">Watch &rarr;</a></div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"- [{video['title']}]({video['url']})")
else:
    st.info("No YouTube videos found today.")

st.markdown("---")
st.caption(f"AI News Digest | Generated on {datetime.datetime.now().strftime('%B %d, %Y at %H:%M')} | Powered by NewsAPI, RSS, YouTube & OpenAI")
