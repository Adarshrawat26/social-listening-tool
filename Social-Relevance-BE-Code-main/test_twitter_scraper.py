"""
Test Twitter scraper with a few profiles to verify it's working
"""

import os
import sys
import django
import subprocess
import time
from datetime import datetime

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet
from twitter.twitter_selenium_scraper import TwitterSeleniumScraper


# Test with just 3 Chhattisgarh profiles first
TEST_PROFILES = [
    "INCChhattisgarh",   # Congress Chhattisgarh
    "News18CG",          # News18 Chhattisgarh  
    "BJP4CGState",       # BJP Chhattisgarh
]


def check_chrome_debug():
    """Check if Chrome is running with remote debugging"""
    try:
        scraper = TwitterSeleniumScraper()
        scraper._setup_driver()
        scraper.close()
        return True
    except Exception as e:
        return False


def start_chrome_debug():
    """Start Chrome with remote debugging enabled"""
    print("\n" + "="*80)
    print("🚀 STARTING CHROME WITH REMOTE DEBUGGING")
    print("="*80)
    
    chrome_paths = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    ]
    
    chrome_path = None
    for path in chrome_paths:
        if os.path.exists(path):
            chrome_path = path
            break
    
    if not chrome_path:
        print("\n❌ Chrome not found in standard locations.")
        print("\n📋 MANUAL SETUP REQUIRED:")
        print("   1. Open Command Prompt")
        print('   2. Run: chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\\chrome-debug"')
        print("   3. Keep Chrome window open")
        print("   4. Re-run this script\n")
        sys.exit(1)
    
    user_data_dir = r"C:\chrome-debug-social"
    
    print(f"[CHROME] Found at: {chrome_path}")
    print(f"[CHROME] User data dir: {user_data_dir}")
    
    cmd = [
        chrome_path,
        "--remote-debugging-port=9222",
        f'--user-data-dir={user_data_dir}',
        "--no-first-run",
        "--no-default-browser-check",
        "https://x.com"
    ]
    
    print("[CHROME] Starting browser...")
    subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    print("[WAITING] Giving Chrome 10 seconds to start...")
    time.sleep(10)
    
    print("✅ Chrome started successfully!")
    print("\n⚠️  IMPORTANT:")
    print("   1. If you see a login screen, log in to Twitter/X")
    print("   2. Make sure you can see tweets when you visit a profile")
    print("   3. Press Enter here once you're logged in and can view tweets...")
    input()


def save_tweets_to_db(tweets, username):
    """Save tweets to database"""
    if not tweets:
        return 0, 0, 0
    
    saved = 0
    duplicates = 0
    errors = 0
    
    print(f"\n💾 Saving tweets to database...")
    
    for tweet_data in tweets:
        try:
            tweet, created = Tweet.objects.get_or_create(
                tweet_id=tweet_data['tweet_id'],
                defaults={
                    'username': tweet_data['username'],
                    'text': tweet_data['text'],
                    'created_at': tweet_data['created_at'],
                    'retweet_count': tweet_data['retweet_count'],
                    'favorite_count': tweet_data['favorite_count'],
                    'reply_count': tweet_data['reply_count'],
                    'quote_count': tweet_data['quote_count'],
                    'url': tweet_data['url'],
                }
            )
            
            if created:
                saved += 1
                print(f"   ✅ Saved: {tweet_data['text'][:60]}...")
            else:
                duplicates += 1
                
        except Exception as e:
            errors += 1
            print(f"   ❌ Error: {str(e)[:60]}")
    
    return saved, duplicates, errors


def main():
    """Test scraper with 3 profiles"""
    print("\n" + "="*80)
    print("🧪 TWITTER SCRAPER TEST - VERIFICATION MODE")
    print("="*80)
    print(f"📅 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"👥 Test profiles: {len(TEST_PROFILES)}")
    print(f"🎯 Goal: Verify scraper is capturing tweets correctly")
    print("="*80 + "\n")
    
    # Check if Chrome is already running with debugging
    if not check_chrome_debug():
        print("⚠️  Chrome not running with remote debugging")
        start_chrome_debug()
    else:
        print("✅ Chrome already running with remote debugging")
        print("\n⚠️  IMPORTANT: Make sure you're logged into Twitter/X!")
        print("   If not, close Chrome, log in, and re-run this script.")
        print("   Press Enter to continue...")
        input()
    
    # Initialize scraper
    scraper = TwitterSeleniumScraper()
    
    # Track statistics
    total_stats = {
        'profiles_processed': 0,
        'tweets_scraped': 0,
        'tweets_saved': 0,
        'duplicates': 0,
        'errors': 0
    }
    
    # Get initial tweet count
    initial_count = Tweet.objects.count()
    print(f"\n📊 Initial database: {initial_count} tweets\n")
    
    try:
        for idx, username in enumerate(TEST_PROFILES, 1):
            print("\n" + "="*80)
            print(f"🔍 [{idx}/{len(TEST_PROFILES)}] TEST Profile: '@{username}'")
            print("="*80)
            
            try:
                # Scrape profile with moderate settings
                tweets = scraper.scrape_profile(
                    username=username,
                    scroll_pause=3,
                    max_same_height=5
                )
                
                print(f"\n📥 Scraped {len(tweets)} tweets from @{username}")
                
                if len(tweets) > 0:
                    print(f"\n✅ SUCCESS! Scraper is working correctly!")
                    print(f"   Sample tweet: {tweets[0]['text'][:80]}...")
                else:
                    print(f"\n⚠️  WARNING: No tweets captured from @{username}")
                    print(f"   This could mean:")
                    print(f"   1. You're not logged into Twitter/X")
                    print(f"   2. The profile doesn't exist or is private")
                    print(f"   3. Chrome needs to be restarted with debugging")
                
                # Save to database
                saved, duplicates, errors = save_tweets_to_db(tweets, username)
                
                # Update stats
                total_stats['profiles_processed'] += 1
                total_stats['tweets_scraped'] += len(tweets)
                total_stats['tweets_saved'] += saved
                total_stats['duplicates'] += duplicates
                total_stats['errors'] += errors
                
                print(f"\n📊 Profile Stats:")
                print(f"   ✅ Saved: {saved}")
                print(f"   ⚠️  Duplicates: {duplicates}")
                print(f"   ❌ Errors: {errors}")
                
                # Pause between profiles
                if idx < len(TEST_PROFILES):
                    print(f"\n⏳ Waiting 3 seconds before next profile...")
                    time.sleep(3)
                
            except Exception as e:
                print(f"\n❌ Error scraping @{username}: {str(e)}")
                total_stats['errors'] += 1
                continue
    
    finally:
        # Close browser
        print("\n🔒 Closing browser...")
        scraper.close()
    
    # Final statistics
    final_count = Tweet.objects.count()
    
    print("\n" + "="*80)
    print("📊 TEST RESULTS")
    print("="*80)
    print(f"⏰ Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"✅ Profiles processed: {total_stats['profiles_processed']}/{len(TEST_PROFILES)}")
    print(f"📥 Total tweets scraped: {total_stats['tweets_scraped']}")
    print(f"💾 Tweets saved to DB: {total_stats['tweets_saved']}")
    print(f"⚠️  Duplicates skipped: {total_stats['duplicates']}")
    print(f"❌ Errors encountered: {total_stats['errors']}")
    print(f"\n📊 Database Statistics:")
    print(f"   Before: {initial_count} tweets")
    print(f"   After: {final_count} tweets")
    print(f"   Net increase: +{final_count - initial_count} tweets")
    
    if total_stats['tweets_scraped'] > 0:
        print("\n" + "="*80)
        print("✅ TEST PASSED! Scraper is working correctly!")
        print("="*80)
        print("\n🚀 You can now run the full scraper with all profiles:")
        print("   python scrape_twitter_profiles.py")
        print("\n" + "="*80)
    else:
        print("\n" + "="*80)
        print("❌ TEST FAILED! No tweets were captured")
        print("="*80)
        print("\n🔧 Troubleshooting steps:")
        print("   1. Make sure you're logged into Twitter/X in Chrome")
        print("   2. Visit a profile manually and verify you can see tweets")
        print("   3. Close Chrome completely and restart with remote debugging")
        print("   4. Try running this test script again")
        print("\n" + "="*80)


if __name__ == "__main__":
    main()
