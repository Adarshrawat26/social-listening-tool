"""
Create sample Chhattisgarh tweets for testing dashboard
"""
import os
import sys
import django
from datetime import datetime, timedelta
import random

# Setup Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings')
django.setup()

from twitter.models import Tweet

print("=" * 70)
print("CREATING SAMPLE CHHATTISGARH TWEETS")
print("=" * 70)

# Sample Chhattisgarh tweet data (realistic content)
sample_tweets = [
    {
        'username': 'ChhattisgarhCMO',
        'text': 'महतारी जतन योजना के तहत आज 5000 से अधिक महिलाओं को लाभ प्रदान किया गया। Chhattisgarh सरकार महिला सशक्तिकरण के लिए प्रतिबद्ध है। #ChhattisgarhDevelopment',
        'retweet_count': 245,
        'favorite_count': 1823,
        'reply_count': 89,
        'quote_count': 34
    },
    {
        'username': 'BastarDistrict',
        'text': 'Bastar district announces new agricultural scheme for tribal farmers. Over 10,000 farmers to benefit from subsidized seeds and equipment. #BasstarDevelopment #ChhattFarmers',
        'retweet_count': 156,
        'favorite_count': 892,
        'reply_count': 45,
        'quote_count': 21
    },
    {
        'username': 'bhupeshbaghel',
        'text': 'रायपुर में नई सड़कों का शिलान्यास। Raipur के विकास कार्य तेजी से जारी हैं। जल्द ही शहर को नए flyover से जोड़ा जाएगा। #ChhattisgarhProgress',
        'retweet_count': 567,
        'favorite_count': 3421,
        'reply_count': 234,
        'quote_count': 78
    },
    {
        'username': 'RaipurPoliceCG',
        'text': 'Raipur Police conducts successful anti-drug operation. 5 arrests made, contraband worth ₹50 lakhs seized. #RaipurPolice #DrugFreeChh attisgarh',
        'retweet_count': 423,
        'favorite_count': 2156,
        'reply_count': 167,
        'quote_count': 56
    },
    {
        'username': 'INCChhattisgarh',
        'text': 'कांग्रेस सरकार ने Chhattisgarh में किसानों के लिए ऋण माफी की घोषणा की। 12 लाख किसानों को सीधा लाभ मिलेगा। #KisanHitai #ChhattisgarhCongress',
        'retweet_count': 1234,
        'favorite_count': 5678,
        'reply_count': 456,
        'quote_count': 123
    },
    {
        'username': 'News18CG',
        'text': 'BREAKING: Heavy rainfall expected in Bastar, Durg, and Raipur districts. IMD issues yellow alert for next 48 hours. #ChhattisgarhWeather #RainfallAlert',
        'retweet_count': 789,
        'favorite_count': 3456,
        'reply_count': 234,
        'quote_count': 89
    },
    {
        'username': 'BJP4CGState',
        'text': 'विकास यात्रा: Bilaspur में नए औद्योगिक पार्क का उद्घाटन। 5000+ रोजगार के अवसर सृजित होंगे। #ChhattisgarhBJP #Development',
        'retweet_count': 456,
        'favorite_count': 2345,
        'reply_count': 123,
        'quote_count': 45
    },
    {
        'username': 'DurgDist',
        'text': 'Durg District Administration launches digital seva portal. Citizens can now access 50+ government services online. #DigitalChhattisgarh #EGovernance',
        'retweet_count': 234,
        'favorite_count': 1234,
        'reply_count': 67,
        'quote_count': 23
    },
    {
        'username': 'IBC24News',
        'text': 'छत्तीसगढ़ में नया रिकॉर्ड: धान उत्पादन में 15% की वृद्धि। Raipur के किसान आधुनिक खेती तकनीक अपना रहे हैं। #AgricultureNews #Chhattisgarh',
        'retweet_count': 567,
        'favorite_count': 2890,
        'reply_count': 145,
        'quote_count': 56
    },
    {
        'username': 'korbaDist',
        'text': 'Korba district achieves 100% electrification in rural areas. Last village connected to power grid today. Historic moment! #PoweredChhattisgarh',
        'retweet_count': 345,
        'favorite_count': 1897,
        'reply_count': 89,
        'quote_count': 34
    },
    {
        'username': 'TS_SinghDeo',
        'text': 'स्वास्थ्य सेवाओं में सुधार - Raipur के 3 नए अस्पतालों में अत्याधुनिक सुविधाएं। मरीजों की सेवा हमारी प्राथमिकता। #HealthChhattisgarh',
        'retweet_count': 678,
        'favorite_count': 3456,
        'reply_count': 234,
        'quote_count': 89
    },
    {
        'username': 'BJP4CGState',
        'text': 'Chhattisgarh leads in renewable energy adoption. 500 MW solar capacity added this year. #GreenChhattisgarh #SolarEnergy',
        'retweet_count': 432,
        'favorite_count': 2134,
        'reply_count': 98,
        'quote_count': 45
    },
    {
        'username': 'tv27cg',
        'text': '🎓 Education News: Bilaspur University announces 2000 new scholarships for SC/ST students. Applications open from next week. #Education #Chhattisgarh',
        'retweet_count': 289,
        'favorite_count': 1567,
        'reply_count': 76,
        'quote_count': 28
    },
    {
        'username': 'News18CG',
        'text': 'Bastar tribal art exhibition inaugurated in Raipur. Showcasing rich cultural heritage of Chhattisgarh tribal communities. #TribalArt #CulturalHeritage',
        'retweet_count': 234,
        'favorite_count': 1345,
        'reply_count': 56,
        'quote_count': 19
    },
    {
        'username': 'DhamtariDist',
        'text': 'Dhamtari achieves 95% COVID vaccination coverage. District administration thanks health workers and citizens. #VaccineChhattisgarh',
        'retweet_count': 178,
        'favorite_count': 945,
        'reply_count': 43,
        'quote_count': 16
    },
    {
        'username': 'bhupeshbaghel',
        'text': 'किसान सम्मेलन में 50,000 से अधिक किसान शामिल हुए। Chhattisgarh agriculture revolution की शुरुआत। #FarmerFirst',
        'retweet_count': 1456,
        'favorite_count': 7890,
        'reply_count': 567,
        'quote_count': 234
    },
    {
        'username': 'INCChhattisgarh', 
        'text': 'महिला स्वयं सहायता समूहों को ₹500 करोड़ का loan distribution। Economic empowerment for women of Chhattisgarh. #WomenEmpowerment',
        'retweet_count': 890,
        'favorite_count': 4567,
        'reply_count': 234,
        'quote_count': 89
    },
    {
        'username': 'RaipurPoliceCG',
        'text': 'Traffic awareness campaign in Raipur schools. 10,000+ students educated about road safety. #RoadSafety #Raipur',
        'retweet_count': 345,
        'favorite_count': 1678,
        'reply_count': 89,
        'quote_count': 34
    },
    {
        'username': 'BastarDistrict',
        'text': '🌳 Van Mahotsav 2026: Bastar plants 1 lakh saplings in single day. Community participation breaks records. #GreenBastar #Chhattisgarh',
        'retweet_count': 567,
        'favorite_count': 2890,
        'reply_count': 145,
        'quote_count': 56
    },
    {
        'username': 'IBC24News',
        'text': 'Raipur Metro Project Update: Phase 1 construction 60% complete. Expected inauguration by December 2026. #RaipurMetro #Infrastructure',
        'retweet_count': 1234,
        'favorite_count': 6789,
        'reply_count': 456,
        'quote_count': 123
    }
]

print(f"\nCreating {len(sample_tweets)} sample tweets...\n")

created_count = 0
base_date = datetime.now()

for i, tweet_data in enumerate(sample_tweets):
    try:
        # Create tweet with varying dates
        created_at = base_date - timedelta(hours=random.randint(1, 72))
        
        tweet, created = Tweet.objects.get_or_create(
            username=tweet_data['username'],
            text=tweet_data['text'],
            defaults={
                'tweet_id': f"sample_{i}_{tweet_data['username']}",
                'url': f"https://x.com/{tweet_data['username']}/status/{random.randint(1000000000, 9999999999)}",
                'created_at': created_at,
                'retweet_count': tweet_data['retweet_count'],
                'favorite_count': tweet_data['favorite_count'],
                'reply_count': tweet_data.get('reply_count', 0),
                'quote_count': tweet_data.get('quote_count', 0),
            }
        )
        
        if created:
            created_count += 1
            engagement = tweet.retweet_count + tweet.favorite_count + tweet.reply_count + tweet.quote_count
            print(f"✓ @{tweet.username}: {engagement} engagement")
    
    except Exception as e:
        print(f"✗ Error creating tweet: {str(e)[:50]}")

print("\n" + "=" * 70)
print(f"SAMPLE TWEETS CREATED: {created_count}")
print("=" * 70)

total_tweets = Tweet.objects.count()
print(f"\nTotal tweets in database: {total_tweets}")

# Show top 5 by engagement
top_tweets = sorted(
    Tweet.objects.all(),
    key=lambda t: t.retweet_count + t.favorite_count + getattr(t, 'reply_count', 0) + getattr(t, 'quote_count', 0),
    reverse=True
)[:5]

print("\n🔥 TOP 5 TWEETS BY ENGAGEMENT:")
for i, tweet in enumerate(top_tweets, 1):
    engagement = tweet.retweet_count + tweet.favorite_count + getattr(tweet, 'reply_count', 0) + getattr(tweet, 'quote_count', 0)
    print(f"{i}. @{tweet.username}: {engagement} - {tweet.text[:60]}...")

print("\n✅ Dashboard is ready!")
print("   Visit: http://127.0.0.1:8000/")
print("   You should now see tweets ranked by engagement!")
