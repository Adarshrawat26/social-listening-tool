"""Test the realtime search API endpoint directly"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from django.test import RequestFactory
from dashboard.views import RealTimeSearchView
import json

# Create a test request
factory = RequestFactory()
request = factory.post(
    '/dashboard/api/realtime/search/',
    data=json.dumps({'keyword': 'poverty'}),
    content_type='application/json'
)

# Call the view
view = RealTimeSearchView.as_view()
response = view(request)

print("="*60)
print("REALTIME API TEST")
print("="*60)
print(f"Status: {response.status_code}")
print()

if response.status_code == 200:
    # For DRF Response objects, use .data instead of response.content
    data = response.data
    print("Response structure:")
    print(f"  - success: {data.get('success')}")
    print(f"  - keyword: {data.get('keyword')}")
    print()
    
    twitter = data.get('twitter', {})
    print("Twitter data:")
    print(f"  - success: {twitter.get('success')}")
    print(f"  - tweets count: {len(twitter.get('tweets', []))}")
    print(f"  - stats: {twitter.get('stats')}")
    print()
    
    if twitter.get('tweets'):
        print("First tweet:")
        tweet = twitter['tweets'][0]
        for key in ['tweet_id', 'username', 'text', 'created_at', 'retweet_count', 'favorite_count']:
            print(f"  - {key}: {tweet.get(key)}")
    else:
        print("NO TWEETS IN RESPONSE")
    
    print()
    news = data.get('news', {})
    print("News data:")
    print(f"  - success: {news.get('success')}")
    print(f"  - articles count: {len(news.get('articles', []))}")
    print(f"  - stats: {news.get('stats')}")
else:
    print(f"Error: {response.content}")

print()
print("="*60)
