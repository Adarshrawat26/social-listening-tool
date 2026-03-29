"""Test real-time scraper with fixed field names"""
import os
import sys
import django

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.realtime_twitter_scraper import RealTimeTwitterScraper

print("="*60)
print("TESTING REAL-TIME TWITTER SCRAPER")
print("="*60)

scraper = RealTimeTwitterScraper()

# Test search
print("\nSearching for 'poverty' in Chhattisgarh context...")
tweets = scraper.search_keyword_chhattisgarh("poverty", max_results=5)

print(f"\n📊 Results: {len(tweets)} tweets fetched")

if tweets:
    print("\n✅ TWEETS ARE LOADING CORRECTLY!\n")
    print("Sample Tweet Details:")
    print("-" * 60)
    tweet = tweets[0]
    print(f"ID: {tweet['tweet_id']}")
    print(f"Username: @{tweet['username']}")
    print(f"Text: {tweet['text'][:100]}...")
    print(f"Created: {tweet['created_at']}")
    print(f"Likes: {tweet['favorite_count']}")
    print(f"Retweets: {tweet['retweet_count']}")
    print(f"Replies: {tweet['reply_count']}")
    print(f"URL: {tweet['url']}")
    print(f"Search Keyword: {tweet['search_keyword']}")
    
    print("\n" + "="*60)
    print("ALL TWEETS:")
    print("="*60)
    for i, t in enumerate(tweets, 1):
        print(f"{i}. @{t['username']}: {t['text'][:60]}...")
else:
    print("\n❌ NO TWEETS LOADED")
    print("Check API connection and rate limits")

print("\n" + "="*60)
