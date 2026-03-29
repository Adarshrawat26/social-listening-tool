"""
Manual Twitter Scraper - Chrome CDP Method
Requires: Chrome running with debugging + Twitter login
"""
import json
import time
import base64
import os
import sys
import django
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# Django setup
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet

# =====================
# PROFILES TO SCRAPE
# =====================
PROFILES = [
    "INCChhattisgarh",
    "ChhattisgarhCMO",
    "GovernorCG",
    "News18CG",
    "IBC24News",
    "BJP4CGState",
    "bhupeshbaghel",
    "TS_SinghDeo",
    "DurgDist",
    "BastarDistrict",
    "DhamtariDist",
    "RaipurPoliceCG",
]


def setup_driver():
    """Attach to existing Chrome with debugging"""
    opts = Options()
    opts.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    opts.set_capability("goog:loggingPrefs", {"performance": "ALL"})
    
    try:
        driver = webdriver.Chrome(options=opts)
        print("✅ Connected to Chrome")
        return driver
    except Exception as e:
        print(f"❌ Cannot connect to Chrome: {e}")
        print("\n📋 SETUP REQUIRED:")
        print("1. Close ALL Chrome windows")
        print("2. Open Command Prompt")
        print('3. Run: "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\\chrome-debug"')
        print("4. Log into Twitter/X in that Chrome window")
        print("5. Re-run this script\n")
        return None


def scrape_profile(driver, username):
    """Scrape one profile and return raw timeline data"""
    print(f"\n{'='*60}")
    print(f"🔍 Scraping: @{username}")
    print('='*60)
    
    # Navigate to profile
    driver.get(f"https://x.com/{username}")
    time.sleep(8)
    
    # Scroll to load ALL tweets (aggressive scrolling)
    print("[SCROLLING] Loading ALL tweets (this may take a while)...")
    last_height = driver.execute_script("return document.body.scrollHeight")
    same_height = 0
    scroll_count = 0
    max_scrolls = 200  # Maximum scrolls to prevent infinite loop
    
    while scroll_count < max_scrolls:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
        time.sleep(3)  # 3 seconds between scrolls
        scroll_count += 1
        
        new_height = driver.execute_script("return document.body.scrollHeight")
        
        if new_height == last_height:
            same_height += 1
            if scroll_count % 10 == 0:  # Print every 10 scrolls
                print(f"   [SCROLL {scroll_count}] Height unchanged ({same_height}/10)")
        else:
            same_height = 0
            if scroll_count % 10 == 0:
                print(f"   [SCROLL {scroll_count}] New content loaded")
        
        if same_height >= 10:  # Wait for 10 consecutive same heights
            print(f"   🛑 Reached end of available tweets after {scroll_count} scrolls")
            break
        
        last_height = new_height
    
    if scroll_count >= max_scrolls:
        print(f"   ⚠️ Reached maximum scroll limit ({max_scrolls})")
    
    # Capture network responses
    print("[EXTRACTING] Capturing tweet data from network logs...")
    logs = driver.get_log("performance")
    timelines = []
    
    for e in logs:
        msg = json.loads(e["message"])["message"]
        
        if msg.get("method") != "Network.responseReceived":
            continue
        
        response = msg.get("params", {}).get("response", {})
        url = response.get("url", "")
        
        if "UserTweets" not in url:
            continue
        
        request_id = msg["params"]["requestId"]
        
        try:
            body = driver.execute_cdp_cmd(
                "Network.getResponseBody",
                {"requestId": request_id}
            )
            
            raw = body.get("body", "")
            if not raw:
                continue
            
            if body.get("base64Encoded"):
                raw = base64.b64decode(raw).decode("utf-8", errors="ignore")
            
            timelines.append(json.loads(raw))
        except Exception:
            continue
    
    if timelines:
        print(f"✅ Captured {len(timelines)} timeline pages")
    else:
        print("❌ No tweets captured")
    
    return timelines


def parse_and_save_tweets(timelines, username):
    """Parse timeline data and save to database"""
    if not timelines:
        return 0, 0, 0
    
    saved = 0
    duplicates = 0
    errors = 0
    
    print("[PARSING] Extracting tweets from timeline data...")
    
    seen_ids = set()
    tweet_count_found = 0
    
    for timeline in timelines:
        try:
            instructions = timeline.get("data", {}).get("user", {}).get("result", {}).get("timeline", {}).get("timeline", {}).get("instructions", [])
            
            if not instructions:
                print(f"   ⚠️  No instructions found in timeline")
                continue
            
            for instruction in instructions:
                if instruction.get("type") != "TimelineAddEntries":
                    continue
                
                entries = instruction.get("entries", [])
                
                for entry in entries:
                    if not entry.get("entryId", "").startswith("tweet-"):
                        continue
                    
                    tweet_count_found += 1
                    
                    try:
                        tweet_result = entry.get("content", {}).get("itemContent", {}).get("tweet_results", {}).get("result", {})
                        
                        if not tweet_result or "legacy" not in tweet_result:
                            continue
                        
                        legacy = tweet_result["legacy"]
                        tweet_id = legacy.get("id_str")
                        
                        if tweet_id in seen_ids:
                            continue
                        
                        seen_ids.add(tweet_id)
                        
                        # Save to database
                        tweet, created = Tweet.objects.get_or_create(
                            tweet_id=tweet_id,
                            defaults={
                                "username": username,
                                "text": legacy.get("full_text", "")[:500],
                                "created_at": legacy.get("created_at", ""),
                                "retweet_count": legacy.get("retweet_count", 0),
                                "favorite_count": legacy.get("favorite_count", 0),
                                "reply_count": legacy.get("reply_count", 0),
                                "quote_count": legacy.get("quote_count", 0),
                                "url": f"https://x.com/{username}/status/{tweet_id}",
                            }
                        )
                        
                        if created:
                            saved += 1
                        else:
                            duplicates += 1
                    
                    except Exception as e:
                        errors += 1
                        continue
        
        except Exception as e:
            errors += 1
            continue
    
    print(f"\n📊 Results:")
    print(f"   🔍 Found: {tweet_count_found} tweets")
    print(f"   ✅ Saved: {saved}")
    print(f"   ⏭️  Duplicates: {duplicates}")
    print(f"   ❌ Errors: {errors}")
    
    return saved, duplicates, errors


def main():
    """Main scraper"""
    print("\n" + "="*60)
    print("🐦 CHHATTISGARH TWITTER SCRAPER - MANUAL CDP METHOD")
    print("="*60)
    print("\n⚠️  REQUIREMENTS:")
    print("1. Chrome running with --remote-debugging-port=9222")
    print("2. Logged into Twitter/X in that Chrome")
    print("3. Can manually view tweets on Twitter profiles")
    print("\n" + "="*60)
    
    # Connect to Chrome
    driver = setup_driver()
    if not driver:
        return
    
    # Get initial count
    initial_count = Tweet.objects.count()
    print(f"\n📊 Initial database: {initial_count} tweets")
    
    # Statistics
    total_saved = 0
    total_duplicates = 0
    total_errors = 0
    
    # Scrape each profile
    for idx, username in enumerate(PROFILES, 1):
        print(f"\n\n{'='*60}")
        print(f"PROFILE {idx}/{len(PROFILES)}")
        print('='*60)
        
        try:
            # Scrape profile
            timelines = scrape_profile(driver, username)
            
            # Parse and save
            saved, duplicates, errors = parse_and_save_tweets(timelines, username)
            
            total_saved += saved
            total_duplicates += duplicates
            total_errors += errors
            
            # Pause between profiles
            if idx < len(PROFILES):
                print(f"\n⏳ Waiting 3 seconds before next profile...")
                time.sleep(3)
        
        except Exception as e:
            print(f"❌ Error with @{username}: {e}")
            continue
    
    # Final report
    final_count = Tweet.objects.count()
    
    print("\n\n" + "="*60)
    print("📊 FINAL REPORT")
    print("="*60)
    print(f"✅ Profiles processed: {len(PROFILES)}")
    print(f"💾 Tweets saved: {total_saved}")
    print(f"⏭️  Duplicates skipped: {total_duplicates}")
    print(f"❌ Errors: {total_errors}")
    print(f"\n📊 Database:")
    print(f"   Before: {initial_count} tweets")
    print(f"   After: {final_count} tweets")
    print(f"   Added: +{final_count - initial_count} tweets")
    print("="*60 + "\n")
    
    # Close driver
    driver.quit()


if __name__ == "__main__":
    main()
