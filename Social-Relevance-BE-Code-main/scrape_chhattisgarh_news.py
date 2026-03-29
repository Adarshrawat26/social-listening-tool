"""
Script to scrape Google News for Chhattisgarh-related keywords
and populate the database with news articles
"""

import os
import django
import json
from datetime import datetime
from dateutil import parser as date_parser

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.models import NewsArticle
from news.google_news_selenium_scraper import GoogleNewsSeleniumScraper


# 30 Keywords for Chhattisgarh News
KEYWORDS = [
    # Core Governance & Politics
    "Chhattisgarh government",
    "Chhattisgarh CM",
    "Chhattisgarh cabinet decision",
    "Chhattisgarh assembly session",
    "district collector Chhattisgarh",
    "administration order Chhattisgarh",
    
    # Crime & Law and Order
    "murder in Chhattisgarh",
    "rape case Chhattisgarh",
    "crime news Chhattisgarh",
    "Naxal attack Chhattisgarh",
    "Maoist encounter Bastar",
    "police action Chhattisgarh",
    
    # Corruption & Scams
    "corruption Chhattisgarh",
    "ration scam Chhattisgarh",
    "tender scam Chhattisgarh",
    "irregularities in scheme Chhattisgarh",
    
    # Farmers & Agriculture
    "farmer protest Chhattisgarh",
    "paddy procurement Chhattisgarh",
    "MSP Chhattisgarh",
    "crop damage Chhattisgarh",
    "mandi issue Chhattisgarh",
    
    # Welfare & Public Services
    "ration distribution Chhattisgarh",
    "PM Awas Yojana Chhattisgarh",
    "Anganwadi Chhattisgarh",
    "pension scheme Chhattisgarh",
    
    # Infrastructure & Development
    "road accident Chhattisgarh",
    "bridge collapse Chhattisgarh",
    "electricity supply issue Chhattisgarh",
    
    # Tribal & Land Issues
    "tribal protest Chhattisgarh",
    "forest rights Chhattisgarh",
]


def save_articles_to_db(articles, keyword):
    """
    Save scraped articles to the database
    
    Args:
        articles (list): List of article dictionaries
        keyword (str): Search keyword used
        
    Returns:
        dict: Statistics (saved, duplicates, errors)
    """
    stats = {
        'saved': 0,
        'duplicates': 0,
        'errors': 0
    }
    
    for article_data in articles:
        try:
            # Convert authors list to JSON string
            authors_str = json.dumps(article_data.get('authors', []))
            
            # Parse publish date
            publish_date = None
            if article_data.get('publish_date'):
                try:
                    publish_date = date_parser.parse(article_data['publish_date'])
                except:
                    pass
            
            # Try to create the article (will fail if URL exists)
            article, created = NewsArticle.objects.get_or_create(
                url=article_data['url'],
                defaults={
                    'keyword': keyword,
                    'title': article_data['title'][:500],
                    'content': article_data['content'],
                    'authors': authors_str,
                    'publish_date': publish_date,
                }
            )
            
            if created:
                stats['saved'] += 1
                print(f"✅ Saved: {article.title[:60]}")
            else:
                stats['duplicates'] += 1
                print(f"⚠️ Duplicate: {article.title[:60]}")
                
        except Exception as e:
            stats['errors'] += 1
            print(f"❌ Error saving article: {str(e)[:100]}")
    
    return stats


def main():
    """Main scraping function"""
    print("=" * 80)
    print("🔍 CHHATTISGARH NEWS SCRAPER")
    print("=" * 80)
    print(f"📋 Total keywords to scrape: {len(KEYWORDS)}")
    print(f"⏰ Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 80)
    
    # Check existing articles
    existing_count = NewsArticle.objects.count()
    print(f"\n📊 Existing articles in database: {existing_count}")
    
    # Initialize scraper
    print("\n🚀 Initializing Google News scraper...")
    scraper = GoogleNewsSeleniumScraper(headless=True)
    scraper._setup_driver()
    
    # Track overall statistics
    total_stats = {
        'total_articles_scraped': 0,
        'total_saved': 0,
        'total_duplicates': 0,
        'total_errors': 0,
        'keywords_completed': 0
    }
    
    try:
        # Scrape each keyword
        for idx, keyword in enumerate(KEYWORDS, 1):
            print("\n" + "=" * 80)
            print(f"🔍 [{idx}/{len(KEYWORDS)}] Keyword: '{keyword}'")
            print("=" * 80)
            
            try:
                # Scrape articles for this keyword
                # max_scrolls=8 and max_articles=50 for faster scraping
                articles = scraper.scrape_query(
                    query=keyword,
                    max_scrolls=8,
                    max_articles=50
                )
                
                total_stats['total_articles_scraped'] += len(articles)
                print(f"\n📥 Scraped {len(articles)} articles for '{keyword}'")
                
                # Save to database
                if articles:
                    print(f"\n💾 Saving articles to database...")
                    stats = save_articles_to_db(articles, keyword)
                    
                    total_stats['total_saved'] += stats['saved']
                    total_stats['total_duplicates'] += stats['duplicates']
                    total_stats['total_errors'] += stats['errors']
                    
                    print(f"\n📊 Keyword Stats:")
                    print(f"   ✅ Saved: {stats['saved']}")
                    print(f"   ⚠️ Duplicates: {stats['duplicates']}")
                    print(f"   ❌ Errors: {stats['errors']}")
                else:
                    print(f"⚠️ No articles found for '{keyword}'")
                
                total_stats['keywords_completed'] += 1
                
            except Exception as e:
                print(f"❌ Error processing keyword '{keyword}': {str(e)[:200]}")
                total_stats['total_errors'] += 1
            
            # Small delay between keywords
            import time
            time.sleep(2)
    
    finally:
        # Close browser
        print("\n🔒 Closing browser...")
        scraper.close()
    
    # Final report
    print("\n" + "=" * 80)
    print("📊 FINAL REPORT")
    print("=" * 80)
    print(f"⏰ Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"✅ Keywords processed: {total_stats['keywords_completed']}/{len(KEYWORDS)}")
    print(f"📥 Total articles scraped: {total_stats['total_articles_scraped']}")
    print(f"💾 Articles saved to DB: {total_stats['total_saved']}")
    print(f"⚠️ Duplicates skipped: {total_stats['total_duplicates']}")
    print(f"❌ Errors encountered: {total_stats['total_errors']}")
    
    # Check new count
    new_count = NewsArticle.objects.count()
    print(f"\n📊 Database Statistics:")
    print(f"   Before: {existing_count} articles")
    print(f"   After: {new_count} articles")
    print(f"   Net increase: +{new_count - existing_count} articles")
    print("=" * 80)
    print("✅ SCRAPING COMPLETE!")
    print("=" * 80)


if __name__ == "__main__":
    main()
