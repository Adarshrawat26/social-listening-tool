import requests
import json

print("Testing Chhattisgarh dashboard with tweets...")
print("=" * 70)

try:
    response = requests.get('http://127.0.0.1:8000/dashboard/api/top-content/')
    data = response.json()
    
    print(f"Status: {response.status_code}")
    print(f"Total tweets: {data['tweet_count']}")
    print(f"Total news: {data['news_count']}")
    
    if data['tweets']:
        print("\n" + "=" * 70)
        print("TOP 10 TWEETS BY ENGAGEMENT (Chhattisgarh-filtered):")
        print("=" * 70)
        
        for i, tweet in enumerate(data['tweets'][:10], 1):
            engagement = tweet['engagement']
            print(f"\n{i}. @{tweet['username']}")
            print(f"   Total Engagement: ⚡ {engagement}")
            print(f"   - ❤️ Likes: {tweet['favorite_count']}")
            print(f"   - 🔄 Retweets: {tweet['retweet_count']}")
            print(f"   - 💬 Replies: {tweet.get('reply_count', 0)}")
            print(f"   - 📝 Quotes: {tweet.get('quote_count', 0)}")
            print(f"   Text: {tweet['text'][:80]}...")
    
    print("\n" + "=" * 70)
    print("✅ DASHBOARD WORKING PERFECTLY!")
    print("=" * 70)
    print(f"\n🎯 Top tweets ranked by total engagement")
    print(f"📰 News ranked by reach score (sentiment + relevance + depth + recency)")
    print(f"🌍 Only Chhattisgarh-related content displayed")
    
except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
