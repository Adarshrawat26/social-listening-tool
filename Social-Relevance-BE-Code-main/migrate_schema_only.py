"""
Migrate schema to Supabase and load data
Run this AFTER backup while DEBUG=False in .env
"""
import subprocess
import os
import django

# Set PostgreSQL mode
os.environ['DEBUG'] = 'False'
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from django.db import connection
from twitter.models import Tweet
from news.models import NewsArticle

print("=" * 60)
print("🔄 SUPABASE MIGRATION & DATA LOAD")
print("=" * 60)

# Test connection
print("\n🔌 Testing Supabase connection...")
try:
    with connection.cursor() as cursor:
        cursor.execute("SELECT version();")
        version = cursor.fetchone()[0]
        print(f"✅ Connected: {version.split(',')[0]}")
except Exception as e:
    print(f"❌ Connection failed: {e}")
    exit(1)

# Step 1: Migrate schema
print("\n📋 Step 1: Creating database schema...")
result = subprocess.run(
    ["python", "manage.py", "migrate"],
    capture_output=True,
    text=True
)

if result.returncode != 0:
    print(f"❌ Migration failed: {result.stderr}")
    exit(1)

print("✅ Schema created successfully!")

# Step 2: Load data
backup_file = "backup_sqlite.json"
if not os.path.exists(backup_file):
    print(f"\n❌ Backup file not found: {backup_file}")
    print("   Please run backup_sqlite_only.py first")
    exit(1)

print(f"\n📥 Step 2: Loading data from {backup_file}...")
print("   This may take a minute...")

result = subprocess.run(
    ["python", "manage.py", "loaddata", backup_file],
    capture_output=True,
    text=True
)

if result.returncode != 0:
    print(f"❌ Data load failed: {result.stderr}")
    exit(1)

print("✅ Data loaded successfully!")

# Step 3: Verify data
print("\n🔍 Step 3: Verifying data...")
tweet_count = Tweet.objects.count()
news_count = NewsArticle.objects.count()

print(f"\n📊 Migration Results:")
print(f"   Tweets: {tweet_count}")
print(f"   News Articles: {news_count}")

if tweet_count > 0 and news_count > 0:
    print("\n✅ MIGRATION COMPLETE!")
    print("\n🎉 Your Django app is now using Supabase PostgreSQL!")
    print("\n📋 Next steps:")
    print("   1. Start server: conda run -n social_env python manage.py runserver")
    print("   2. Visit: http://127.0.0.1:8000/dashboard/realtime/")
    print("   3. All 7 KPIs should work with Supabase data!")
else:
    print("\n⚠️  Warning: Data counts seem low")
    print("   Please check for errors above")
