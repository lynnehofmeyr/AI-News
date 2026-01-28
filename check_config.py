#!/usr/bin/env python3
"""
Simple configuration checker for API keys.
This checks if your .env file is properly configured.
"""

import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("\n" + "="*60)
print("AI News Feed - Configuration Checker")
print("="*60)

# Check if .env exists
if not os.path.exists(".env"):
    print("\n✗ ERROR: .env file not found!")
    print("  Please create a .env file with your API keys")
    exit(1)

print("\n✓ .env file found")
print("\nChecking API keys configuration...\n")

# Check each API key
keys_config = {
    "NEWS_API_KEY": {
        "required": True,
        "description": "NewsAPI key for fetching articles",
        "get_url": "https://newsapi.org/register"
    },
    "YOUTUBE_API_KEY": {
        "required": True,
        "description": "YouTube API key for fetching videos",
        "get_url": "https://console.cloud.google.com/"
    },
    "OPENAI_API_KEY": {
        "required": False,
        "description": "OpenAI key for summarization (optional)",
        "get_url": "https://platform.openai.com/api-keys"
    }
}

all_required_set = True

for key_name, config in keys_config.items():
    key_value = os.getenv(key_name)

    print(f"\n{key_name}:")
    print(f"  Purpose: {config['description']}")

    if not key_value:
        print(f"  Status: ✗ NOT SET")
        if config['required']:
            print(f"  Action: REQUIRED - Get key from: {config['get_url']}")
            all_required_set = False
        else:
            print(f"  Action: Optional - Get from: {config['get_url']}")
    elif key_value.startswith("YOUR_"):
        print(f"  Status: ✗ PLACEHOLDER VALUE")
        if config['required']:
            print(f"  Action: REQUIRED - Replace with real key from: {config['get_url']}")
            all_required_set = False
        else:
            print(f"  Action: Optional - Replace with real key from: {config['get_url']}")
    else:
        # Key is set and doesn't look like a placeholder
        masked_key = key_value[:8] + "..." + key_value[-4:] if len(key_value) > 12 else "***"
        print(f"  Status: ✓ SET ({masked_key})")
        print(f"  Action: Looks good!")

# Final summary
print("\n" + "="*60)
print("Summary")
print("="*60)

if all_required_set:
    print("\n✓ All required API keys are configured!")
    print("\nNext steps:")
    print("  1. To test if keys actually work:")
    print("     python main.py")
    print("\n  2. To run the web app:")
    print("     streamlit run app.py")
    print("\n  The app will open at: http://localhost:8501")
else:
    print("\n✗ Some required API keys are missing or have placeholder values")
    print("\nPlease update your .env file with real API keys.")
    print("See SETUP_GUIDE.md for detailed instructions.")

print("\n" + "="*60 + "\n")
