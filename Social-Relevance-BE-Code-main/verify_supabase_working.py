"""
Quick verification that Supabase connection is working with Django
"""
import os
os.environ['DEBUG'] = 'False'
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')

import django
django.setup()

from twitter.models import Tweet
from news.models import NewsArticle
from django.utils import timezone
from datetime import timedelta

print("=" * 70)
print("✅ SUPABASE CONNECTION VERIFICATION")
print("=" * 70)

# Test connection
try:
    tweet_count = Tweet.objects.count()
    news_count = NewsArticle.objects.count()
    
    print(f"\n📊 DATABASE STATS:")
    print(f"   ✓ Total Tweets: {tweet_count}")
    print(f"   ✓ Total News Articles: {news_count}")
    
    # Get recent data
    recent = timezone.now() - timedelta(days=7)
    recent_tweets = Tweet.objects.filter(scraped_at__gte=recent).count()
    recent_news = NewsArticle.objects.filter(scraped_at__gte=recent).count()
    
    print(f"\n📅 RECENT DATA (Last 7 days):")
    print(f"   ✓ Recent Tweets: {recent_tweets}")
    print(f"   ✓ Recent News: {recent_news}")
    
    # Sample data
    if news_count > 0:
        latest_news = NewsArticle.objects.order_by('-scraped_at').first()
        print(f"\n📰 LATEST NEWS ARTICLE:")
        print(f"   Title: {latest_news.title[:60]}...")
        print(f"   Keyword: {latest_news.keyword}")
        print(f"   Date: {latest_news.scraped_at}")
    
    if tweet_count > 0:
        latest_tweet = Tweet.objects.order_by('-scraped_at').first()
        print(f"\n🐦 LATEST TWEET:")
        print(f"   Text: {latest_tweet.text[:60]}...")
        print(f"   Username: {latest_tweet.username}")
        print(f"   Date: {latest_tweet.scraped_at}")
    
    print("\n" + "=" * 70)
    print("✅ SUCCESS! Supabase connection is working perfectly!")
    print("=" * 70)
    print("\n🚀 Your Django server is now connected to Supabase PostgreSQL")
    print("💡 You can access it at: http://127.0.0.1:8000")
    print("\n📖 See API_ENDPOINTS.md for available endpoints")
    
except Exception as e:
    print(f"\n❌ ERROR: {e}")
    print("\nConnection failed. Check your Cloudflare WARP connection.")
