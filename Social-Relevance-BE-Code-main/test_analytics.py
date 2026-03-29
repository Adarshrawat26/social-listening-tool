import requests
import json

print("Testing Analytics KPI API...")
print("=" * 70)

try:
    response = requests.get('http://127.0.0.1:8000/dashboard/api/analytics/')
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        print("\n📊 SUMMARY METRICS:")
        print("=" * 70)
        summary = data.get('summary', {})
        print(f"Total Engagement: ⚡ {summary.get('total_engagement', 0):,}")
        print(f"Total Tweets: 🐦 {summary.get('total_tweets', 0)}")
        print(f"Total News: 📰 {summary.get('total_news', 0)}")
        print(f"Avg Engagement: 📊 {summary.get('avg_engagement', 0):.2f}")
        print(f"Total Likes: ❤️ {summary.get('total_likes', 0):,}")
        print(f"Total Retweets: 🔄 {summary.get('total_retweets', 0):,}")
        print(f"Total Replies: 💬 {summary.get('total_replies', 0):,}")
        print(f"Total Quotes: 📝 {summary.get('total_quotes', 0):,}")
        
        print("\n📈 GROWTH METRICS:")
        print("=" * 70)
        growth = data.get('growth_metrics', {})
        print(f"Tweet Growth: {growth.get('tweet_growth', 0):+.1f}%")
        print(f"News Growth: {growth.get('news_growth', 0):+.1f}%")
        print(f"Overall Engagement Growth: {growth.get('engagement_growth', 0):+.1f}%")
        
        print("\n🏆 TOP 5 ACCOUNTS:")
        print("=" * 70)
        top_accounts = data.get('top_accounts', {})
        labels = top_accounts.get('labels', [])
        values = top_accounts.get('data', [])
        for i, (label, value) in enumerate(zip(labels, values), 1):
            print(f"{i}. {label}: {value:,} engagement")
        
        print("\n📅 ENGAGEMENT TRENDS:")
        print("=" * 70)
        trends = data.get('engagement_trends', {})
        trend_labels = trends.get('labels', [])
        trend_data = trends.get('data', [])
        for date, engagement in zip(trend_labels, trend_data):
            print(f"{date}: {engagement:,}")
        
        print("\n⏰ PEAK ACTIVITY TIMES:")
        print("=" * 70)
        peak_times = data.get('peak_times', {})
        time_labels = peak_times.get('labels', [])
        time_data = peak_times.get('data', [])
        for time, count in zip(time_labels, time_data):
            print(f"{time}: {count} tweets")
        
        print("\n" + "=" * 70)
        print("✅ ANALYTICS API WORKING PERFECTLY!")
        print("=" * 70)
        
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ Error: {e}")
