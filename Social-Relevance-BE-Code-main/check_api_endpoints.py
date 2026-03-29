"""
Quick endpoint checker for twitterapi.io
"""

import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')

# Try different possible endpoints
endpoints = [
    "https://api.twitterapi.io/search",
    "https://api.twitterapi.io/v1/search",
    "https://api.twitterapi.io/v1/tweets/search",
    "https://api.twitterapi.io/v1/tweets/search/recent",
    "https://api.twitterapi.io/v2/tweets/search/recent",
    "https://api.twitterapi.io/tweets/search",
    "https://api.twitterapi.io/tweets",
]

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

print("Testing different API endpoints...\n")

for endpoint in endpoints:
    try:
        response = requests.get(endpoint, headers=headers, params={"query": "test", "max_results": 5}, timeout=10)
        print(f"✓ {endpoint}")
        print(f"  Status: {response.status_code}")
        if response.status_code == 200:
            print(f"  ✅ SUCCESS! This endpoint works!")
            print(f"  Response keys: {list(response.json().keys())}")
        else:
            print(f"  Response: {response.text[:100]}")
        print()
    except Exception as e:
        print(f"✗ {endpoint}")
        print(f"  Error: {str(e)[:50]}")
        print()

print("\n" + "="*80)
print("Check twitterapi.io documentation at:")
print("https://twitterapi.io/docs")
print("="*80)
