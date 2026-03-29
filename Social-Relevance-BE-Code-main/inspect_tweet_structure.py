"""Detailed tweet structure inspection"""
import os
import requests
import json
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY')

response = requests.get(
    'https://api.twitterapi.io/twitter/tweet/advanced_search',
    headers={'X-API-Key': API_KEY, 'Content-Type': 'application/json'},
    params={'query': 'Chhattisgarh', 'max_results': 2},
    timeout=15
)

if response.status_code == 200:
    data = response.json()
    tweets = data.get('tweets', [])
    
    print("="*60)
    print(f"FULL RESPONSE STRUCTURE")
    print("="*60)
    print(f"Total tweets: {len(tweets)}\n")
    
    if tweets:
        print("FIRST TWEET STRUCTURE:")
        print(json.dumps(tweets[0], indent=2))
        
        print("\n" + "="*60)
        print("CHECKING KEY FIELDS:")
        print("="*60)
        tweet = tweets[0]
        print(f"ID: {tweet.get('id')}")
        print(f"Text: {tweet.get('text', '')[:80]}...")
        print(f"Created: {tweet.get('created_at')}")
        print(f"Author field: {tweet.get('author')}")
        print(f"User field: {tweet.get('user')}")
        print(f"Like count: {tweet.get('like_count')}")
        print(f"Retweet count: {tweet.get('retweet_count')}")
else:
    print(f"Error: {response.status_code} - {response.text}")
