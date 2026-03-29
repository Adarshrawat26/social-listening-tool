"""
Scrape Twitter/X profiles for Chhattisgarh-related accounts
Requires Chrome to be running with remote debugging enabled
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


# Chhattisgarh-specific Twitter profiles (ALL TWEETS - NO FILTERING)
TWITTER_PROFILES = [
    # Government & CM Office
    "INCChhattisgarh",      # Congress Chhattisgarh
    "CGVOICE00777",         # Chhattisgarh Voice
    "ChhattisgarhCMO",      # CM Office (alternate handle)
    "chhatishgarhCMO",      # CM Office (alternate spelling)
    "GovernorCG",           # Governor Chhattisgarh
    
    # Media - Chhattisgarh
    "News18CG",             # News18 Chhattisgarh
    "IBC24News",            # IBC24 News
    "News24_MPCG",          # News24 MP-Chhattisgarh
    "tv27cg",               # TV27 Chhattisgarh
    "ddnewsraipur",         # DD News Raipur
    "DPRChhatisgarh",       # DPR Chhattisgarh
    
    # Political Parties
    "BJP4CGState",          # BJP Chhattisgarh
    
    # Politicians
    "VishnuDeoSaiFan",      # Vishnu Deo Sai (CM)
    "bhupeshbaghel",        # Bhupesh Baghel (Former CM)
    "TS_SinghDeo",          # TS Singh Deo
    
    # District Administration
    "DurgDist",             # Durg District
    "korbaDist",            # Korba District
    "BastarDistrict",       # Bastar District
    "DhamtariDist",         # Dhamtari District
    "JanjgirDist",          # Janjgir District
    "SurgujaDist",          # Surguja District
    "NarayanpurDist",       # Narayanpur District
    "Balod",                # Balod District
    "BemetaraP",            # Bemetera (Police)
    "BemetaraDist",         # Bemetera District
    "KabirdhamDist",        # Kabirdham District
    "MungeliDist",          # Mungeli District
    "BalrampurDist",        # Balrampur District
    "DMBalrampur",          # DM Balrampur
    "JashpurDist",          # Jashpur District
    "DistrictBijapur",      # Bijapur District
    
    # Police
    "RaipurPoliceCG",       # Raipur Police
    "balrampurpolice",      # Balrampur Police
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
    print("\n⚠️  IMPORTANT: If prompted, log in to Twitter/X in the Chrome window")
    print("              Wait for login to complete, then press Enter here to continue...")
    input()


def save_tweets_to_db(tweets, username):
    """
    Save tweets to database
    
    Args:
        tweets (list): List of tweet dictionaries
        username (str): Twitter username
    """
    if not tweets:
        return 0, 0, 0
    
    saved = 0
    duplicates = 0
    errors = 0
    
    print(f"\n💾 Saving tweets to database...")
    
    for tweet_data in tweets:
        try:
            # Create or update tweet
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
    """Main scraper orchestration"""
    print("\n" + "="*80)
    print("🐦 CHHATTISGARH TWITTER SCRAPER - ALL POSTS FROM CG-SPECIFIC PROFILES")
    print("="*80)
    print(f"📅 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"👥 Profiles to scrape: {len(TWITTER_PROFILES)}")
    print(f"🎯 Mode: UNLIMITED - Maximum tweets per profile")
    print(f"📍 Focus: Chhattisgarh government, districts, media, politicians")
    print("="*80 + "\n")
    
    # Check if Chrome is already running with debugging
    if not check_chrome_debug():
        print("⚠️  Chrome not running with remote debugging")
        start_chrome_debug()
    else:
        print("✅ Chrome already running with remote debugging\n")
    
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
    print(f"📊 Initial database: {initial_count} tweets\n")
    
    try:
        for idx, username in enumerate(TWITTER_PROFILES, 1):
            print("\n" + "="*80)
            print(f"🔍 [{idx}/{len(TWITTER_PROFILES)}] Profile: '@{username}'")
            print("="*80)
            
            try:
                # Scrape profile - MAXIMUM DATA COLLECTION
                tweets = scraper.scrape_profile(
                    username=username,
                    scroll_pause=5,        # Longer pause to ensure all content loads
                    max_same_height=10     # More scroll attempts to get maximum tweets
                )
                
                print(f"\n📥 Scraped {len(tweets)} tweets from @{username}")
                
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
                if idx < len(TWITTER_PROFILES):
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
    print("📊 FINAL REPORT")
    print("="*80)
    print(f"⏰ Completed at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"✅ Profiles processed: {total_stats['profiles_processed']}/{len(TWITTER_PROFILES)}")
    print(f"📥 Total tweets scraped: {total_stats['tweets_scraped']}")
    print(f"💾 Tweets saved to DB: {total_stats['tweets_saved']}")
    print(f"⚠️  Duplicates skipped: {total_stats['duplicates']}")
    print(f"❌ Errors encountered: {total_stats['errors']}")
    print(f"\n📊 Database Statistics:")
    print(f"   Before: {initial_count} tweets")
    print(f"   After: {final_count} tweets")
    print(f"   Net increase: +{final_count - initial_count} tweets")
    print("="*80)
    print("✅ SCRAPING COMPLETE!")
    print("="*80 + "\n")


if __name__ == "__main__":
    main()
