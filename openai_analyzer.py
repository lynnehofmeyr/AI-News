import os
import openai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Get the OpenAI API key from the environment
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Initialize the OpenAI client
client = openai.OpenAI(api_key=OPENAI_API_KEY)

def summarize_text(text):
    """
    Uses OpenAI to summarize a given text.
    """
    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY not found. Please set it in your .env file.")
        return "Summary unavailable due to missing API key."

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini", # Using a cost-effective model for summarization
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes text concisely."},
                {"role": "user", "content": f"Summarize the following text:\n\n{text}"}
            ],
            max_tokens=150, # Limit summary length
            temperature=0.5 # Keep summaries factual
        )
        return response.choices[0].message.content.strip()
    except openai.APIError as e:
        print(f"OpenAI API Error during summarization: {e}")
        return "Summary unavailable due to API error."
    except Exception as e:
        print(f"An unexpected error occurred during summarization: {e}")
        return "Summary unavailable due to unexpected error."

def identify_trends(texts):
    """
    Uses OpenAI to identify key trends from a list of texts.
    """
    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY not found. Please set it in your .env file.")
        return "Trends unavailable due to missing API key."

    try:
        # Join the list of texts into a single string for the prompt
        combined_text = "\n".join(texts)
        
        response = client.chat.completions.create(
            model="gpt-4o-mini", # Using a cost-effective model for trend identification
            messages=[
                {"role": "system", "content": "You are a helpful assistant that identifies key trends and topics from a list of texts. Provide a concise list of 3-5 main trends with brief descriptions."},
                {"role": "user", "content": f"Identify the main trends from the following texts:\n\n{combined_text}"}
            ],
            max_tokens=400, # Limit response length
            temperature=0.7 # Allow a bit more creativity for trend identification
        )
        return response.choices[0].message.content.strip()
    except openai.APIError as e:
        print(f"OpenAI API Error during trend identification: {e}")
        return "Trends unavailable due to API error."
    except Exception as e:
        print(f"An unexpected error occurred during trend identification: {e}")
        return "Trends unavailable due to unexpected error."

# Define the categories for classification
CATEGORIES = [
    "General AI News",
    "Technology AI News",
    "Blogs AI News",
    "AI Personalities News",
    "Social & Videos"
]

def classify_article(text):
    """
    Uses OpenAI to classify a given text into predefined categories.
    """
    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY not found. Please set it in your .env file.")
        return "Uncategorized"

    try:
        category_list = ", ".join(CATEGORIES)
        response = client.chat.completions.create(
            model="gpt-4o-mini", # Using a cost-effective model for classification
            messages=[
                {"role": "system", "content": f"You are a helpful assistant that classifies text into one of the following categories: {category_list}. Respond with only the category name.\n\nCategories:\n- General AI News: Broad news about AI, industry trends, policy, or market analysis.\n- Technology AI News: News about AI hardware, software tools, models, techniques, or applications.\n- Blogs AI News: Articles from personal or corporate blogs, often opinionated or tutorial-based.\n- AI Personalities News: News or updates about prominent figures in the AI community.\n- Social & Videos: Content from social media platforms or video platforms like YouTube.\n\nExample:\nText: 'New research from MIT details a breakthrough in quantum machine learning algorithms.'\nCategory: Academic\n\nText: 'Elon Musk tweets about Neuralink's latest brain-computer interface progress.'\nCategory: AI Personalities News\n\nText: 'How to build a simple neural network in Python.'\nCategory: Blogs AI News\n\nText: 'Google announces new AI model for creative writing.'\nCategory: Technology AI News\n\nText: 'AI is expected to add trillions to the global economy by 2030.'\nCategory: General AI News\n\nText: 'Top 5 AI YouTube channels to follow.'\nCategory: Social & Videos"},
                {"role": "user", "content": f"Classify the following text:\n\n{text}"}
            ],
            max_tokens=50, # Category name should be short
            temperature=0.0 # Keep classification deterministic
        )
        category = response.choices[0].message.content.strip()
        # Validate if the returned category is one of our predefined ones
        if category in CATEGORIES:
            return category
        else:
            # Attempt to map common misclassifications or provide a default
            if "Blog" in category: return "Blogs AI News"
            if "General" in category: return "General AI News"
            if "Technology" in category: return "Technology AI News"
            if "Personalities" in category: return "AI Personalities News"
            if "Social" in category or "Video" in category: return "Social & Videos"
            return "Uncategorized"
    except openai.APIError as e:
        print(f"OpenAI API Error during classification: {e}")
        return "Uncategorized"
    except Exception as e:
        print(f"An unexpected error occurred during classification: {e}")
        return "Uncategorized"

# This block allows us to test the functions directly
if __name__ == "__main__":
    print("Testing OpenAI Analyzer connection...")
    sample_text = """
    Artificial intelligence (AI) is rapidly transforming various industries, from healthcare to finance.
    Recent advancements in large language models (LLMs) like GPT-4o have enabled more sophisticated
    natural language processing capabilities, leading to breakthroughs in areas such as content generation,
    customer service, and data analysis. However, the rapid development of AI also raises concerns about
    ethics, job displacement, and the need for robust regulatory frameworks. Companies like Google, Microsoft,
    and Nvidia are investing heavily in AI research and development, pushing the boundaries of what's possible.
    The integration of AI into everyday life is expected to accelerate, bringing both immense opportunities
    and significant challenges.
    """
    summary = summarize_text(sample_text)
    print("\n--- Sample Summary ---")
    print(summary)

    sample_headlines = [
        "Nvidia's new AI chip boosts data center performance",
        "Google unveils new AI model for creative writing",
        "Ethical concerns rise with rapid AI deployment",
        "Microsoft invests heavily in AI research",
        "AI in healthcare: diagnosing diseases faster",
        "Job market impact: AI automation and new roles",
        "AI startups secure record funding rounds",
        "Regulating AI: governments debate new laws"
    ]
    trends = identify_trends(sample_headlines)
    print("\n--- Sample Trends ---")
    print(trends)

    # Test classification
    print("\n--- Sample Classification ---")
    sample_article_text_blog = "This blog post explores the latest trends in AI ethics and responsible AI development."
    sample_article_text_academic = "New research from MIT details a breakthrough in quantum machine learning algorithms."
    sample_article_text_personality = "Demis Hassabis, CEO of Google DeepMind, gave a keynote speech on the future of AGI."
    sample_article_text_general = "AI is expected to add trillions to the global economy by 2030."

    print(f"'{sample_article_text_blog}' -> {classify_article(sample_article_text_blog)}")
    print(f"'{sample_article_text_academic}' -> {classify_article(sample_article_text_academic)}")
    print(f"'{sample_article_text_personality}' -> {classify_article(sample_article_text_personality)}")
    print(f"'{sample_article_text_general}' -> {classify_article(sample_article_text_general)}")

    # Test user type classification
    print("\n--- Sample User Type Classification ---")
    sample_article_text_business = "New AI platform boosts quarterly earnings for enterprises."
    sample_article_text_creative = "AI tool generates stunning visuals for marketing campaigns."
    sample_article_text_student = "Beginner's guide to machine learning algorithms."
    sample_article_text_developer = "Advanced Python library for neural network optimization."

    print(f"'{sample_article_text_business}' -> {classify_user_type(sample_article_text_business)}")
    print(f"'{sample_article_text_creative}' -> {classify_user_type(sample_article_text_creative)}")
    print(f"'{sample_article_text_student}' -> {classify_user_type(sample_article_text_student)}")
    print(f"'{sample_article_text_developer}' -> {classify_user_type(sample_article_text_developer)}")

