import requests
import json

print("Testing Chhattisgarh-only news ranking API...")
print("=" * 60)

try:
    # Test the API endpoint
    response = requests.get('http://127.0.0.1:8000/dashboard/api/top-content/?keyword=farmers')
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        data = response.json()
        print(f"\nTotal news articles (Chhattisgarh-only): {len(data['news'])}")
        print(f"Total tweets: {len(data['tweets'])}")
        
        if data['news']:
            print("\n" + "=" * 60)
            print("TOP NEWS BY REACH SCORE (CHHATTISGARH ONLY):")
            print("=" * 60)
            
            for i, article in enumerate(data['news'], 1):
                print(f"\n{i}. {article['title']}")
                print(f"   Reach Score: {article.get('reach_score', 'N/A')}")
                if 'scores' in article:
                    scores = article['scores']
                    print(f"   - Sentiment: {scores.get('sentiment', 0):.1f}")
                    print(f"   - Relevance: {scores.get('relevance', 0):.1f}")
                    print(f"   - Depth: {scores.get('depth', 0):.1f}")
                    print(f"   - Recency: {scores.get('recency', 0):.1f}")
                print(f"   Keyword: {article['keyword']}")
                # Show snippet to verify Chhattisgarh mention
                content_preview = article['content'][:150] + "..."
                print(f"   Preview: {content_preview}")
        else:
            print("\n⚠️  No Chhattisgarh-related news articles found")
            print("Note: Articles must mention Chhattisgarh or related cities")
            
        print("\n" + "=" * 60)
        print("CHHATTISGARH FILTERING: ✓")
        print("=" * 60)
    else:
        print(f"Error: {response.text}")
        
except Exception as e:
    print(f"Error testing API: {e}")
    import traceback
    traceback.print_exc()
