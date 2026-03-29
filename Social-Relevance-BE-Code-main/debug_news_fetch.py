import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet
from news.models import NewsArticle
from django.utils import timezone
from datetime import timedelta

keyword = "rape"  # Replace with your search keyword

# Check data in last 2 minutes
two_min_ago = timezone.now() - timedelta(minutes=2)

recent_tweets = Tweet.objects.filter(scraped_at__gte=two_min_ago)
recent_news = NewsArticle.objects.filter(scraped_at__gte=two_min_ago)

print(f"🔍 CHECKING LAST 2 MINUTES OF DATA")
print("=" * 50)
print(f"⏰ Current time: {timezone.now()}")
print(f"⏰ 2 minutes ago: {two_min_ago}")
print(f"\n📊 TOTAL in last 2 minutes:")
print(f"   Tweets: {recent_tweets.count()}")
print(f"   News: {recent_news.count()}")

# Check if they match the keyword
keyword_tweets = recent_tweets.filter(text__icontains=keyword)
keyword_news = recent_news.filter(
    title__icontains=keyword
) | recent_news.filter(
    content__icontains=keyword
)

print(f"\n🔎 Containing keyword '{keyword}':")
print(f"   Tweets: {keyword_tweets.count()}")
print(f"   News: {keyword_news.count()}")

# Show sample recent news (any keyword)
print(f"\n📰 ALL Recent News Articles (last 2 min):")
for article in recent_news[:5]:
    print(f"   - Title: {article.title[:80]}")
    print(f"     Scraped: {article.scraped_at}")
    print(f"     Has '{keyword}'? {keyword.lower() in article.title.lower() or keyword.lower() in (article.content or '').lower()}")
    print()

# Check news scraper function
print(f"\n🔧 Testing news scraper directly...")
try:
    from news.realtime_news_scraper import fetch_realtime_news
    test_results = fetch_realtime_news(keyword, max_results=5)
    print(f"✅ News scraper returned: {test_results}")
except Exception as e:
    print(f"❌ News scraper error: {e}")
