"""
Real-Time Analytics for Monitoring Dashboard
KPI calculations for keyword deep-dive
"""

from datetime import datetime, timedelta
from django.db.models import Count, Sum, Avg, Q
from django.utils import timezone
from twitter.models import Tweet
from news.models import NewsArticle
import re
from collections import Counter


class RealTimeAnalytics:
    """
    Analytics engine for real-time monitoring dashboard
    """
    
    def __init__(self, keyword):
        self.keyword = keyword
        self.keyword_variations = self._get_keyword_variations(keyword)
    
    def _get_keyword_variations(self, keyword):
        """Generate keyword variations for better matching"""
        variations = [
            keyword.lower(),
            keyword.upper(),
            keyword.capitalize()
        ]
        return variations
    
    def get_live_mention_count(self):
        """
        KPI 1: Live Mention Count
        Count of keyword mentions in tweets (last 24 hours)
        
        Returns:
            dict: Mention statistics
        """
        last_24h = timezone.now() - timedelta(hours=24)
        
        # Build query filter for keyword
        query = Q()
        for variation in self.keyword_variations:
            query |= Q(text__icontains=variation)
        
        # Count tweets mentioning keyword
        recent_tweets = Tweet.objects.filter(
            scraped_at__gte=last_24h
        ).filter(query)
        
        total_mentions = recent_tweets.count()
        
        # Calculate human reach (total engagement / mentions)
        total_engagement = recent_tweets.aggregate(
            total_engagement=Sum('favorite_count') + Sum('retweet_count') + Sum('reply_count')
        )['total_engagement'] or 0
        
        # Estimate human reach (filter bot-like patterns)
        human_tweets = recent_tweets.exclude(
            Q(username__icontains='bot') | 
            Q(text__regex=r'(🤖|bot|automated)')
        )
        
        return {
            'total_mentions': total_mentions,
            'human_mentions': human_tweets.count(),
            'total_engagement': total_engagement,
            'bot_filtered': total_mentions - human_tweets.count(),
            'trend': 'rising' if total_mentions > 10 else 'stable'
        }
    
    def get_emotion_polarity(self):
        """
        KPI 2: Current Emotion Polarity
        Analyze sentiment of keyword-related tweets
        
        Returns:
            dict: Sentiment analysis results
        """
        # Get recent tweets with keyword
        query = Q()
        for variation in self.keyword_variations:
            query |= Q(text__icontains=variation)
        
        recent_tweets = Tweet.objects.filter(query).order_by('-scraped_at')[:100]
        
        if not recent_tweets.exists():
            return {
                'polarity': 0,
                'sentiment': 'neutral',
                'percentage': 50,
                'sample_size': 0
            }
        
        # Simple sentiment analysis based on keywords
        positive_words = ['good', 'great', 'excellent', 'happy', 'best', 'love', 'wonderful', 'awesome', 'progress', 'development']
        negative_words = ['bad', 'worst', 'terrible', 'hate', 'poor', 'sad', 'angry', 'corruption', 'problem', 'crisis']
        
        sentiment_scores = []
        
        for tweet in recent_tweets:
            text_lower = tweet.text.lower()
            
            # Count positive and negative words
            positive_count = sum(1 for word in positive_words if word in text_lower)
            negative_count = sum(1 for word in negative_words if word in text_lower)
            
            # Calculate sentiment score (-1 to 1)
            if positive_count + negative_count > 0:
                score = (positive_count - negative_count) / (positive_count + negative_count)
            else:
                score = 0
            
            sentiment_scores.append(score)
        
        # Calculate average polarity
        avg_polarity = sum(sentiment_scores) / len(sentiment_scores) if sentiment_scores else 0
        
        # Convert to percentage (0-100, where 50 is neutral)
        percentage = int((avg_polarity + 1) * 50)
        
        # Determine sentiment label
        if avg_polarity > 0.2:
            sentiment = 'positive'
        elif avg_polarity < -0.2:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'
        
        return {
            'polarity': round(avg_polarity, 2),
            'sentiment': sentiment,
            'percentage': percentage,
            'sample_size': len(sentiment_scores)
        }
    
    def get_originator_echo_map(self):
        """
        KPI 3: Originator & Echo Map
        Identify who started the conversation and who echoed it
        
        Returns:
            dict: Network map data
        """
        query = Q()
        for variation in self.keyword_variations:
            query |= Q(text__icontains=variation)
        
        recent_tweets_queryset = Tweet.objects.filter(query).order_by('scraped_at')
        recent_tweets = list(recent_tweets_queryset[:50])
        
        if not recent_tweets:
            return {
                'originator': None,
                'top_influencers': [],
                'network_size': 0
            }
        
        # Find originator (earliest tweet)
        originator = recent_tweets[0]
        
        # Find top influencers (most engagement) - sort in Python
        sorted_influencers = sorted(
            recent_tweets,
            key=lambda t: (t.favorite_count + t.retweet_count),
            reverse=True
        )[:5]
        
        top_influencers = []
        for tweet in sorted_influencers:
            engagement = tweet.favorite_count + tweet.retweet_count + tweet.reply_count
            top_influencers.append({
                'username': tweet.username,
                'tweet_id': tweet.tweet_id,
                'engagement': engagement,
                'role': 'originator' if tweet.tweet_id == originator.tweet_id else 'amplifier'
            })
        
        return {
            'originator': {
                'username': originator.username,
                'tweet_id': originator.tweet_id,
                'created_at': originator.created_at,
                'engagement': originator.favorite_count + originator.retweet_count
            },
            'top_influencers': top_influencers,
            'network_size': len(recent_tweets)
        }
    
    def get_content_archetype_breakdown(self):
        """
        KPI 4: Content Archetype Breakdown
        Categorize content types (meme, news, rant, etc.)
        
        Returns:
            dict: Content type distribution
        """
        query = Q()
        for variation in self.keyword_variations:
            query |= Q(text__icontains=variation)
        
        recent_tweets = Tweet.objects.filter(query)[:100]
        
        if not recent_tweets.exists():
            return {
                'news': 0,
                'meme': 0,
                'rant': 0,
                'question': 0,
                'other': 0
            }
        
        categories = {'news': 0, 'meme': 0, 'rant': 0, 'question': 0, 'other': 0}
        
        for tweet in recent_tweets:
            text = tweet.text.lower()
            
            # Classify based on patterns
            if any(word in text for word in ['http', 'news', 'report', 'article', 'breaking']):
                categories['news'] += 1
            elif any(char in text for char in ['😂', '🤣', 'lol', 'haha']) or 'meme' in text:
                categories['meme'] += 1
            elif '?' in text or any(word in text for word in ['how', 'why', 'what', 'when', 'where']):
                categories['question'] += 1
            elif any(word in text for word in ['angry', 'hate', 'worst', 'terrible', 'disgusted']):
                categories['rant'] += 1
            else:
                categories['other'] += 1
        
        total = sum(categories.values())
        
        # Convert to percentages
        percentages = {k: int((v / total) * 100) if total > 0 else 0 for k, v in categories.items()}
        
        return percentages
    
    def get_automated_response_playbook(self):
        """
        KPI 5: Automated Response Playbook
        Generate mitigation options based on sentiment and engagement
        
        Returns:
            list: Response options
        """
        emotion = self.get_emotion_polarity()
        mentions = self.get_live_mention_count()
        
        playbook = []
        
        # Option A: Fact-check (for negative sentiment)
        if emotion['sentiment'] == 'negative':
            playbook.append({
                'option': 'A',
                'title': 'Issue Fact-Check',
                'description': f'Counter negative sentiment about "{self.keyword}" with verified facts',
                'action': 'Deploy official statement clarifying misinformation',
                'urgency': 'high' if mentions['total_mentions'] > 20 else 'medium'
            })
        
        # Option B: Monitor (for neutral/low engagement)
        if mentions['total_mentions'] < 10:
            playbook.append({
                'option': 'B',
                'title': 'Continue Monitoring',
                'description': 'Low engagement detected - maintain surveillance',
                'action': 'No immediate action needed - track for 24 hours',
                'urgency': 'low'
            })
        
        # Option C: Engage (for positive sentiment or questions)
        if emotion['sentiment'] in ['positive', 'neutral']:
            playbook.append({
                'option': 'C',
                'title': 'Proactive Engagement',
                'description': f'Amplify positive conversation about "{self.keyword}"',
                'action': 'Share success stories and engage with community',
                'urgency': 'medium'
            })
        
        # If no options, add default
        if not playbook:
            playbook.append({
                'option': 'D',
                'title': 'Standard Response',
                'description': 'Acknowledge and provide information',
                'action': 'Issue standard informational response',
                'urgency': 'low'
            })
        
        return playbook
    
    def get_reputation_risk_score(self):
        """
        KPI 6: Reputation Risk Score
        Calculate risk score (0-100) based on influencer involvement
        
        Returns:
            dict: Risk assessment
        """
        echo_map = self.get_originator_echo_map()
        emotion = self.get_emotion_polarity()
        mentions = self.get_live_mention_count()
        
        risk_score = 0
        
        # Factor 1: Negative sentiment (0-30 points)
        if emotion['sentiment'] == 'negative':
            risk_score += 30
        elif emotion['sentiment'] == 'neutral':
            risk_score += 15
        
        # Factor 2: High mention count (0-30 points)
        if mentions['total_mentions'] > 50:
            risk_score += 30
        elif mentions['total_mentions'] > 20:
            risk_score += 20
        elif mentions['total_mentions'] > 10:
            risk_score += 10
        
        # Factor 3: Influencer engagement (0-40 points)
        top_influencer_engagement = 0
        if echo_map['top_influencers']:
            top_influencer_engagement = echo_map['top_influencers'][0]['engagement']
        
        if top_influencer_engagement > 1000:
            risk_score += 40
        elif top_influencer_engagement > 500:
            risk_score += 25
        elif top_influencer_engagement > 100:
            risk_score += 15
        
        # Determine risk level
        if risk_score >= 70:
            risk_level = 'critical'
        elif risk_score >= 40:
            risk_level = 'high'
        elif risk_score >= 20:
            risk_level = 'medium'
        else:
            risk_level = 'low'
        
        return {
            'score': min(risk_score, 100),  # Cap at 100
            'level': risk_level,
            'factors': {
                'sentiment': emotion['sentiment'],
                'mentions': mentions['total_mentions'],
                'top_influencer_reach': top_influencer_engagement
            }
        }
    
    def get_complete_dashboard_data(self):
        """
        Get all KPIs for the dashboard
        
        Returns:
            dict: Complete dashboard data
        """
        return {
            'keyword': self.keyword,
            'timestamp': timezone.now().isoformat(),
            'kpis': {
                'live_mention_count': self.get_live_mention_count(),
                'emotion_polarity': self.get_emotion_polarity(),
                'originator_echo_map': self.get_originator_echo_map(),
                'content_archetype': self.get_content_archetype_breakdown(),
                'response_playbook': self.get_automated_response_playbook(),
                'reputation_risk': self.get_reputation_risk_score()
            }
        }
