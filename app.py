import streamlit as st
import main
import datetime

st.set_page_config(layout="wide")

# Inject custom CSS for smaller text and card-like layout
st.markdown("""
<style>
h1 { font-size: 3em; }
h2 { font-size: 2em; }
h3 { font-size: 1.5em; }
p { font-size: 1em; }
.stMarkdown { font-size: 1em; }
.stText { font-size: 1em; }

.st-emotion-cache-1r6dm5m { /* Streamlit main content padding */
    padding-top: 1rem;
    padding-right: 1rem;
    padding-left: 1rem;
    padding-bottom: 1rem;
}

.st-emotion-cache-1c7y2jl { /* Streamlit block container padding */
    padding-top: 1rem;
    padding-right: 1rem;
    padding-left: 1rem;
    padding-bottom: 1rem;
}

.card {
    border: 1px solid #ddd;
    border-radius: 5px;
    padding: 15px;
    margin-bottom: 15px;
    box-shadow: 2px 2px 8px rgba(0,0,0,0.1);
    height: 100%; /* Ensure cards in a row have same height */
    display: flex;
    flex-direction: column;
}

.card-category {
    border-radius: 3px;
    padding: 3px 8px;
    font-size: 0.8em;
    font-weight: bold;
    margin-bottom: 10px;
    display: inline-block;
}

/* Category Colors */
.card-category.General-AI-News { background-color: #e0f7fa; color: #006064; }
.card-category.Technology-AI-News { background-color: #e8f5e9; color: #2e7d32; }
.card-category.Blogs-AI-News { background-color: #fff3e0; color: #e65100; }
.card-category.AI-Personalities-News { background-color: #f3e5f5; color: #6a1b9a; }
.card-category.Social-&-Videos { background-color: #ffebee; color: #c62828; }
.card-category.Featured { background-color: #fffde7; color: #fbc02d; }
.card-category.Uncategorized { background-color: #f5f5f5; color: #424242; }

.card-title {
    font-size: 1.2em;
    font-weight: bold;
    margin-bottom: 5px;
}

.card-summary {
    font-size: 0.9em;
    color: #555;
    flex-grow: 1; /* Push button to bottom */
}

.card-read-more {
    margin-top: 10px;
    text-align: right;
}
</style>
""", unsafe_allow_html=True)

# --- Data Fetching and Analysis ---
@st.cache_data(ttl=3600) # Cache data for 1 hour
def get_data():
    return main.main()

# Run the main data collection and analysis
# This will call the main() function from main.py
# and get the processed data
with st.spinner("Fetching and analyzing AI news... This might take a moment."):
    data = get_data()

summarized_articles = data["summarized_articles"]
trends = data["trends"]
youtube_videos = data["youtube_videos"]
featured_article = data["featured_article"]

# --- Header and Sidebar ---
st.title("The AI Digest")

# Sidebar
st.sidebar.header("AI Content Focus")
selected_category = st.sidebar.radio(
    "",
    ("All AI News", "General AI News", "Technology AI News", "Blogs AI News", "AI Personalities News", "Social & Videos"),
    index=0 # Default to All AI News
)

st.sidebar.markdown("--- ")
st.sidebar.header("Connect Us")
st.sidebar.write("Email: info@ainexus.com") # Placeholder
st.sidebar.write("Follow Us: @AINexusDigest") # Placeholder

# --- Main Content ---

# Featured AI Highlight
st.markdown("## Featured AI Highlight")
if featured_article:
    st.markdown(f"""
    <div class="card">
        <div class="card-category">Featured</div>
        <div class="card-title">{featured_article['title']}</div>
        <div class="card-summary">{featured_article['summary']}</div>
        <div class="card-read-more"><a href="{featured_article['url']}" target="_blank">Explore Research Details</a></div>
    </div>
    """, unsafe_allow_html=True)
else:
    st.write("No featured article today.")

st.markdown("## Latest AI Insights")

# Filter articles by selected category
if selected_category == "All AI News":
    filtered_articles = summarized_articles
else:
    filtered_articles = [art for art in summarized_articles if art.get('category') == selected_category]

# Display Summarized Articles in a Grid
if filtered_articles:
    cols_per_row = 3 # Display 3 articles per row
    num_articles = len(filtered_articles)
    
    for i in range(0, num_articles, cols_per_row):
        cols = st.columns(cols_per_row)
        for j in range(cols_per_row):
            if i + j < num_articles:
                article = filtered_articles[i + j]
                with cols[j]:
                    st.markdown(f"""
                    <div class="card">
                        <div class="card-category">{article.get('category', 'Uncategorized')}</div>
                        <div class="card-title">{article['title']}</div>
                        <div class="card-summary">{article['summary']}</div>
                        <div class="card-read-more"><a href="{article['url']}" target="_blank">Read More</a></div>
                    </div>
                    """, unsafe_allow_html=True)
else:
    st.write("No news articles found for this category.")

st.markdown("--- ")

# Display YouTube Videos (simple list for now, can be integrated into cards later)
st.markdown("## Top AI YouTube Videos")
if youtube_videos:
    for video in youtube_videos:
        st.markdown(f"- [{video['title']}]({video['url']})")
else:
    st.write("No YouTube videos found today.")

st.markdown("--- ")
st.caption(f"Generated on {datetime.datetime.now().strftime("%B %d, %Y")}")