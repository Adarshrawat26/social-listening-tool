"""
Load data to Supabase in small batches to avoid timeout
"""
import os
import django
import json
from django.db import transaction

os.environ['DEBUG'] = 'False'
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet
from news.models import NewsArticle
from django.contrib.auth.models import User

print("=" * 60)
print("📥 LOADING DATA TO SUPABASE (BATCH MODE)")
print("=" * 60)

# Read backup
print("\n📂 Reading backup...")
with open('backup_sqlite.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print(f"✅ Found {len(data)} objects")

# Separate by model
tweets_data = [obj for obj in data if obj['model'] == 'twitter.tweet']
news_data = [obj for obj in data if obj['model'] == 'news.newsarticle']
users_data = [obj for obj in data if obj['model'] == 'auth.user']

print(f"\n📊 Breakdown:")
print(f"   Users: {len(users_data)}")
print(f"   Tweets: {len(tweets_data)}")
print(f"   News: {len(news_data)}")

# Load users first
print(f"\n⏳ Loading {len(users_data)} users...")
for user_obj in users_data:
    fields = user_obj['fields']
    User.objects.get_or_create(
        username=fields['username'],
        defaults={
            'email': fields.get('email', ''),
            'is_staff': fields.get('is_staff', False),
            'is_active': fields.get('is_active', True),
            'is_superuser': fields.get('is_superuser', False),
        }
    )
print("✅ Users loaded")

# Load tweets in batches
batch_size = 20  # Smaller batches for Supabase timeout limits
print(f"\n⏳ Loading {len(tweets_data)} tweets in batches of {batch_size}...")
for i in range(0, len(tweets_data), batch_size):
    batch = tweets_data[i:i+batch_size]
    tweets_to_create = []
    
    for tweet_obj in batch:
        fields = tweet_obj['fields']
        tweet = Tweet(
            tweet_id=fields.get('tweet_id', ''),
            text=fields.get('text', ''),
            username=fields.get('username', ''),
            created_at=fields.get('created_at', ''),
            retweet_count=fields.get('retweet_count', 0),
            favorite_count=fields.get('favorite_count', 0),
            reply_count=fields.get('reply_count', 0),
            quote_count=fields.get('quote_count', 0),
            url=fields.get('url', ''),
            scraped_at=fields.get('scraped_at'),
        )
        tweets_to_create.append(tweet)
    
    try:
        Tweet.objects.bulk_create(tweets_to_create, ignore_conflicts=True)
        print(f"   ✓ Loaded batch {i//batch_size + 1}/{(len(tweets_data)-1)//batch_size + 1}")
    except Exception as e:
        print(f"   ⚠ Batch {i//batch_size + 1} failed: {e}")
        continue

print("✅ Tweets loaded")

# Load news in batches
print(f"\n⏳ Loading {len(news_data)} news articles in batches of {batch_size}...")
for i in range(0, len(news_data), batch_size):
    batch = news_data[i:i+batch_size]
    news_to_create = []
    
    for news_obj in batch:
        fields = news_obj['fields']
        article = NewsArticle(
            keyword=fields.get('keyword', ''),
            title=fields.get('title', ''),
            content=fields.get('content', ''),
            authors=fields.get('authors', ''),
            publish_date=fields.get('publish_date'),
            url=fields.get('url', ''),
            scraped_at=fields.get('scraped_at'),
        )
        news_to_create.append(article)
    
    try:
        NewsArticle.objects.bulk_create(news_to_create, ignore_conflicts=True)
        print(f"   ✓ Loaded batch {i//batch_size + 1}/{(len(news_data)-1)//batch_size + 1}")
    except Exception as e:
        print(f"   ⚠ Batch {i//batch_size + 1} failed: {e}")
        continue

print("✅ News loaded")

# Verify
print("\n🔍 Verifying final counts...")
final_tweets = Tweet.objects.count()
final_news = NewsArticle.objects.count()

print(f"\n📊 SUPABASE DATABASE:")
print(f"   Tweets: {final_tweets}")
print(f"   News: {final_news}")

if final_tweets > 0 and final_news > 0:
    print("\n✅ MIGRATION COMPLETE!")
    print("\n🎉 Your Django app is now using Supabase PostgreSQL!")
    print("\nNext: Start server and test dashboard")
else:
    print("\n⚠️  Warning: Data counts seem low")
