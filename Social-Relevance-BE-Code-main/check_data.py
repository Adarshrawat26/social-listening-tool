"""
Quick script to check scraped data in database
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.models import NewsArticle
from twitter.models import Tweet

print("\n" + "="*60)
print("📰 NEWS ARTICLES IN DATABASE")
print("="*60)

news_count = NewsArticle.objects.count()
print(f"\n✅ Total Articles: {news_count}\n")

if news_count > 0:
    print("Recent 10 Articles:")
    print("-" * 60)
    for i, article in enumerate(NewsArticle.objects.all()[:10], 1):
        print(f"{i}. Keyword: {article.keyword}")
        print(f"   Title: {article.title[:80]}...")
        print(f"   URL: {article.url[:60]}...")
        print(f"   Scraped: {article.scraped_at}")
        print()
else:
    print("⚠️  No articles found yet. Scraping may still be in progress.\n")

print("\n" + "="*60)
print("🐦 TWEETS IN DATABASE")
print("="*60)

tweet_count = Tweet.objects.count()
print(f"\n✅ Total Tweets: {tweet_count}\n")

if tweet_count > 0:
    print("Recent 10 Tweets:")
    print("-" * 60)
    for i, tweet in enumerate(Tweet.objects.all()[:10], 1):
        print(f"{i}. Username: @{tweet.username}")
        print(f"   Text: {tweet.text[:80]}...")
        print(f"   Engagement: {tweet.favorite_count} ❤️  {tweet.retweet_count} 🔁")
        print(f"   Scraped: {tweet.scraped_at}")
        print()
else:
    print("⚠️  No tweets found yet.\n")

print("="*60)
print(f"📊 SUMMARY: {news_count} articles, {tweet_count} tweets")
print("="*60 + "\n")
