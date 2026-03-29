"""
Quick test to check if analytics API is working
"""

import requests

url = 'http://127.0.0.1:8000/dashboard/api/analytics/'

print(f"Testing: {url}\n")

try:
    response = requests.get(url)
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        print("\n[TWITTER ANALYTICS]")
        twitter = data.get('twitter', {})
        print(f"  Word Cloud: {len(twitter.get('word_cloud', {}).get('words', []))} words")
        print(f"  Sentiment: {twitter.get('sentiment_distribution', {})}")
        
        print("\n[NEWS ANALYTICS]")
        news = data.get('news', {})
        print(f"  Word Cloud: {len(news.get('word_cloud', {}).get('words', []))} words")
        print(f"  Sentiment: {news.get('sentiment_distribution', {})}")
        
        print("\n[COMMON ANALYTICS]")
        common = data.get('common', {})
        print(f"  Sentiment Trends: {common.get('overall_sentiment', {})}")
        
        print("\n✅ API is working!")
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)
        
except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
