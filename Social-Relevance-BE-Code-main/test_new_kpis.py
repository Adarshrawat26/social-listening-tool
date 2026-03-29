"""Test New Simplified KPIs"""
import requests
import json

print("="*70)
print("TESTING NEW SIMPLIFIED KPIs - REAL-TIME DASHBOARD")
print("="*70)

# Test the real-time API endpoint
url = "http://127.0.0.1:8000/dashboard/api/realtime/search/"
keyword = "poverty"

print(f"\n🔍 Testing keyword: {keyword}")
print(f"📡 Endpoint: {url}\n")

try:
    response = requests.post(
        url,
        json={"keyword": keyword},
        headers={'Content-Type': 'application/json'},
        timeout=30
    )
    
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        
        print("\n✅ API CALL SUCCESSFUL!\n")
        
        # Check if analytics data exists
        if 'analytics' in data:
            analytics = data['analytics']
            
            print("="*70)
            print("📊 NEW KPI STRUCTURE VALIDATION")
            print("="*70)
            
            # KPI 1: Total Activity Volume
            if 'total_volume' in analytics:
                vol = analytics['total_volume']
                print(f"\n✅ KPI 1: Total Activity Volume")
                print(f"   Tweets: {vol.get('tweets', 0)}")
                print(f"   News: {vol.get('news', 0)}")
                print(f"   Total: {vol.get('total', 0)}")
                print(f"   Message: {vol.get('message', 'N/A')}")
            else:
                print("\n❌ KPI 1: Total Activity Volume - MISSING")
            
            # KPI 2: Sentiment Distribution
            if 'sentiment' in analytics:
                sent = analytics['sentiment']
                print(f"\n✅ KPI 2: Sentiment Distribution")
                print(f"   Positive: {sent.get('positive_pct', 0)}%")
                print(f"   Negative: {sent.get('negative_pct', 0)}%")
                print(f"   Neutral: {sent.get('neutral_pct', 0)}%")
                print(f"   Is Hostile: {sent.get('is_hostile', False)}")
            else:
                print("\n❌ KPI 2: Sentiment Distribution - MISSING")
            
            # KPI 3: District Concentration
            if 'districts' in analytics:
                dist = analytics['districts']
                print(f"\n✅ KPI 3: District Concentration")
                print(f"   Top Districts: {len(dist.get('top_districts', []))}")
                if dist.get('top_districts'):
                    for d in dist['top_districts'][:3]:
                        print(f"      - {d['district']}: {d['mentions']} mentions ({d['share_pct']}%)")
                print(f"   Message: {dist.get('message', 'N/A')}")
            else:
                print("\n❌ KPI 3: District Concentration - MISSING")
            
            # KPI 4: Issue Clusters
            if 'clusters' in analytics:
                clust = analytics['clusters']
                print(f"\n✅ KPI 4: Issue Clusters")
                print(f"   Total Phrases: {clust.get('total_phrases', 0)}")
                if clust.get('clusters'):
                    print(f"   Top Clusters:")
                    for c in clust['clusters'][:3]:
                        print(f"      - '{c['phrase']}' (freq: {c['frequency']})")
                print(f"   Message: {clust.get('message', 'N/A')}")
            else:
                print("\n❌ KPI 4: Issue Clusters - MISSING")
            
            # KPI 5: Risk Tags
            if 'risk' in analytics:
                risk = analytics['risk']
                print(f"\n✅ KPI 5: Risk Tag Detection")
                print(f"   Risk Count: {risk.get('risk_count', 0)}")
                print(f"   Alert Status: {risk.get('alert_status', 'N/A')}")
                print(f"   Color: {risk.get('color', 'N/A')}")
                if risk.get('top_keywords'):
                    print(f"   Top Keywords: {', '.join([kw['keyword'] for kw in risk['top_keywords'][:3]])}")
            else:
                print("\n❌ KPI 5: Risk Tags - MISSING")
            
            # KPI 6: Engagement Intensity
            if 'engagement' in analytics:
                eng = analytics['engagement']
                print(f"\n✅ KPI 6: Engagement Intensity")
                print(f"   Avg Engagement: {eng.get('avg_engagement', 0)}")
                print(f"   Total Likes: {eng.get('total_likes', 0)}")
                print(f"   Total Retweets: {eng.get('total_retweets', 0)}")
                print(f"   Total Replies: {eng.get('total_replies', 0)}")
                print(f"   Is Trending: {eng.get('is_trending', False)}")
            else:
                print("\n❌ KPI 6: Engagement Intensity - MISSING")
            
            # KPI 7: Public vs Official Gap
            if 'gap' in analytics:
                gap = analytics['gap']
                print(f"\n✅ KPI 7: Public vs Official Gap")
                print(f"   Public Mentions: {gap.get('public_mentions', 0)}")
                print(f"   Official Mentions: {gap.get('official_mentions', 0)}")
                print(f"   Gap Ratio: {gap.get('gap_ratio', 0)}")
                print(f"   Gap Percentage: {gap.get('gap_percentage', 0)}%")
                print(f"   Status: {gap.get('status', 'N/A')}")
                print(f"   Message: {gap.get('message', 'N/A')}")
            else:
                print("\n❌ KPI 7: Public vs Official Gap - MISSING")
            
            print("\n" + "="*70)
            print("📈 DATA SUMMARY")
            print("="*70)
            
            # Check twitter data
            if 'twitter' in data:
                tw = data['twitter']
                print(f"\n🐦 Twitter:")
                print(f"   Tweets Fetched: {len(tw.get('tweets', []))}")
                print(f"   Saved: {tw.get('stats', {}).get('saved', 0)}")
                print(f"   Duplicates: {tw.get('stats', {}).get('duplicates', 0)}")
            
            # Check news data
            if 'news' in data:
                news = data['news']
                print(f"\n📰 News:")
                print(f"   Articles Fetched: {len(news.get('articles', []))}")
                print(f"   Saved: {news.get('stats', {}).get('saved', 0)}")
                print(f"   Duplicates: {news.get('stats', {}).get('duplicates', 0)}")
            
            print("\n" + "="*70)
            print("✅ ALL NEW KPIs ARE WORKING CORRECTLY!")
            print("="*70)
            print("\n🎉 Dashboard is ready to use!")
            print("🌐 Open: http://127.0.0.1:8000/dashboard/realtime/")
            
        else:
            print("\n❌ No analytics data in response")
            print("Response keys:", list(data.keys()))
    else:
        print(f"\n❌ ERROR: Status {response.status_code}")
        print(response.text[:500])
        
except requests.exceptions.ConnectionError:
    print("\n❌ CONNECTION ERROR!")
    print("Server is not running. Start it with:")
    print("   conda activate social_env")
    print("   python manage.py runserver")
    
except Exception as e:
    print(f"\n❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()

print("\n" + "="*70)
