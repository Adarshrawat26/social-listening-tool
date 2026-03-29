"""Quick test to check if tweets are being fetched"""
import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY')
print(f"Testing with API Key: {API_KEY[:20]}...\n")

# Test 1: Simple search
print("="*60)
print("TEST 1: Search for 'Chhattisgarh'")
print("="*60)

response = requests.get(
    'https://api.twitterapi.io/twitter/tweet/advanced_search',
    headers={'X-API-Key': API_KEY, 'Content-Type': 'application/json'},
    params={'query': 'Chhattisgarh', 'max_results': 5},
    timeout=15
)

print(f"Status Code: {response.status_code}")

if response.status_code == 200:
    data = response.json()
    tweets = data.get('tweets', [])
    print(f"✅ SUCCESS! Found {len(tweets)} tweets\n")
    
    if tweets:
        print("Sample Tweet:")
        tweet = tweets[0]
        print(f"  ID: {tweet.get('id')}")
        print(f"  Author: @{tweet.get('author', {}).get('username', 'unknown')}")
        print(f"  Text: {tweet.get('text', '')[:100]}...")
        print(f"  Likes: {tweet.get('like_count', 0)}")
        print(f"  Retweets: {tweet.get('retweet_count', 0)}")
    else:
        print("⚠️ No tweets in response")
        print(f"Response: {data}")
else:
    print(f"❌ Error: {response.text}")

# Test 2: User tweets
print("\n" + "="*60)
print("TEST 2: Get tweets from @ChhattisgarhCMO")
print("="*60)

response2 = requests.get(
    'https://api.twitterapi.io/twitter/user/tweets',
    headers={'X-API-Key': API_KEY, 'Content-Type': 'application/json'},
    params={'username': 'ChhattisgarhCMO', 'max_results': 5},
    timeout=15
)

print(f"Status Code: {response2.status_code}")

if response2.status_code == 200:
    data2 = response2.json()
    tweets2 = data2.get('tweets', [])
    print(f"✅ SUCCESS! Found {len(tweets2)} tweets from user\n")
    
    if tweets2:
        print("Sample Tweet:")
        tweet2 = tweets2[0]
        print(f"  ID: {tweet2.get('id')}")
        print(f"  Text: {tweet2.get('text', '')[:100]}...")
        print(f"  Date: {tweet2.get('created_at', 'unknown')}")
    else:
        print("⚠️ No tweets in response")
else:
    print(f"❌ Error: {response2.text}")

print("\n" + "="*60)
