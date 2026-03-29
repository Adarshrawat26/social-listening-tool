"""
Simple data loader - load backup_sqlite.json into Supabase
"""
import os
import django
import json

# Ensure PostgreSQL mode
os.environ['DEBUG'] = 'False'
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from django.core import serializers
from django.db import transaction
from twitter.models import Tweet
from news.models import NewsArticle

print("=" * 60)
print("📥 LOADING DATA INTO SUPABASE")
print("=" * 60)

# Load JSON file
print("\n📂 Reading backup_sqlite.json...")
with open('backup_sqlite.json', 'r', encoding='utf-8') as f:
    data = json.load(f)
    
print(f"✅ Found {len(data)} objects in backup")

# Count object types
tweet_count = len([obj for obj in data if obj['model'] == 'twitter.tweet'])
news_count = len([obj for obj in data if obj['model'] == 'news.newsarticle'])

print(f"\n📊 Data breakdown:")
print(f"   Tweets: {tweet_count}")
print(f"   News Articles: {news_count}")

# Load data
print("\n⏳ Loading data (this may take a minute)...")

try:
    with transaction.atomic():
        # Deserialize and save
        for obj in serializers.deserialize('json', json.dumps(data)):
            obj.save()
    
    print("✅ Data loaded successfully!")
    
    # Verify
    print("\n🔍 Verifying...")
    final_tweets = Tweet.objects.count()
    final_news = NewsArticle.objects.count()
    
    print(f"\n📊 Final counts in Supabase:")
    print(f"   Tweets: {final_tweets}")
    print(f"   News Articles: {final_news}")
    
    if final_tweets == tweet_count and final_news == news_count:
        print("\n✅ MIGRATION COMPLETE!")
        print("\n🎉 Your Django app is now using Supabase PostgreSQL!")
        print("\n📋 Test it:")
        print("   conda run -n social_env python manage.py runserver")
        print("   Visit: http://127.0.0.1:8000/dashboard/realtime/")
    else:
        print("\n⚠️  Warning: Counts don't match exactly")
        
except Exception as e:
    print(f"\n❌ Error loading data: {e}")
    import traceback
    traceback.print_exc()
