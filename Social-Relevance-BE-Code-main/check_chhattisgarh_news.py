"""
Quick script to check current news articles in database
and show which ones would pass Chhattisgarh filter
"""
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.models import NewsArticle

print("=" * 70)
print("CHECKING DATABASE FOR CHHATTISGARH NEWS")
print("=" * 70)

# Get all news articles
all_articles = NewsArticle.objects.all()
print(f"\nTotal articles in database: {all_articles.count()}")

# Chhattisgarh keywords
chhattisgarh_keywords = [
    'chhattisgarh', 'chattisgarh', 'chhatisgarh',
    'raipur', 'bhilai', 'durg', 'bilaspur', 'korba',
    'raigarh', 'rajnandgaon', 'jagdalpur', 'bastar',
    'c.g.', 'c.g', 'cg state'
]

# Check each article
chhattisgarh_articles = []
other_articles = []

for article in all_articles:
    text = f"{article.title} {article.content}".lower()
    is_chhattisgarh = any(keyword in text for keyword in chhattisgarh_keywords)
    
    if is_chhattisgarh:
        chhattisgarh_articles.append(article)
    else:
        other_articles.append(article)

print(f"\n✓ Chhattisgarh-related articles: {len(chhattisgarh_articles)}")
print(f"✗ Non-Chhattisgarh articles: {len(other_articles)}")

if chhattisgarh_articles:
    print("\n" + "=" * 70)
    print("CHHATTISGARH ARTICLES:")
    print("=" * 70)
    for i, article in enumerate(chhattisgarh_articles, 1):
        print(f"\n{i}. {article.title}")
        print(f"   Keyword: {article.keyword}")
        print(f"   Preview: {article.content[:100]}...")

if other_articles:
    print("\n" + "=" * 70)
    print("NON-CHHATTISGARH ARTICLES (FILTERED OUT):")
    print("=" * 70)
    for i, article in enumerate(other_articles[:5], 1):
        print(f"\n{i}. {article.title}")
        print(f"   Keyword: {article.keyword}")
        print(f"   Preview: {article.content[:100]}...")

print("\n" + "=" * 70)
print("RECOMMENDATION:")
print("=" * 70)
if len(chhattisgarh_articles) == 0:
    print("➤ Scrape Chhattisgarh-specific keywords:")
    print("  - python manage.py runscript scrape --script-args Chhattisgarh")
    print("  - Or search: 'Chhattisgarh farmers', 'Raipur agriculture', etc.")
else:
    print(f"✓ Found {len(chhattisgarh_articles)} Chhattisgarh articles!")
    print("  Dashboard will display these ranked by reach score.")
