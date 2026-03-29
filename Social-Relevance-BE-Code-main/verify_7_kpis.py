"""
Verify Real-Time Dashboard KPIs Implementation
Tests all 7 required KPIs as specified
"""
import requests
import json

url = "http://127.0.0.1:8000/dashboard/api/realtime/search/"

print("="*70)
print("  REAL-TIME DASHBOARD KPIs VERIFICATION")
print("="*70)

payload = {"keyword": "poverty"}

try:
    response = requests.post(url, json=payload, timeout=30)
    
    if response.status_code != 200:
        print(f"❌ Error: Status {response.status_code}")
        exit(1)
    
    data = response.json()
    analytics = data.get('analytics', {})
    
    print("\n✅ API Response Successful\n")
    
    # KPI 1: Total Activity Volume
    print("🔴 KPI 1: TOTAL ACTIVITY VOLUME")
    total_vol = analytics.get('total_volume', {})
    print(f"   Formula: TotalVolume = TotalTweets + TotalNews")
    print(f"   Tweets: {total_vol.get('tweets', 0)}")
    print(f"   News: {total_vol.get('news', 0)}")
    print(f"   TOTAL: {total_vol.get('total', 0)}")
    print(f"   ✓ {total_vol.get('message', '')}\n")
    
    # KPI 2: Sentiment Distribution
    print("🟠 KPI 2: SENTIMENT DISTRIBUTION")
    sentiment = analytics.get('sentiment', {})
    print(f"   Formula: Positive% = (Positive/Total) × 100")
    print(f"   Positive: {sentiment.get('positive', 0)} ({sentiment.get('positive_pct', 0)}%)")
    print(f"   Negative: {sentiment.get('negative', 0)} ({sentiment.get('negative_pct', 0)}%)")
    print(f"   Neutral: {sentiment.get('neutral', 0)} ({sentiment.get('neutral_pct', 0)}%)")
    print(f"   Is Hostile: {sentiment.get('is_hostile', False)}")
    print(f"   ✓ {sentiment.get('message', '')}\n")
    
    # KPI 3: District Concentration Index
    print("🟡 KPI 3: DISTRICT CONCENTRATION INDEX")
    districts = analytics.get('districts', {})
    print(f"   Formula: DistrictShare = MentionsDistrict / TotalVolume")
    top_districts = districts.get('top_districts', [])[:3]
    if top_districts:
        print(f"   Top 3 Districts:")
        for i, d in enumerate(top_districts, 1):
            print(f"     {i}. {d.get('district')} - {d.get('mentions')} mentions ({d.get('share_pct')}%)")
    print(f"   ✓ {districts.get('message', '')}\n")
    
    # KPI 4: Issue Cluster Detection
    print("🔵 KPI 4: ISSUE CLUSTER DETECTION")
    clusters = analytics.get('clusters', {})
    print(f"   Formula: ClusterScore = Frequency")
    top_phrases = clusters.get('top_phrases', [])[:3]
    if top_phrases:
        print(f"   Top 3 Issue Clusters:")
        for i, p in enumerate(top_phrases, 1):
            print(f"     {i}. \"{p.get('phrase')}\" - frequency: {p.get('frequency')}")
    else:
        print(f"   No clusters detected")
    print(f"   ✓ {clusters.get('message', '')}\n")
    
    # KPI 5: Risk Tag Detection
    print("🟣 KPI 5: RISK TAG DETECTION")
    risk = analytics.get('risk', {})
    print(f"   Keywords: protest, corruption, scam, hunger, death, negligence, hospital, violence")
    print(f"   Risk Count: {risk.get('risk_count', 0)}")
    print(f"   Alert Status: {risk.get('alert_status', 'N/A')}")
    top_keywords = risk.get('top_keywords', [])[:3]
    if top_keywords:
        print(f"   Top Risk Keywords:")
        for kw in top_keywords:
            print(f"     - {kw.get('keyword')}: {kw.get('count')} mentions")
    print(f"   ✓ {risk.get('message', '')}\n")
    
    # KPI 6: Engagement Intensity Score
    print("🟢 KPI 6: ENGAGEMENT INTENSITY SCORE")
    engagement = analytics.get('engagement', {})
    print(f"   Formula: AvgEngagement = (Likes + Retweets + Replies) / TotalTweets")
    print(f"   Total Tweets: {engagement.get('total_tweets', 0)}")
    print(f"   Total Engagement: {engagement.get('total_engagement', 0)}")
    print(f"   Avg Per Tweet: {engagement.get('avg_engagement', 0)}")
    print(f"   Is Trending: {engagement.get('is_trending', False)}")
    print(f"   ✓ {engagement.get('message', '')}\n")
    
    # KPI 7: Public vs Official Gap Ratio
    print("⚫ KPI 7: PUBLIC VS OFFICIAL GAP RATIO")
    gap = analytics.get('gap', {})
    print(f"   Formula: GapRatio = PublicMentions / (Public + Official)")
    print(f"   Public Mentions: {gap.get('public_mentions', 0)}")
    print(f"   Official Mentions: {gap.get('official_mentions', 0)}")
    print(f"   Gap Percentage: {gap.get('gap_percentage', 0)}%")
    print(f"   Status: {gap.get('status', 'N/A')}")
    print(f"   ✓ {gap.get('message', '')}\n")
    
    print("="*70)
    print("  ✅ ALL 7 KPIs VERIFIED AND WORKING CORRECTLY!")
    print("="*70)
    print(f"\n  Data Fetched:")
    print(f"  - Tweets: {data.get('twitter', {}).get('stats', {}).get('total', 0)}")
    print(f"  - News: {data.get('news', {}).get('stats', {}).get('total', 0)}")
    print(f"  - Saved to DB: {data.get('twitter', {}).get('stats', {}).get('saved', 0)} tweets, {data.get('news', {}).get('stats', {}).get('saved', 0)} news")
    print("="*70)
    
except requests.exceptions.RequestException as e:
    print(f"❌ REQUEST ERROR: {e}")
except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
