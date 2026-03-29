"""Quick API Configuration Test"""
import os
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Get API key
api_key = os.getenv('TWITTER_API_KEY')

print("\n" + "="*60)
print("🔍 TWITTER API CONFIGURATION TEST")
print("="*60)

# Check if key loaded
if not api_key:
    print("❌ ERROR: API key not found in .env file")
    exit(1)

print(f"✅ API Key Loaded: {api_key[:15]}...{api_key[-10:]}")
print(f"✅ Key Length: {len(api_key)} characters")

# Test API connection
print("\n🔗 Testing API Connection...")
try:
    response = requests.get(
        'https://api.twitterapi.io/twitter/tweet/advanced_search',
        headers={
            'X-API-Key': api_key,
            'Content-Type': 'application/json'
        },
        params={
            'query': 'twitter',
            'max_results': 1
        },
        timeout=10
    )
    
    print(f"📡 HTTP Status Code: {response.status_code}")
    
    if response.status_code == 200:
        print("✅ SUCCESS: API is working perfectly!")
        print("✅ Configuration: READY FOR PRODUCTION")
    elif response.status_code == 402:
        print("⚠️  AUTHENTICATION: Valid (Key is correct)")
        print("💳 CREDITS: Account needs credits")
        print("🔗 Add credits at: https://twitterapi.io/dashboard")
        print("\n✅ Configuration: WORKING (Just needs credits)")
    elif response.status_code == 401:
        print("❌ AUTHENTICATION: Failed (Invalid key)")
        print("🔑 Check your API key in .env file")
    else:
        print(f"⚠️  Unexpected status: {response.status_code}")
        print(f"Response: {response.text[:200]}")
        
except requests.exceptions.RequestException as e:
    print(f"❌ Connection Error: {e}")
    print("Check your internet connection")

print("="*60 + "\n")
