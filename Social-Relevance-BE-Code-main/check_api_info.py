"""
Check twitterapi.io account info and available endpoints
"""
import requests
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

# Try to get account/usage info
print("Checking API account info...\n")

endpoints_to_try = [
    "https://api.twitterapi.io/v1/me",
    "https://api.twitterapi.io/v1/account",
    "https://api.twitterapi.io/v1/usage",
    "https://api.twitterapi.io/v1/status",
    "https://api.twitterapi.io/me",
    "https://api.twitterapi.io/account",
    "https://api.twitterapi.io/",
    "https://api.twitterapi.io/v1",
]

for endpoint in endpoints_to_try:
    try:
        response = requests.get(endpoint, headers=headers, timeout=10)
        print(f"{endpoint}")
        print(f"  Status: {response.status_code}")
        if response.status_code != 404:
            print(f"  Response: {response.text[:300]}")
            print(f"  ✅ Found working endpoint!")
        print()
    except Exception as e:
        print(f"{endpoint} - Error: {str(e)[:50]}\n")

print("="*80)
print("\n🔍 Based on the screenshot you provided, you have 10,000 bonus credits.")
print("📚 You need to check the API documentation at:")
print("   https://twitterapi.io/docs")
print("   OR check the dashboard for API examples/samples")
print("\n❓ The API might:")
print("   1. Require a different base URL")
print("   2. Use different endpoint names")
print("   3. Need a different API key format")
print("   4. Be behind a paywall for search endpoints")
print("="*80)
