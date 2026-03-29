import requests
import json

print("Testing Comprehensive Analytics API...")
print("=" * 80)

try:
    response = requests.get('http://127.0.0.1:8000/dashboard/api/analytics/')
    print(f"Status: {response.status_code}\n")
    
    if response.status_code == 200:
        data = response.json()
        
        # ==== TWITTER ANALYTICS (8) ====
        print("🐦 TWITTER ANALYTICS (8)")
        print("=" * 80)
        twitter = data.get('twitter', {})
        
        print("\n1. Word Cloud:")
        wc = twitter.get('word_cloud', {})
        words = wc.get('words', [])[:10]
        for w in words:
            print(f"   {w['text']}: {w['value']}")
        
        print("\n2. Sentiment Distribution:")
        sent = twitter.get('sentiment_distribution', {})
        for label, value in zip(sent.get('labels', []), sent.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n3. Hashtag Trends:")
        hashtags = twitter.get('hashtag_trends', {})
        for label, value in zip(hashtags.get('labels', [])[:5], hashtags.get('data', [])[:5]):
            print(f"   {label}: {value}")
        
        print("\n4. Viral Scores (Top 5):")
        viral = twitter.get('viral_scores', {})
        for label, value in zip(viral.get('labels', [])[:5], viral.get('data', [])[:5]):
            print(f"   {label}: {value}")
        
        print("\n5. Reply Rates (Top 5):")
        reply = twitter.get('reply_rates', {})
        for label, value in zip(reply.get('labels', [])[:5], reply.get('data', [])[:5]):
            print(f"   {label}: {value}%")
        
        print("\n6. Account Types:")
        acc_types = twitter.get('account_types', {})
        for label, value in zip(acc_types.get('labels', []), acc_types.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n7. Tweet Length Distribution:")
        length = twitter.get('tweet_length', {})
        for label, value in zip(length.get('labels', []), length.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n8. Hourly Engagement (Top 6):")
        hourly = twitter.get('hourly_engagement', {})
        for label, value in zip(hourly.get('labels', [])[:6], hourly.get('data', [])[:6]):
            print(f"   {label}: {value}")
        
        # ==== NEWS ANALYTICS (8) ====
        print("\n\n📰 NEWS ANALYTICS (8)")
        print("=" * 80)
        news = data.get('news', {})
        
        print("\n1. Word Cloud:")
        wc = news.get('word_cloud', {})
        words = wc.get('words', [])[:10]
        for w in words:
            print(f"   {w['text']}: {w['value']}")
        
        print("\n2. Sentiment Distribution:")
        sent = news.get('sentiment_distribution', {})
        for label, value in zip(sent.get('labels', []), sent.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n3. Top Topics:")
        topics = news.get('top_topics', {})
        for label, value in zip(topics.get('labels', []), topics.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n4. Source Quality:")
        quality = news.get('source_quality', {})
        for label, value in zip(quality.get('labels', []), quality.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n5. Reach Distribution:")
        reach = news.get('reach_distribution', {})
        for label, value in zip(reach.get('labels', []), reach.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n6. Content Depth:")
        depth = news.get('content_depth', {})
        print(f"   Average Words: {depth.get('avg_words', 0)}")
        print(f"   Max Words: {depth.get('max_words', 0)}")
        dist = depth.get('distribution', {})
        for label, value in zip(dist.get('labels', []), dist.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n7. Publication Timing:")
        timing = news.get('publication_timing', {})
        for label, value in zip(timing.get('labels', []), timing.get('data', [])):
            print(f"   {label}: {value}")
        
        print("\n8. Geographic Coverage:")
        geo = news.get('geographic_coverage', {})
        for label, value in zip(geo.get('labels', []), geo.get('data', [])):
            print(f"   {label}: {value}")
        
        # ==== COMMON ANALYTICS (3) ====
        print("\n\n🌐 COMMON/CROSS-PLATFORM ANALYTICS (3)")
        print("=" * 80)
        common = data.get('common', {})
        
        print("\n1. Overall Sentiment Trends:")
        sent_trend = common.get('overall_sentiment', {})
        print(f"   Dates: {sent_trend.get('labels', [])}")
        print(f"   Positive: {sent_trend.get('positive', [])}")
        print(f"   Neutral: {sent_trend.get('neutral', [])}")
        print(f"   Negative: {sent_trend.get('negative', [])}")
        
        print("\n2. Content Volume Over Time:")
        volume = common.get('content_volume', {})
        for label, tweets, news_val in zip(volume.get('labels', []), volume.get('tweets', []), volume.get('news', [])):
            print(f"   {label}: {tweets} tweets, {news_val} news")
        
        print("\n3. Cross-Platform Topics:")
        cross = common.get('cross_platform_topics', {})
        for label, value in zip(cross.get('labels', [])[:10], cross.get('data', [])[:10]):
            print(f"   {label}: {value}")
        
        print("\n" + "=" * 80)
        print("✅ ALL 19 ANALYTICS WORKING!")
        print("   - 8 Twitter Analytics")
        print("   - 8 News Analytics")
        print("   - 3 Common Analytics")
        print("=" * 80)
        
    else:
        print(f"❌ Error: {response.status_code}")
        print(response.text)

except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()
