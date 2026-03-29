import os
os.environ['DEBUG'] = 'False'
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
import django
django.setup()
from twitter.models import Tweet
from news.models import NewsArticle
print(f"Tweets: {Tweet.objects.count()}")
print(f"News: {NewsArticle.objects.count()}")
