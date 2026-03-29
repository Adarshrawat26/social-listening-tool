"""
Test script to verify Twitter and News scrapers are working correctly
"""

import os
import sys
import django

# Setup Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.realtime_twitter_scraper import fetch_realtime_tweets
from news.realtime_news_scraper import fetch_realtime_news

def test_twitter_scraper():
    print("=" * 60)
    print("TESTING TWITTER SCRAPER")
    print("=" * 60)
    
    keyword = "poverty"
    result = fetch_realtime_tweets(keyword, max_results=5)
    
    print(f"\n✅ Twitter Scraper Results:")
    print(f"   - Keyword: {keyword}")
    print(f"   - Success: {result.get('success', False)}")
    print(f"   - Total Tweets Fetched: {len(result.get('tweets', []))}")
    print(f"   - Saved to DB: {result.get('stats', {}).get('saved', 0)}")
    print(f"   - Duplicates: {result.get('stats', {}).get('duplicates', 0)}")
    
    print(f"\n📝 Tweet Details:")
    for i, tweet in enumerate(result.get('tweets', []), 1):
        print(f"   {i}. @{tweet['username']}")
        print(f"      Text: {tweet['text'][:80]}...")
        print(f"      Engagement: ❤️{tweet.get('favorite_count', 0)} 🔄{tweet.get('retweet_count', 0)}")
        print()
    
    return result

def test_news_scraper():
    print("=" * 60)
    print("TESTING NEWS SCRAPER")
    print("=" * 60)
    
    keyword = "poverty"
    result = fetch_realtime_news(keyword, max_results=15)
    
    print(f"\n✅ News Scraper Results:")
    print(f"   - Keyword: {keyword}")
    print(f"   - Success: {result.get('success', False)}")
    print(f"   - Total Articles Fetched: {len(result.get('articles', []))}")
    print(f"   - Saved to DB: {result.get('stats', {}).get('saved', 0)}")
    print(f"   - Duplicates: {result.get('stats', {}).get('duplicates', 0)}")
    
    print(f"\n📰 Article Details:")
    for i, article in enumerate(result.get('articles', [])[:5], 1):
        print(f"   {i}. {article['source']}")
        print(f"      Title: {article['title'][:80]}...")
        print(f"      URL: {article['url'][:60]}...")
        print()
    
    return result

if __name__ == "__main__":
    print("\n🚀 Starting Scraper Tests...\n")
    
    # Test Twitter
    twitter_result = test_twitter_scraper()
    
    print("\n" + "=" * 60 + "\n")
    
    # Test News
    news_result = test_news_scraper()
    
    print("\n" + "=" * 60)
    print("✅ TESTS COMPLETED")
    print("=" * 60)
