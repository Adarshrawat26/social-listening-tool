"""
Test different API formats for twitterapi.io
"""
import requests
import time
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')
BASE_URL = "https://api.twitterapi.io/v1"

headers = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

print("Testing API with different formats...\n")

# Test 1: GET with query params
print("="*80)
print("TEST 1: GET /v1/search with params")
print("="*80)
time.sleep(5)
try:
    response = requests.get(
        f"{BASE_URL}/search",
        headers=headers,
        params={"q": "Chhattisgarh", "count": 5},
        timeout=30
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
except Exception as e:
    print(f"Error: {e}")

# Test 2: POST with JSON body
print("\n" + "="*80)
print("TEST 2: POST /v1/search with JSON body")
print("="*80)
time.sleep(5)
try:
    response = requests.post(
        f"{BASE_URL}/search",
        headers=headers,
        json={"query": "Chhattisgarh", "count": 5},
        timeout=30
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
    if response.status_code == 200:
        print("\n✅ THIS FORMAT WORKS!")
except Exception as e:
    print(f"Error: {e}")

# Test 3: Different endpoint structure
print("\n" + "="*80)
print("TEST 3: GET /v1/tweets/search with different params")
print("="*80)
time.sleep(5)
try:
    response = requests.get(
        f"{BASE_URL}/tweets/search",
        headers=headers,
        params={"keyword": "Chhattisgarh", "limit": 5},
        timeout=30
    )
    print(f"Status: {response.status_code}")
    print(f"Response: {response.text[:200]}")
    if response.status_code == 200:
        print("\n✅ THIS FORMAT WORKS!")
except Exception as e:
    print(f"Error: {e}")

print("\n" + "="*80)
print("DONE - Check documentation at https://twitterapi.io/docs")
print("="*80)
