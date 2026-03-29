"""
Test Comprehensive Search Engine
"""

import requests
import json

def test_search(query, live=False):
    """Test the search endpoint"""
    url = f'http://127.0.0.1:8000/dashboard/api/search/?q={query}&live={str(live).lower()}'
    
    print(f"\n{'='*60}")
    print(f"TESTING SEARCH: {query}")
    print(f"Live Search: {live}")
    print(f"{'='*60}\n")
    
    try:
        response = requests.get(url)
        
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            
            print(f"\n[RESULTS SUMMARY]")
            print(f"Query: {data.get('query')}")
            print(f"Total Tweets: {data.get('total_tweets')}")
            print(f"Total News: {data.get('total_news')}")
            print(f"Database Tweets: {data.get('database_tweets')}")
            print(f"Database News: {data.get('database_news')}")
            print(f"Live Tweets: {data.get('live_tweets')}")
            print(f"Live News: {data.get('live_news')}")
            
            keywords = data.get('expanded_keywords', [])
            if keywords:
                print(f"\n[EXPANDED KEYWORDS]")
                print(f"{', '.join(keywords[:10])}")
            
            tweets = data.get('tweets', [])
            if tweets:
                print(f"\n[SAMPLE TWEETS] (showing first 3)")
                for i, tweet in enumerate(tweets[:3], 1):
                    print(f"\n{i}. @{tweet['username']} [{tweet.get('source', 'unknown')}]")
                    print(f"   {tweet['text'][:100]}...")
                    print(f"   ❤️{tweet.get('favorite_count', 0)} 🔄{tweet.get('retweet_count', 0)}")
            
            news = data.get('news', [])
            if news:
                print(f"\n[SAMPLE NEWS] (showing first 3)")
                for i, article in enumerate(news[:3], 1):
                    print(f"\n{i}. {article['title'][:80]} [{article.get('source', 'unknown')}]")
                    print(f"   {article['content'][:100]}...")
            
            print(f"\n✅ SEARCH TEST PASSED")
            
        else:
            print(f"❌ ERROR: {response.status_code}")
            print(response.text)
            
    except Exception as e:
        print(f"❌ ERROR: {e}")


if __name__ == "__main__":
    print("\n🔍 COMPREHENSIVE SEARCH ENGINE TEST")
    print("="*60)
    
    # Test 1: Database search for "poverty"
    test_search("poverty", live=False)
    
    # Test 2: Database search for "farmers"
    test_search("farmers", live=False)
    
    # Test 3: Database search for Twitter handle
    test_search("bhupeshbaghel", live=False)
    
    print("\n" + "="*60)
    print("⚠️  NOTE: Live search disabled for quick testing")
    print("To test live search: test_search('poverty', live=True)")
    print("="*60 + "\n")
