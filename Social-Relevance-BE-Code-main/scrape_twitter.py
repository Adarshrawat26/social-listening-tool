"""
Quick script to scrape Chhattisgarh Twitter accounts
Uses Chrome remote debugging to capture tweets
"""
import os
import sys
import django

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.twitter_selenium_scraper import scrape_twitter_profile
from twitter.models import Tweet

print("=" * 70)
print("SCRAPING CHHATTISGARH TWITTER ACCOUNTS")
print("=" * 70)

# Chhattisgarh-related Twitter accounts (user-specified)
chhattisgarh_accounts = [
    'INCChhattisgarh',
    'CGVOICE00777',
    'ChhattisgarhCMO',
    'ZeeMP_Chhattisgarh',
    'DPRChhatisgarh',
    'GovernorCG',
    'News18CG',
    'DurgDist',
    'korbaDist',
    'BastarDistrict',
    'DhamtariDist',
    'JanjgirDist',
    'SurgujaDist',
    'NarayanpurDist',
    'Balod',
    'BemetaraP',
    'BemetaraDist',
    'KabirdhamDist',
    'MungeliDist',
    'balrampurpolice',
    'DMBalrampur',
    'BalrampurDist',
    'JashpurDist',
    'DistrictBijapur',
    'ddnewsraipur',
    'BJP4CGState',
    'News24_MPCG',
    'VishnuDeoSaiFan',
    'bhupeshbaghel',
    'TS_SinghDeo',
    'RaipurPoliceCG',
    'IBC24News',
    'tv27cg',
]

print("\n⚠️  IMPORTANT: Start Chrome with debugging first!")
print('     chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\\chrome-debug"')
print('     Then login to X/Twitter in that browser')
print()

input("Press ENTER when Chrome is ready and logged into Twitter...")

print("\n" + "=" * 70)
print("Starting Twitter scraping...")
print("=" * 70)

total_tweets = 0

for username in chhattisgarh_accounts:
    print(f"\n🐦 Account: @{username}")
    try:
        # Check existing tweets
        existing = Tweet.objects.filter(username=username).count()
        print(f"   Existing tweets: {existing}")
        
        # Scrape tweets
        tweets = scrape_twitter_profile(username, scroll_pause=3)
        print(f"   ✓ Scraped: {len(tweets)} tweets")
        total_tweets += len(tweets)
        
        print(f"   Total in database: {Tweet.objects.filter(username=username).count()}")
        
    except Exception as e:
        print(f"   ✗ Error: {str(e)[:100]}")
        if "Cannot connect to Chrome" in str(e):
            print("\n⚠️  Chrome debugging not detected!")
            print("    Make sure Chrome is running with:")
            print('    chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\\chrome-debug"')
            break

print("\n" + "=" * 70)
print(f"SCRAPING COMPLETE")
print("=" * 70)
print(f"Total tweets scraped: {total_tweets}")
print(f"Total tweets in database: {Tweet.objects.all().count()}")

print("\n✅ NEXT STEPS:")
print("  1. Refresh dashboard at http://127.0.0.1:8000/")
print("  2. You should now see Chhattisgarh tweets!")
