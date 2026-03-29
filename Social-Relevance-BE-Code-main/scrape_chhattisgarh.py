"""
Quick scraper for Chhattisgarh-specific news
Uses the existing news scraper with Chhattisgarh keywords
"""
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.google_news_selenium_scraper import scrape_google_news
from news.models import NewsArticle
from datetime import datetime
import json

print("=" * 70)
print("SCRAPING CHHATTISGARH-SPECIFIC NEWS")
print("=" * 70)

# Keywords specific to Chhattisgarh
chhattisgarh_keywords = [
    'Chhattisgarh farmers',
    'Raipur agriculture', 
    'Bastar news',
    'Chhattisgarh development',
    'Chhattisgarh government'
]

print(f"\nScraping {len(chhattisgarh_keywords)} Chhattisgarh-specific keywords...")

total_scraped = 0
total_saved = 0

for keyword in chhattisgarh_keywords:
    print(f"\n📰 Keyword: {keyword}")
    try:
        # Check how many articles exist for this keyword
        existing = NewsArticle.objects.filter(keyword=keyword).count()
        print(f"   Existing articles: {existing}")
        
        # Scrape new articles
        articles = scrape_google_news(query=keyword, max_articles=5)
        total_scraped += len(articles)
        print(f"   Fetched: {len(articles)} articles")
        
        # Save to database
        saved_count = 0
        for article in articles:
            try:
                obj, created = NewsArticle.objects.update_or_create(
                    url=article['url'],
                    defaults={
                        'keyword': keyword,
                        'title': article.get('title', ''),
                        'content': article.get('content', ''),
                        'authors': json.dumps(article.get('authors', [])),
                        'publish_date': article.get('publish_date'),
                        'scraped_at': datetime.now()
                    }
                )
                if created:
                    saved_count += 1
            except Exception as e:
                print(f"   ⚠ Error saving article: {str(e)[:50]}")
        
        total_saved += saved_count
        print(f"   ✓ Saved: {saved_count} new articles")
        
    except Exception as e:
        print(f"   ✗ Error: {str(e)[:100]}")

print("\n" + "=" * 70)
print(f"SCRAPING COMPLETE")
print("=" * 70)
print(f"Total articles fetched: {total_scraped}")
print(f"Total new articles saved: {total_saved}")

# Show final count
all_articles = NewsArticle.objects.all().count()
cg_articles = NewsArticle.objects.filter(keyword__icontains='Chhattisgarh').count() + \
              NewsArticle.objects.filter(keyword__icontains='Raipur').count() + \
              NewsArticle.objects.filter(keyword__icontains='Bastar').count()
              
print(f"\nTotal articles in database: {all_articles}")
print(f"Chhattisgarh-related keywords: {cg_articles}")

print("\n✅ NEXT STEPS:")
print("  1. Run: python test_ranking.py")
print("  2. Visit: http://127.0.0.1:8000/")
print("  3. Search for: Chhattisgarh farmers")
print("\n✓ Dashboard will now show Chhattisgarh-only news ranked by reach score!")
