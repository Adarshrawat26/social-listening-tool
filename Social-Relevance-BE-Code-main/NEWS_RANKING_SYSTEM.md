# News Article Reach-Based Ranking System

## Overview
Google News articles are now ranked by an intelligent **Reach Score (0-100)** that combines multiple factors to estimate an article's potential impact and relevance.

## Ranking Components

### 1. Sentiment Intensity (0-40 points)
- **What it measures**: How strong the sentiment is (positive or negative)
- **Why it matters**: Articles with strong emotional content tend to get more engagement
- **Calculation**: Uses TextBlob sentiment analysis
  - Strong positive sentiment (+0.8 polarity) = 32+ points
  - Strong negative sentiment (-0.8 polarity) = 32+ points
  - Neutral sentiment (0.0 polarity) = 0 points
- **Example**: "Devastating drought destroys crops" scores higher than "Farmers receive aid"

### 2. Keyword Relevance (0-30 points)
- **What it measures**: How focused the article is on the searched topic
- **Why it matters**: More mentions = more relevant to the search query
- **Calculation**: 
  - Title keyword mentions (3x weight)
  - Content keyword mentions (1x weight)
  - Keyword density per 100 words
- **Example**: Article with "farmers" in title + 5 mentions in content scores ~25 points

### 3. Article Depth (0-20 points)
- **What it measures**: How comprehensive and detailed the article is
- **Why it matters**: Longer articles indicate thorough coverage and higher journalistic effort
- **Calculation**:
  - 0-500 chars: 0-5 points
  - 500-1500 chars: 5-15 points
  - 1500+ chars: 15-20 points
- **Example**: 2000-char in-depth analysis scores 18 points vs 300-char brief scoring 3 points

### 4. Recency (0-10 points)
- **What it measures**: How fresh the news is
- **Why it matters**: Recent articles are more timely and relevant
- **Calculation**:
  - 0-1 day old: 10 points
  - 1-7 days old: 7-10 points (decay 0.5/day)
  - 7-30 days old: 3-7 points (decay 0.17/day)
  - 30+ days old: 0-3 points (decay 0.01/day)
- **Example**: Today's article scores 10 points, 2-week-old article scores 5 points

## Total Reach Score

**Formula**: `Reach Score = Sentiment + Relevance + Depth + Recency`

**Range**: 0-100 points

**Interpretation**:
- **60-100 (High Reach)**: Strong sentiment, highly relevant, comprehensive, recent
  - Color: Green gradient badge
  - Example: "Chhattisgarh Farmers Protest Government Policy" with 2000 chars, published today
  
- **40-59 (Medium Reach)**: Moderate scores across multiple factors
  - Color: Orange gradient badge
  - Example: Week-old article about regional farmers with moderate coverage
  
- **0-39 (Low Reach)**: Lower scores in most categories
  - Color: Gray gradient badge
  - Example: Brief mention of farmers in older news article

## Examples from Test Data

### Top Ranked Article (52.32 points)
```
Title: International Trade Fair for farmers from tomorrow in Bengaluru
- Sentiment: 9.3 (positive but not extreme)
- Relevance: 30.0 (keyword "farmers" in title + multiple mentions)
- Depth: 3.0 (brief article)
- Recency: 10.0 (published today)
```

### Medium Ranked Article (47.76 points)
```
Title: EU Farmers Win, Indian Farmers Lift The Burden Of FTA?
- Sentiment: 12.9 (questioning tone, moderate intensity)
- Relevance: 4.9 (fewer keyword matches)
- Depth: 19.9 (comprehensive analysis)
- Recency: 10.0 (published today)
```

## Dashboard Display

### Visual Indicators
- **Badge Color**: Green (high), Orange (medium), Gray (low)
- **Score Display**: Shows total reach score (e.g., "📊 52.3")
- **Tooltip**: Hover to see breakdown of all 4 components

### Sorting
- Articles automatically sorted by reach score (highest first)
- Top 10 articles displayed in dashboard
- Updates dynamically when searching hashtags

## API Response Format

```json
{
  "news": [
    {
      "title": "Article Title",
      "content": "Article content...",
      "url": "https://...",
      "keyword": "farmers",
      "reach_score": 52.32,
      "scores": {
        "sentiment": 9.3,
        "relevance": 30.0,
        "depth": 3.0,
        "recency": 10.0
      }
    }
  ]
}
```

## Benefits Over Simple Recency Sorting

### Before (Recency Only)
- ❌ Recent but irrelevant articles ranked high
- ❌ Important older articles buried
- ❌ Brief mentions ranked same as in-depth coverage
- ❌ No consideration of content quality

### After (Reach-Based Ranking)
- ✅ Most impactful articles surface first
- ✅ Balances timeliness with relevance
- ✅ Rewards comprehensive journalism
- ✅ Surfaces emotionally resonant content that drives engagement

## Technical Implementation

**File**: `dashboard/news_ranker.py`
- `NewsRanker` class with 4 scoring methods
- `rank_news_articles()` convenience function
- TextBlob integration for sentiment analysis
- Django timezone-aware date handling

**Updated Files**:
- `dashboard/views.py`: Uses `rank_news_articles()` in GetTopContentView
- `dashboard/templates/dashboard/index.html`: Displays scores with color-coded badges

**Dependencies**:
- `textblob==0.18.0.post0` (already in requirements.txt)
- Django ORM for efficient querying

## Future Enhancements

Potential additions:
1. **Source Authority Score**: Rank by news source credibility
2. **Social Signals**: Integrate actual share counts when available
3. **Geographic Relevance**: Boost Chhattisgarh-specific sources
4. **Topic Clustering**: Group similar stories, rank by cluster size
5. **User Feedback**: Learn from which articles users click
6. **Time-of-Day Adjustment**: Account for news cycle timing

## Testing

Run `python test_ranking.py` to see:
- API response with reach scores
- Top 3 articles with score breakdowns
- Verification that ranking system works

Expected output: Articles sorted by total reach score, showing all 4 component scores.
