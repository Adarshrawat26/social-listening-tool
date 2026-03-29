"""
Check Twitter scraper progress
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet
from django.db.models import Count

# Get total tweets
total_tweets = Tweet.objects.count()

print("\n" + "="*80)
print("📊 TWITTER SCRAPER PROGRESS")
print("="*80)
print(f"\n📥 Total tweets in database: {total_tweets:,}")

# Get latest 5 tweets
print("\n📰 Latest tweets:")
latest_tweets = Tweet.objects.all()[:5]
for tweet in latest_tweets:
    print(f"   • @{tweet.username}: {tweet.text[:60]}...")
    print(f"     Scraped: {tweet.scraped_at.strftime('%Y-%m-%d %H:%M:%S')}")

# Get tweets by username
print("\n👥 Tweets by profile:")
profile_stats = Tweet.objects.values('username').annotate(
    tweet_count=Count('id')
).order_by('-tweet_count')[:10]

for stat in profile_stats:
    print(f"   • @{stat['username']}: {stat['tweet_count']:,} tweets")

print("\n" + "="*80 + "\n")
