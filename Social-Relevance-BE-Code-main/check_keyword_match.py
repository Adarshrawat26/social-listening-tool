import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.models import NewsArticle
from twitter.models import Tweet
from django.utils import timezone
from datetime import timedelta

# Check last 3 minutes
recent_threshold = timezone.now() - timedelta(minutes=3)
keyword = "rape"  # The keyword user searched for

recent_news = NewsArticle.objects.filter(scraped_at__gte=recent_threshold)
recent_tweets = Tweet.objects.filter(scraped_at__gte=recent_threshold)

# Filter by keyword
matching_news = recent_news.filter(title__icontains=keyword) | recent_news.filter(content__icontains=keyword)
matching_tweets = recent_tweets.filter(text__icontains=keyword)

print(f"📊 REALTIME FETCH RESULTS (Last 3 minutes)")
print("=" * 60)
print(f"\nTotal fetched:")
print(f"  - Tweets: {recent_tweets.count()}")
print(f"  - News: {recent_news.count()}")

print(f"\nMatching keyword '{keyword}':")
print(f"  - Tweets: {matching_tweets.count()}")
print(f"  - News: {matching_news.count()}")

print(f"\n📰 Recent News Titles (showing what WAS fetched):")
for i, article in enumerate(recent_news[:5], 1):
    has_keyword = keyword.lower() in article.title.lower() or (article.content and keyword.lower() in article.content.lower())
    print(f"  {i}. {article.title[:65]}")
    print(f"     ✓ Contains '{keyword}': {has_keyword}")

print(f"\n🐦 Recent Tweets (showing what WAS fetched):")
for i, tweet in enumerate(recent_tweets[:3], 1):
    has_keyword = keyword.lower() in tweet.text.lower()
    print(f"  {i}. {tweet.text[:65]}")
    print(f"     ✓ Contains '{keyword}': {has_keyword}")
