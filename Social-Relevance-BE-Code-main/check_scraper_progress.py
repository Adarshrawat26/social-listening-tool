import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from news.models import NewsArticle

total = NewsArticle.objects.count()
print(f"\n{'='*60}")
print(f"📊 TOTAL ARTICLES IN DATABASE: {total}")
print(f"{'='*60}")

# Get latest 5 articles
latest = NewsArticle.objects.order_by('-scraped_at')[:5]
print(f"\n📰 Latest 5 articles added:")
for idx, article in enumerate(latest, 1):
    print(f"  {idx}. {article.title[:70]}")
    print(f"     Keyword: {article.keyword}")
    print(f"     Time: {article.scraped_at.strftime('%H:%M:%S')}")
    print()

# Count by keyword
from django.db.models import Count
keyword_counts = NewsArticle.objects.values('keyword').annotate(count=Count('keyword')).order_by('-count')[:10]
print(f"📈 Top keywords by article count:")
for item in keyword_counts:
    print(f"  • {item['keyword']}: {item['count']} articles")
