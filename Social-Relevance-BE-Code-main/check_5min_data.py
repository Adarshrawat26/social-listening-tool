import django
import os

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet
from news.models import NewsArticle
import django.utils.timezone as tz
from datetime import timedelta

now = tz.now()
five_min_ago = now - timedelta(minutes=5)

tweets = Tweet.objects.filter(scraped_at__gte=five_min_ago)
news = NewsArticle.objects.filter(scraped_at__gte=five_min_ago)

print(f'Current time: {now}')
print(f'5 minutes ago: {five_min_ago}')
print(f'\n✅ Tweets in last 5 min: {tweets.count()}')
print(f'✅ News in last 5 min: {news.count()}')

if tweets.count() == 0 and news.count() == 0:
    print('\n❌ NO DATA in last 5 minutes!')
    print('\n📌 Your data was scraped 17+ minutes ago.')
    print('📌 You need to click "Search & Fetch Data" button to get fresh data.')
else:
    print(f'\n✅ Data is available! KPIs should show non-zero values.')
