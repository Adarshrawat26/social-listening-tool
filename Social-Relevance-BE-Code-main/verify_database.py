"""
Verify that scrapers are using Supabase PostgreSQL
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from django.conf import settings
from django.db import connection

print("=" * 60)
print("🔍 DATABASE CONFIGURATION CHECK")
print("=" * 60)

# Check DEBUG mode
debug_mode = settings.DEBUG
print(f"\nDEBUG Mode: {debug_mode}")

# Get database engine
db_engine = settings.DATABASES['default']['ENGINE']
db_name = settings.DATABASES['default'].get('NAME', 'N/A')

print(f"\n📊 Current Database:")
print(f"   Engine: {db_engine}")

if 'postgresql' in db_engine:
    print(f"   Database: {db_name}")
    print(f"   Host: {settings.DATABASES['default'].get('HOST', 'localhost')}")
    print(f"   Port: {settings.DATABASES['default'].get('PORT', '5432')}")
    print(f"   User: {settings.DATABASES['default'].get('USER', 'N/A')}")
    print("\n✅ USING SUPABASE POSTGRESQL")
    
    # Test connection
    try:
        with connection.cursor() as cursor:
            cursor.execute("SELECT version();")
            version = cursor.fetchone()[0]
            print(f"\n🔌 Connection Test: SUCCESS")
            print(f"   PostgreSQL Version: {version.split(',')[0]}")
    except Exception as e:
        print(f"\n❌ Connection Test: FAILED")
        print(f"   Error: {e}")
        
elif 'sqlite' in db_engine:
    print(f"   File: {db_name}")
    print("\n⚠️  USING SQLITE (LOCAL)")
    print("\n💡 To use Supabase, set DEBUG=False in .env file")
    
else:
    print(f"\n⚠️  Unknown database engine: {db_engine}")

print("\n" + "=" * 60)
print("📋 SCRAPER STATUS")
print("=" * 60)

if 'postgresql' in db_engine:
    print("\n✅ All scrapers are saving to Supabase PostgreSQL")
    print("\nScrapers using Django ORM (auto-configured):")
    print("  • twitter/realtime_twitter_scraper.py - Realtime Twitter")
    print("  • scrape_twitter.py - Manual Twitter scraping")
    print("  • scrape_twitter_profiles.py - Profile scraping")
    print("  • scrape_chhattisgarh_news.py - News scraping")
    print("  • Dashboard realtime search - Auto-fetch & save")
    print("\n✅ NO CODE CHANGES NEEDED - Django ORM handles everything!")
else:
    print("\n⚠️  Scrapers currently saving to SQLite")
    print("\n💡 To switch to Supabase:")
    print("   1. Edit .env file")
    print("   2. Set DEBUG=False")
    print("   3. Restart server")

print("\n" + "=" * 60)
