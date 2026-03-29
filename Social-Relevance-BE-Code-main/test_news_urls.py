"""Test script to check if news URLs are being extracted correctly"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.realtime_news_scraper import fetch_realtime_news

# Test with a keyword
keyword = "poverty"
print(f"\n{'='*60}")
print(f"Testing real-time news scraper with keyword: '{keyword}'")
print(f"{'='*60}\n")

result = fetch_realtime_news(keyword, max_results=5)

print(f"\n{'='*60}")
print(f"RESULTS:")
print(f"{'='*60}")
print(f"Success: {result.get('success')}")
print(f"Keyword: {result.get('keyword')}")
print(f"\nStats:")
print(f"  - Saved: {result['stats']['saved']}")
print(f"  - Duplicates: {result['stats']['duplicates']}")
print(f"  - Total: {result['stats']['total']}")

print(f"\n{'='*60}")
print(f"ARTICLES ({len(result['articles'])} total):")
print(f"{'='*60}\n")

for i, article in enumerate(result['articles'], 1):
    print(f"Article #{i}:")
    print(f"  Title: {article.get('title', 'N/A')[:60]}")
    print(f"  URL: {article.get('url', 'N/A')}")
    print(f"  Source: {article.get('source', 'N/A')}")
    print(f"  Has valid URL: {bool(article.get('url', '').startswith('http'))}")
    print()
