"""
Standalone test for RealTimeTwitterScraper - no Django required.
Tests only the search_keyword_chhattisgarh() method.
"""
import os
import sys

# Load .env before importing scraper
from pathlib import Path
env_path = Path(__file__).parent / '.env'
if env_path.exists():
    from dotenv import load_dotenv
    load_dotenv(env_path)

# Import scraper (requests only - no Django)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# We need to test the API logic without Django - copy the core logic
import requests

API_KEY = os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')
BASE_URL = "https://api.twitterapi.io/twitter/tweet/advanced_search"

def test_scraper_logic(keyword="poverty", max_results=5):
    """Mimics RealTimeTwitterScraper.search_keyword_chhattisgarh exactly"""
    query = f"{keyword} Chhattisgarh"
    params = {
        "query": query,
        "max_results": max_results
    }
    headers = {
        "X-API-Key": API_KEY,
        "Content-Type": "application/json"
    }
    print(f"API Key (last 8 chars): ...{API_KEY[-8:] if API_KEY else 'MISSING'}")
    print(f"Query: {query}")
    print(f"Params: {params}")
    print()
    
    response = requests.get(BASE_URL, headers=headers, params=params, timeout=30)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        tweets = data.get('tweets', [])
        print(f"Tweets count: {len(tweets)}")
        if tweets:
            t = tweets[0]
            print(f"First tweet keys: {list(t.keys())}")
            author = t.get('author', {})
            print(f"Author keys: {list(author.keys()) if isinstance(author, dict) else 'N/A'}")
        return data
    else:
        print(f"Error: {response.text[:500]}")
        return None

if __name__ == "__main__":
    print("=" * 60)
    print("STANDALONE REALTIME TWITTER SCRAPER TEST")
    print("=" * 60)
    result = test_scraper_logic()
    print()
    print("=" * 60)
    if result and result.get('tweets'):
        print("SUCCESS - Scraper logic works")
    else:
        print("FAILED - Check API key, params, or response format")
    print("=" * 60)
