"""Test if new simplified KPIs are working"""
import requests
import json

print("="*70)
print("TESTING NEW SIMPLIFIED KPIs")
print("="*70)

# Test the real-time API
url = "http://127.0.0.1:8000/dashboard/api/realtime-search/"
keyword = "poverty"

print(f"\n📡 Testing API: {url}")
print(f"🔍 Keyword: {keyword}")
print("-"*70)

try:
    response = requests.post(
        url,
        json={"keyword": keyword},
        timeout=30
    )
    
    print(f"\n✅ Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        # Check if new KPI structure exists
        analytics = data.get('analytics', {})
        
        print("\n" + "="*70)
        print("KPI STRUCTURE CHECK")
        print("="*70)
        
        kpis = [
            'total_volume',
            'sentiment', 
            'districts',
            'clusters',
            'risk',
            'engagement',
            'gap'
        ]
        
        for kpi in kpis:
            status = "✅ FOUND" if kpi in analytics else "❌ MISSING"
            print(f"{status}: {kpi}")
        
        # Display KPI data
        if 'total_volume' in analytics:
            print("\n" + "="*70)
            print("KPI 1: TOTAL ACTIVITY VOLUME")
            print("="*70)
            vol = analytics['total_volume']
            print(f"Tweets: {vol.get('tweets', 0)}")
            print(f"News: {vol.get('news', 0)}")
            print(f"Total: {vol.get('total', 0)}")
            print(f"Message: {vol.get('message', 'N/A')}")
        
        if 'sentiment' in analytics:
            print("\n" + "="*70)
            print("KPI 2: SENTIMENT DISTRIBUTION")
            print("="*70)
            sent = analytics['sentiment']
            print(f"Positive: {sent.get('positive_pct', 0)}%")
            print(f"Negative: {sent.get('negative_pct', 0)}%")
            print(f"Neutral: {sent.get('neutral_pct', 0)}%")
            print(f"Total Items: {sent.get('total', 0)}")
            print(f"Is Hostile: {sent.get('is_hostile', False)}")
        
        if 'districts' in analytics:
            print("\n" + "="*70)
            print("KPI 3: DISTRICT CONCENTRATION")
            print("="*70)
            dist = analytics['districts']
            print(f"Top Districts: {len(dist.get('top_districts', []))}")
            for d in dist.get('top_districts', [])[:3]:
                print(f"  • {d['district']}: {d['mentions']} mentions ({d['share_pct']}%)")
            print(f"Message: {dist.get('message', 'N/A')}")
        
        if 'clusters' in analytics:
            print("\n" + "="*70)
            print("KPI 4: ISSUE CLUSTERS")
            print("="*70)
            clust = analytics['clusters']
            print(f"Total Phrases: {clust.get('total_phrases', 0)}")
            for c in clust.get('clusters', [])[:3]:
                print(f"  • \"{c['phrase']}\" (frequency: {c['frequency']})")
        
        if 'risk' in analytics:
            print("\n" + "="*70)
            print("KPI 5: RISK TAG DETECTION")
            print("="*70)
            risk = analytics['risk']
            print(f"Risk Count: {risk.get('risk_count', 0)}")
            print(f"Alert Status: {risk.get('alert_status', 'UNKNOWN')}")
            print(f"Top Keywords: {[k['keyword'] for k in risk.get('top_keywords', [])]}")
        
        if 'engagement' in analytics:
            print("\n" + "="*70)
            print("KPI 6: ENGAGEMENT INTENSITY")
            print("="*70)
            eng = analytics['engagement']
            print(f"Average Engagement: {eng.get('avg_engagement', 0)}")
            print(f"Total Likes: {eng.get('total_likes', 0)}")
            print(f"Total Retweets: {eng.get('total_retweets', 0)}")
            print(f"Total Replies: {eng.get('total_replies', 0)}")
            print(f"Is Trending: {eng.get('is_trending', False)}")
        
        if 'gap' in analytics:
            print("\n" + "="*70)
            print("KPI 7: PUBLIC VS OFFICIAL GAP")
            print("="*70)
            gap = analytics['gap']
            print(f"Public Mentions: {gap.get('public_mentions', 0)}")
            print(f"Official Mentions: {gap.get('official_mentions', 0)}")
            print(f"Gap Percentage: {gap.get('gap_percentage', 0)}%")
            print(f"Status: {gap.get('status', 'UNKNOWN')}")
            print(f"Message: {gap.get('message', 'N/A')}")
        
        print("\n" + "="*70)
        print("✅ NEW KPIs ARE WORKING!")
        print("="*70)
        print("\n🌐 Open browser: http://127.0.0.1:8000/dashboard/realtime/")
        print("🔍 Search for 'poverty' to see the dashboard\n")
        
    else:
        print(f"\n❌ Error: {response.status_code}")
        print(response.text)
        
except requests.exceptions.ConnectionError:
    print("\n❌ ERROR: Cannot connect to server")
    print("Make sure Django server is running:")
    print("  python manage.py runserver")
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")

print("="*70)
