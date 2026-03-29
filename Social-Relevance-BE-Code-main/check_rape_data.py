import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet
from news.models import NewsArticle
from django.utils import timezone
from datetime import timedelta

keyword = "rape"

# Check all data (no time filter)
all_tweets = Tweet.objects.filter(text__icontains=keyword)
all_news = NewsArticle.objects.filter(title__icontains=keyword) | NewsArticle.objects.filter(content__icontains=keyword)

print(f"📊 DATABASE CHECK FOR KEYWORD: '{keyword}'")
print("=" * 50)
print(f"\n✅ Total tweets containing '{keyword}': {all_tweets.count()}")
print(f"✅ Total news containing '{keyword}': {all_news.count()}")

# Check within 1 hour
one_hour_ago = timezone.now() - timedelta(hours=1)
recent_tweets = all_tweets.filter(scraped_at__gte=one_hour_ago)
recent_news = all_news.filter(scraped_at__gte=one_hour_ago)

print(f"\n⏰ Within LAST 1 HOUR:")
print(f"   Tweets: {recent_tweets.count()}")
print(f"   News: {recent_news.count()}")

# Show sample data
print(f"\n📝 Sample tweets containing '{keyword}':")
for tweet in all_tweets[:3]:
    print(f"   - {tweet.text[:80]}... (scraped at: {tweet.scraped_at})")
    
print(f"\n📰 Sample news containing '{keyword}':")
for article in all_news[:3]:
    print(f"   - {article.title} (scraped at: {article.scraped_at})")

# Check current time
print(f"\n🕒 Current time: {timezone.now()}")
print(f"🕒 1 hour ago threshold: {one_hour_ago}")

# Check if there's ANY data at all
print(f"\n📦 Total Database Contents:")
print(f"   Total tweets: {Tweet.objects.count()}")
print(f"   Total news: {NewsArticle.objects.count()}")
