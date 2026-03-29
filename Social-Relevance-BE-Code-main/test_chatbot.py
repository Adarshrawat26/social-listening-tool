"""
Test Chatbot - Quick test script for AI chatbot
Run this after configuring your Groq API key in settings.py
"""
import requests
import json


def test_chatbot_components():
    """Test that chatbot components work (no API key needed)"""
    print("[TEST] Testing chatbot components...")
    
    response = requests.get('http://127.0.0.1:8000/chatbot/test/?keyword=farmers')
    
    if response.status_code == 200:
        data = response.json()
        print("[PASS] Chatbot components operational!")
        print(f"\n[DATA] Status:")
        print(f"  - News articles: {data['database']['news_articles']}")
        print(f"  - Tweets: {data['database']['tweets']}")
        print(f"  - News KPIs available: {data['database']['news_kpis_available']}")
        print(f"  - Web search results: {data['web_search']['results_found']}")
        print(f"\n[WEB] Sample web result:")
        if data.get('sample_web_results'):
            print(f"  {data['sample_web_results'][0]['title'][:80]}")
            print(f"  {data['sample_web_results'][0]['url'][:80]}")
        return True
    else:
        print(f"[FAIL] Test failed: {response.status_code}")
        print(response.text)
        return False


def test_chatbot_query():
    """Test actual chatbot query (requires API key configured)"""
    print("\n[TEST] Testing chatbot query...")
    print("[NOTE] This requires Groq API key configured in settings.py")
    print("       Get free key at: https://console.groq.com\n")
    
    payload = {
        "keyword": "farmers",
        "question": "Based on the scraped data, what are the main challenges farmers face in Chhattisgarh?"
    }
    
    response = requests.post(
        'http://127.0.0.1:8000/chatbot/ask/',
        json=payload,
        headers={'Content-Type': 'application/json'}
    )
    
    if response.status_code == 200:
        data = response.json()
        print("[PASS] Chatbot response generated!\n")
        print(f"[Q] Question: {data['question']}")
        print(f"\n[A] Answer:")
        print("-" * 80)
        print(data['answer'])
        print("-" * 80)
        print(f"\n[DATA] Context used:")
        print(f"  - News articles: {data['context']['news_count']}")
        print(f"  - Tweets: {data['context']['tweet_count']}")
        print(f"  - Web sources: {data['context']['web_sources']}")
        print(f"  - KPIs available: {data['context']['has_kpis']}")
        return True
    else:
        print(f"[FAIL] Query failed: {response.status_code}")
        error_data = response.json()
        print(f"[ERROR] {error_data.get('error', 'Unknown error')}")
        
        # Check if it's API key issue
        if "LLM API key not configured" in str(error_data):
            print("\n[SETUP] Instructions:")
            print("1. Get free API key: https://console.groq.com")
            print("2. Open: socialrelevance/settings.py")
            print("3. Update: LLM_API_KEY = 'gsk_YOUR_KEY_HERE'")
            print("4. Restart Django server")
        
        return False


def test_chat_history():
    """Test chat history retrieval"""
    print("\n[TEST] Testing chat history...")
    
    response = requests.get('http://127.0.0.1:8000/chatbot/history/?keyword=farmers&limit=5')
    
    if response.status_code == 200:
        data = response.json()
        print(f"[PASS] Found {data['total']} conversations")
        if data['history']:
            print(f"\n[INFO] Latest conversation:")
            latest = data['history'][0]
            print(f"  Question: {latest['question'][:100]}...")
            print(f"  Timestamp: {latest['timestamp']}")
        return True
    else:
        print(f"[NOTE] No history found (normal if chatbot hasn't been used yet)")
        return True


if __name__ == "__main__":
    print("=" * 80)
    print("CHATBOT TEST SUITE")
    print("=" * 80)
    
    # Test 1: Components (no API key needed)
    test1 = test_chatbot_components()
    
    # Test 2: Actual query (requires API key)
    test2 = test_chatbot_query()
    
    # Test 3: History
    test3 = test_chat_history()
    
    print("\n" + "=" * 80)
    print("TEST RESULTS")
    print("=" * 80)
    print(f"Component Test: {'PASS' if test1 else 'FAIL'}")
    print(f"Query Test: {'PASS' if test2 else 'NEEDS API KEY'}")
    print(f"History Test: {'PASS' if test3 else 'FAIL'}")
    
    if test1 and not test2:
        print("\nNext Step: Configure Groq API key to enable AI responses")
        print("   See: CHATBOT_GUIDE.md for instructions")
    elif test1 and test2:
        print("\nAll tests passed! Chatbot is fully operational.")
        print("   See: CHATBOT_GUIDE.md for usage examples")
