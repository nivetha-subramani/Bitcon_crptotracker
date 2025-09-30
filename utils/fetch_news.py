import requests
import os
from dotenv import load_dotenv

load_dotenv()

def get_crypto_news():
    """
    Fetch latest business/crypto news using NewsAPI.
    """
    api_key = os.getenv("NEWS_API_KEY")
    if not api_key:
        print("❌ NEWS_API_KEY not found. Please add it to your .env file.")
        return []

    url = f"https://newsapi.org/v2/top-headlines?category=business&language=en&apiKey={api_key}"
    try:
        response = requests.get(url)
        response.raise_for_status()
        return response.json().get("articles", [])
    except requests.exceptions.RequestException as e:
        print(f"Error fetching news: {e}")
        return []
