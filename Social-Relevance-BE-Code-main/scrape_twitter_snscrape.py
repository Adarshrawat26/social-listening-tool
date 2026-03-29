"""
Twitter Scraper using snscrape - NO LOGIN REQUIRED
Gets real Twitter data without authentication
"""

import os
import sys
import django
from datetime import datetime
import subprocess
import json

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet


# Chhattisgarh Twitter profiles
TWITTER_PROFILES = [
    # Government & CM Office
    "INCChhattisgarh",
    "CGVOICE00777",
    "ChhattisgarhCMO",
    "chhatishgarhCMO",
    "GovernorCG",
    
    # Media - Chhattisgarh
    "News18CG",
    "IBC24News",
    "News24_MPCG",
    "tv27cg",
    "ddnewsraipur",
    "DPRChhatisgarh",
    
    # Political Parties
    "BJP4CGState",
    
    # Politicians
    "VishnuDeoSaiFan",
    "bhupeshbaghel",
    "TS_SinghDeo",
    
    # District Administration
    "DurgDist",
    "korbaDist",
    "BastarDistrict",
    "DhamtariDist",
    "JanjgirDist",
    "SurgujaDist",
    "NarayanpurDist",
    "Balod",
    "BemetaraP",
    "BemetaraDist",
    "KabirdhamDist",
    "MungeliDist",
    "BalrampurDist",
    "DMBalrampur",
    "JashpurDist",
    "DistrictBijapur",
    
    # Police
    "RaipurPoliceCG",
    "balrampurpolice",
]


def install_snscrape():
    """Install snscrape if not available"""
    try:
        import snscrape
        print("✅ snscrape already installed")
        return True
    except ImportError:
        print("📦 Installing snscrape...")
        try:
            subprocess.check_call([
                sys.executable, 
                "-m", 
                "pip", 
                "install", 
                "snscrape"
            ])
            print("✅ snscrape installed successfully")
            return True
        except Exception as e:
            print(f"❌ Failed to install snscrape: {e}")
            return False


def scrape_twitter_profile(username, max_tweets=500):
    """
    Scrape tweets from a profile using snscrape Python API
    
    Args:
        username (str): Twitter username
        max tweets (int): Maximum tweets to scrape
        
    Returns:
        list: List of tweet dictionaries
    """
    print(f"\n[SCRAPING] @{username} (max {max_tweets} tweets)")
    
    try:
        import snscrape.modules.twitter as sntwitter
        
        tweets = []
        count = 0
        
        # Scrape tweets using Python API
        for i, tweet in enumerate(sntwitter.TwitterUserScraper(username).get_items()):
            if i >= max_tweets:
                break
            
            try:
                tweets.append({
                    'tweet_id': str(tweet.id),
                    'username': username,
                    'text': tweet.rawContent if hasattr(tweet, 'rawContent') else tweet.content,
                    'created_at': tweet.date.isoformat() if hasattr(tweet.date, 'isoformat') else str(tweet.date),
                    'retweet_count': tweet.retweetCount if hasattr(tweet, 'retweetCount') else 0,
                    'favorite_count': tweet.likeCount if hasattr(tweet, 'likeCount') else 0,
                    'reply_count': tweet.replyCount if hasattr(tweet, 'replyCount') else 0,
                    'quote_count': tweet.quoteCount if hasattr(tweet, 'quoteCount') else 0,
                    'url': tweet.url if hasattr(tweet, 'url') else f'https://twitter.com/{username}/status/{tweet.id}',
                })
                count += 1
            except Exception as e:
                continue
        
        print(f"   ✅ Scraped {count} tweets")
        return tweets
        
    except Exception as e:
        print(f"   ❌ Error: {str(e)[:80]}")
        return []


def save_tweets_to_db(tweets, username):
    """Save tweets to database"""
    if not tweets:
        return 0, 0, 0
    
    saved = 0
    duplicates = 0
    errors = 0
    
    print(f"   💾 Saving to database...")
    
    for tweet_data in tweets:
        try:
            # Format created_at for Django
            created_at = tweet_data['created_at']
            if created_at:
                # Parse ISO format datetime
                if isinstance(created_at, str):
                    # Keep as string - Django will handle it
                    pass
            
            tweet, created = Tweet.objects.get_or_create(
                tweet_id=tweet_data['tweet_id'],
                defaults={
                    'username': username,
                    'text': tweet_data['text'][:500],  # Limit text length
                    'created_at': created_at,
                    'retweet_count': tweet_data['retweet_count'],
                    'favorite_count': tweet_data['favorite_count'],
                    'reply_count': tweet_data['reply_count'],
                    'quote_count': tweet_data['quote_count'],
                    'url': tweet_data['url'],
                }
            )
            
            if created:
                saved += 1
            else:
                duplicates += 1
                
        except Exception as e:
            errors += 1
            print(f"      ❌ Error saving tweet: {str(e)[:60]}")
    
    print(f"   ✅ Saved: {saved}, Duplicates: {duplicates}, Errors: {errors}")
    return saved, duplicates, errors


def main():
    """Main scraper"""
    print("\n" + "="*80)
    print("🐦 CHHATTISGARH TWITTER SCRAPER - SNSCRAPE METHOD")
    print("="*80)
    print(f"📅 Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"👥 Profiles: {len(TWITTER_PROFILES)}")
    print(f"🎯 Method: snscrape (no authentication required)")
    print(f"📍 Focus: Chhattisgarh profiles only")
    print("="*80 + "\n")
    
    # Install snscrape
    if not install_snscrape():
        print("\n❌ Cannot proceed without snscrape")
        return
    
    # Get initial count
    initial_count = Tweet.objects.count()
    print(f"\n📊 Initial database: {initial_count} tweets\n")
    
    # Statistics
    total_stats = {
        'profiles_processed': 0,
        'tweets_scraped': 0,
        'tweets_saved': 0,
        'duplicates': 0,
        'errors': 0
    }
    
    # Scrape each profile
    for idx, username in enumerate(TWITTER_PROFILES, 1):
        print("\n" + "="*80)
        print(f"[{idx}/{len(TWITTER_PROFILES)}] @{username}")
        print("="*80)
        
        try:
            # Scrape tweets (max 500 per profile)
            tweets = scrape_twitter_profile(username, max_tweets=500)
            
            # Save to database
            saved, duplicates, errors = save_tweets_to_db(tweets, username)
            
            # Update stats
            total_stats['profiles_processed'] += 1
            total_stats['tweets_scraped'] += len(tweets)
            total_stats['tweets_saved'] += saved
            total_stats['duplicates'] += duplicates
            total_stats['errors'] += errors
            
        except Exception as e:
            print(f"   ❌ Profile error: {str(e)[:80]}")
            total_stats['errors'] += 1
    
    # Final report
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
