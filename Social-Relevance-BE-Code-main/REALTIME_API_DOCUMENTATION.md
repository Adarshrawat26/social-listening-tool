# Chhattisgarh Social Listening Tool - Realtime API Documentation

## Overview
This document provides complete details about the Realtime Monitoring API response structure, data flow, and all features for frontend integration.

---

## API Endpoint

### POST `/dashboard/api/realtime/search/`

**Purpose:** Fetch real-time tweets and news articles for a keyword with AI-powered analytics

**Authentication:** Django CSRF token required

**Request:**
```json
{
  "keyword": "poverty"
}
```

**Note:** The system automatically appends " Chhattisgarh" to all keyword searches to maintain regional focus.

---

## Complete Response Structure

The API returns a comprehensive JSON object with 4 main sections:

```json
{
  "success": true,
  "keyword": "poverty",
  "twitter": { ... },
  "news": { ... },
  "analytics": { ... }
}
```

---

## 1. Twitter Data Section

### Structure:
```json
"twitter": {
  "success": true,
  "tweets": [ ... array of tweet objects ... ],
  "stats": {
    "saved": 4,
    "duplicates": 16,
    "total": 20
  },
  "keyword": "poverty"
}
```

### Tweet Object Schema:

Each tweet in the `tweets` array contains:

```json
{
  "tweet_id": "2024133233286463849",
  "username": "apnitaiyari",
  "text": "Full tweet text content...",
  "created_at": "Wed Feb 18 14:45:44 +0000 2026",
  "retweet_count": 0,
  "favorite_count": 0,
  "reply_count": 0,
  "quote_count": 0,
  "url": "https://x.com/apnitaiyari/status/2024133233286463849",
  "scraped_at": "2026-02-19T10:06:38.783229Z",
  "search_keyword": "poverty"
}
```

### Field Descriptions:

| Field | Type | Description |
|-------|------|-------------|
| `tweet_id` | string | Unique Twitter/X tweet identifier |
| `username` | string | Twitter handle without @ symbol |
| `text` | string | Full tweet content including hashtags, mentions, URLs |
| `created_at` | string | Tweet timestamp in Twitter format (can be parsed with `new Date()`) |
| `retweet_count` | integer | Number of retweets |
| `favorite_count` | integer | Number of likes/favorites |
| `reply_count` | integer | Number of replies |
| `quote_count` | integer | Number of quote tweets |
| `url` | string | Direct link to tweet on X/Twitter |
| `scraped_at` | string | ISO timestamp when tweet was fetched |
| `search_keyword` | string | The keyword used to find this tweet |

### Stats Object:

| Field | Type | Description |
|-------|------|-------------|
| `saved` | integer | Number of NEW tweets saved to database |
| `duplicates` | integer | Number of tweets already in database |
| `total` | integer | Total tweets fetched from API |

### Typical Volumes:
- API returns up to **20 tweets** per search
- Most tweets will be duplicates on subsequent searches
- Fresh keywords return more "saved" tweets

---

## 2. News Data Section

### Structure:
```json
"news": {
  "success": true,
  "articles": [ ... array of article objects ... ],
  "stats": {
    "saved": 4,
    "duplicates": 11,
    "total": 15
  },
  "keyword": "poverty"
}
```

### Article Object Schema:

Each article in the `articles` array contains:

```json
{
  "title": "'Wrath of the police falls on poor': Chhattisgarh HC...",
  "url": "https://news.google.com/rss/articles/CBMi6gFBVV95...",
  "source": "The Indian Express",
  "keyword": "poverty",
  "content": "Short excerpt or description...",
  "publish_date": "2026-02-19T10:06:42.218752Z",
  "scraped_at": "2026-02-19T10:06:42.218753Z"
}
```

### Field Descriptions:

| Field | Type | Description |
|-------|------|-------------|
| `title` | string | News article headline |
| `url` | string | Google News RSS article URL (redirects to source) |
| `source` | string | Publisher name (e.g., "The Indian Express") |
| `keyword` | string | The keyword used to find this article |
| `content` | string | Brief article description/excerpt |
| `publish_date` | string | ISO timestamp of publication |
| `scraped_at` | string | ISO timestamp when article was fetched |

### Stats Object:
Same structure as Twitter stats.

### Typical Volumes:
- API returns up to **15 articles** per search
- Sources include major Indian news outlets

---

## 3. Analytics Section

This is the **most complex and powerful** section. It contains 7 AI-powered KPIs calculated in real-time from the fetched data.

### Structure:
```json
"analytics": {
  "keyword": "poverty",
  "timestamp": "2026-02-19T10:06:42.236378+00:00",
  "total_volume": { ... },
  "sentiment": { ... },
  "districts": { ... },
  "clusters": { ... },
  "risk": { ... },
  "engagement": { ... },
  "gap": { ... }
}
```

---

### KPI 1: Total Activity Volume

Tracks overall conversation size across platforms.

```json
"total_volume": {
  "tweets": 20,
  "news": 15,
  "total": 35,
  "message": "Total conversation size: 35 items"
}
```

**Frontend Display:**
- Show large number for `total`
- Breakdown: tweets vs news
- Use for volume gauge/chart

---

### KPI 2: Sentiment Distribution

Analyzes emotional tone using TextBlob NLP.

```json
"sentiment": {
  "positive": 3,
  "negative": 1,
  "neutral": 7,
  "positive_pct": 27,
  "negative_pct": 9,
  "neutral_pct": 64,
  "total": 11,
  "is_hostile": false,
  "message": "Sentiment is balanced"
}
```

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| `positive` | integer | Count of positive items |
| `negative` | integer | Count of negative items |
| `neutral` | integer | Count of neutral items |
| `positive_pct` | integer | Percentage (0-100) |
| `negative_pct` | integer | Percentage (0-100) |
| `neutral_pct` | integer | Percentage (0-100) |
| `is_hostile` | boolean | `true` if negative > 50% |
| `message` | string | Human-readable summary |

**Frontend Display:**
- Pie chart or bar chart for percentages
- Color coding: green (positive), red (negative), gray (neutral)
- Alert badge if `is_hostile: true`

---

### KPI 3: District Concentration Index

Shows which Chhattisgarh districts are most mentioned.

```json
"districts": {
  "top_districts": [
    {
      "district": "Raipur",
      "mentions": 15,
      "share_pct": 43
    },
    {
      "district": "Bilaspur",
      "mentions": 8,
      "share_pct": 23
    },
    {
      "district": "Durg",
      "mentions": 5,
      "share_pct": 14
    }
  ],
  "total_volume": 35,
  "message": "Poverty discussion highest in Raipur"
}
```

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| `district` | string | Chhattisgarh district name |
| `mentions` | integer | Number of times mentioned |
| `share_pct` | integer | Percentage of total volume |

**Frontend Display:**
- List of top 3 districts with bars
- Heatmap overlay on Chhattisgarh district map
- Use `share_pct` for bar width/color intensity

**All 28 Chhattisgarh Districts Tracked:**
Raipur, Bilaspur, Durg, Rajnandgaon, Korba, Raigarh, Janjgir-Champa, Surguja, Bastar, Dantewada, Kanker, Jagdalpur, Kondagaon, Narayanpur, Bijapur, Sukma, Balod, Bemetara, Baloda Bazar, Gariyaband, Jashpur, Kabirdham, Mahasamund, Mungeli, Surajpur, Balrampur, Gaurela-Pendra-Marwahi, Mohla-Manpur

---

### KPI 4: Issue Cluster Detection

Extracts recurring phrases to identify key themes.

```json
"clusters": {
  "clusters": [
    {
      "phrase": "the company",
      "frequency": 5,
      "score": 5
    },
    {
      "phrase": "the tribals",
      "frequency": 4,
      "score": 4
    },
    {
      "phrase": "and the",
      "frequency": 3,
      "score": 3
    }
  ],
  "total_phrases": 13,
  "message": "What exactly is the issue? the company"
}
```

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| `phrase` | string | Multi-word phrase (2-4 words) |
| `frequency` | integer | Number of occurrences |
| `score` | integer | Relevance score (higher = more important) |

**Frontend Display:**
- Show top 3-5 phrases
- Font size proportional to frequency
- Click to filter content by phrase

---

### KPI 5: Risk Tag Detection

Identifies sensitive keywords that may indicate crisis.

```json
"risk": {
  "risk_count": 3,
  "alert_status": "MEDIUM",
  "color": "#f39c12",
  "top_keywords": [
    {"keyword": "protest", "count": 2},
    {"keyword": "violence", "count": 1}
  ],
  "risky_items": [
    {
      "type": "tweet",
      "text": "Protest erupts in Raipur over...",
      "keywords": ["protest"]
    }
  ],
  "message": "MEDIUM risk detected with 3 sensitive mentions"
}
```

**Risk Keywords Monitored:**
- **High Risk:** violence, riot, protest, strike, clash, attack, death, fire, explosion
- **Medium Risk:** complaint, anger, frustration, issue, problem, concern
- **Social Risk:** corruption, scam, bribery, illegal

**Alert Levels:**

| Status | Risk Count | Color |
|--------|-----------|-------|
| `LOW` | 0-1 | `#27ae60` (green) |
| `MEDIUM` | 2-4 | `#f39c12` (orange) |
| `HIGH` | 5-9 | `#e67e22` (dark orange) |
| `CRITICAL` | 10+ | `#e74c3c` (red) |

**Frontend Display:**
- Large risk count with colored background
- Badge with alert_status
- List of risky keywords
- Expandable section showing risky_items

---

### KPI 6: Engagement Intensity Score

Measures social media traction and virality.

```json
"engagement": {
  "avg_engagement": 12.27,
  "total_likes": 78,
  "total_retweets": 52,
  "total_replies": 5,
  "total_tweets": 11,
  "total_engagement": 135,
  "is_trending": true,
  "message": "Issue is gaining traction!"
}
```

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| `avg_engagement` | float | Average interactions per tweet |
| `total_likes` | integer | Sum of all favorite_count |
| `total_retweets` | integer | Sum of all retweet_count |
| `total_replies` | integer | Sum of all reply_count |
| `total_tweets` | integer | Number of tweets analyzed |
| `total_engagement` | integer | Sum of likes + retweets + replies |
| `is_trending` | boolean | `true` if avg_engagement > 10 |

**Formula:**
```
avg_engagement = total_engagement / total_tweets
is_trending = avg_engagement > 10
```

**Frontend Display:**
- Show avg_engagement as score (with 1 decimal)
- Breakdown metrics with icons: ❤️ (likes), 🔄 (retweets), 💬 (replies)
- "TRENDING" badge if `is_trending: true`
- Gauge chart for engagement intensity

---

### KPI 7: Public vs Official Gap Ratio

Detects communication vacuum when public discusses but officials are silent.

```json
"gap": {
  "public_mentions": 35,
  "official_mentions": 2,
  "total_mentions": 37,
  "gap_ratio": 17.5,
  "gap_percentage": 94,
  "status": "CRITICAL",
  "color": "#e74c3c",
  "message": "Severe communication vacuum - officials mostly silent"
}
```

**Field Descriptions:**

| Field | Type | Description |
|-------|------|-------------|
| `public_mentions` | integer | Non-official tweets/news count |
| `official_mentions` | integer | Official tweets/news count |
| `total_mentions` | integer | Sum of both |
| `gap_ratio` | float | public_mentions / official_mentions |
| `gap_percentage` | integer | (public_mentions / total) × 100 |
| `status` | string | Gap severity level |
| `color` | string | Hex color for status |

**Official Accounts Tracked:**
- Twitter: ChhattisgarhCMO, CGgovt, BJP4CGState, INCChhattisgarh, DDNewsCG
- News Sources: PIB (Press Information Bureau), government press releases

**Gap Levels:**

| Status | Gap Ratio | Gap % | Color | Meaning |
|--------|-----------|-------|-------|---------|
| `BALANCED` | < 2 | < 67% | `#27ae60` (green) | Officials engaged |
| `MODERATE` | 2-5 | 67-83% | `#f39c12` (orange) | Some gap |
| `HIGH` | 5-10 | 83-90% | `#e67e22` (dark orange) | Major gap |
| `CRITICAL` | > 10 | > 90% | `#e74c3c` (red) | Severe vacuum |

**Formula:**
```
gap_ratio = public_mentions / official_mentions (if official > 0)
gap_percentage = (public_mentions / total_mentions) × 100
```

**Frontend Display:**
- Large ratio number with color coding
- Progress bar showing gap_percentage
- Status badge (CRITICAL, HIGH, etc.)
- Side-by-side comparison: Public (35) vs Official (2)

---

## 4. Error Handling

### Success Response:
```json
{
  "success": true,
  "keyword": "...",
  "twitter": { ... },
  "news": { ... },
  "analytics": { ... }
}
```

### Error Response:
```json
{
  "error": "Error message description"
}
```

**Common Errors:**
- `"Keyword is required"` - Empty keyword
- `"Failed to fetch tweets"` - API error
- `"Rate limit exceeded"` - Too many requests
- Generic exceptions returned with 500 status

---

## Data Flow & Timing

### Request Timeline:

1. **Frontend sends keyword** (e.g., "poverty")
2. **Backend fetches Twitter** (~3-7 seconds)
   - Calls twitterapi.io API
   - Query: "poverty Chhattisgarh"
   - Returns up to 20 tweets
3. **Backend pauses** (2 seconds delay to avoid rate limits)
4. **Backend fetches News** (~3-5 seconds)
   - Calls Google News RSS
   - Query: "poverty Chhattisgarh"
   - Returns up to 15 articles
5. **Backend calculates analytics** (~1 second)
   - Runs 7 KPI calculations
   - NLP sentiment analysis
   - District extraction
   - Phrase clustering
6. **Backend returns response** (total ~10-15 seconds)

### Loading States Needed:

Show loading indicator for 10-15 seconds with phases:
- "Fetching tweets..." (0-7s)
- "Fetching news..." (7-12s)
- "Analyzing data..." (12-15s)

---

## Frontend Implementation Guidelines

### 1. Search Function

```javascript
async function searchKeyword() {
  const keyword = document.getElementById('keyword-input').value.trim();
  
  if (!keyword) {
    alert('Please enter a keyword');
    return;
  }
  
  // Show loading
  document.getElementById('loading').style.display = 'block';
  document.getElementById('dashboard-content').style.display = 'none';
  
  try {
    const response = await fetch('/dashboard/api/realtime/search/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-CSRFToken': getCookie('csrftoken')
      },
      body: JSON.stringify({ keyword: keyword })
    });
    
    const data = await response.json();
    
    if (data.success) {
      updateDashboard(data);
    } else {
      alert('Error: ' + (data.error || 'Unknown error'));
    }
  } catch (error) {
    console.error('Error:', error);
    alert('Failed to fetch data. Please try again.');
  } finally {
    document.getElementById('loading').style.display = 'none';
  }
}
```

### 2. CSRF Token Helper

```javascript
function getCookie(name) {
  let cookieValue = null;
  if (document.cookie && document.cookie !== '') {
    const cookies = document.cookie.split(';');
    for (let i = 0; i < cookies.length; i++) {
      const cookie = cookies[i].trim();
      if (cookie.substring(0, name.length + 1) === (name + '=')) {
        cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
        break;
      }
    }
  }
  return cookieValue;
}
```

### 3. Display Tweets

```javascript
function displayTweets(tweets, stats) {
  const container = document.getElementById('tweets-container');
  
  if (!tweets || tweets.length === 0) {
    container.innerHTML = '<p class="empty-message">No tweets found</p>';
    return;
  }
  
  container.innerHTML = '';
  
  tweets.forEach((tweet, index) => {
    const tweetDiv = document.createElement('div');
    tweetDiv.className = 'tweet-item';
    
    // Format date
    const date = new Date(tweet.created_at);
    const formattedDate = date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      hour: '2-digit',
      minute: '2-digit'
    });
    
    // Badge for new/duplicate
    let badge = '';
    if (index < stats.saved) {
      badge = '<span class="badge badge-new">NEW</span>';
    } else if (index < (stats.saved + stats.duplicates)) {
      badge = '<span class="badge badge-duplicate">DUPLICATE</span>';
    }
    
    tweetDiv.innerHTML = `
      <div class="tweet-header">
        <div class="tweet-username">@${tweet.username} ${badge}</div>
        <div class="tweet-date">${formattedDate}</div>
      </div>
      <div class="tweet-text">${tweet.text}</div>
      <div class="tweet-engagement">
        <span>❤️ ${tweet.favorite_count}</span>
        <span>🔄 ${tweet.retweet_count}</span>
        <span>💬 ${tweet.reply_count}</span>
      </div>
      <a href="${tweet.url}" target="_blank" class="tweet-link">View on X</a>
    `;
    
    container.appendChild(tweetDiv);
  });
}
```

### 4. Display News

```javascript
function displayNews(articles, stats) {
  const container = document.getElementById('news-container');
  
  if (!articles || articles.length === 0) {
    container.innerHTML = '<p class="empty-message">No news found</p>';
    return;
  }
  
  container.innerHTML = '';
  
  articles.forEach((article, index) => {
    const articleDiv = document.createElement('div');
    articleDiv.className = 'news-item';
    
    let badge = '';
    if (index < stats.saved) {
      badge = '<span class="badge badge-new">NEW</span>';
    }
    
    articleDiv.innerHTML = `
      <div class="news-header">
        <div class="news-source">${article.source} ${badge}</div>
      </div>
      <div class="news-title">${article.title}</div>
      <div class="news-content">${article.content.substring(0, 150)}...</div>
      <a href="${article.url}" target="_blank" class="news-link">Read More</a>
    `;
    
    container.appendChild(articleDiv);
  });
}
```

### 5. Update Analytics KPIs

```javascript
function updateAnalytics(analytics) {
  // KPI 1: Total Volume
  document.getElementById('total-volume').textContent = analytics.total_volume.total;
  document.getElementById('total-tweets').textContent = analytics.total_volume.tweets;
  document.getElementById('total-news').textContent = analytics.total_volume.news;
  
  // KPI 2: Sentiment
  document.getElementById('sentiment-positive').textContent = analytics.sentiment.positive_pct + '%';
  document.getElementById('sentiment-negative').textContent = analytics.sentiment.negative_pct + '%';
  document.getElementById('sentiment-neutral').textContent = analytics.sentiment.neutral_pct + '%';
  
  // KPI 3: Districts
  const districtsList = document.getElementById('districts-list');
  districtsList.innerHTML = analytics.districts.top_districts.map((d, i) => `
    <div class="district-item">
      <div class="district-name">${i + 1}. ${d.district}</div>
      <div class="district-mentions">${d.mentions}</div>
      <div class="district-share">${d.share_pct}%</div>
    </div>
  `).join('');
  
  // KPI 4: Clusters
  const clustersList = document.getElementById('clusters-list');
  clustersList.innerHTML = analytics.clusters.clusters.map((c, i) => `
    <div class="cluster-item">
      <div class="cluster-phrase">"${c.phrase}"</div>
      <div class="cluster-frequency">${c.frequency}</div>
    </div>
  `).join('');
  
  // KPI 5: Risk
  document.getElementById('risk-count').textContent = analytics.risk.risk_count;
  document.getElementById('risk-status').textContent = analytics.risk.alert_status;
  document.getElementById('risk-count').style.color = analytics.risk.color;
  
  // KPI 6: Engagement
  document.getElementById('engagement-score').textContent = analytics.engagement.avg_engagement.toFixed(1);
  document.getElementById('engagement-likes').textContent = analytics.engagement.total_likes;
  document.getElementById('engagement-retweets').textContent = analytics.engagement.total_retweets;
  document.getElementById('engagement-replies').textContent = analytics.engagement.total_replies;
  
  if (analytics.engagement.is_trending) {
    document.getElementById('trending-badge').style.display = 'inline';
  }
  
  // KPI 7: Gap
  document.getElementById('gap-ratio').textContent = analytics.gap.gap_ratio.toFixed(1);
  document.getElementById('gap-public').textContent = analytics.gap.public_mentions;
  document.getElementById('gap-official').textContent = analytics.gap.official_mentions;
  document.getElementById('gap-status').textContent = analytics.gap.status;
  document.getElementById('gap-ratio').style.color = analytics.gap.color;
}
```

---

## UI/UX Recommendations

### Color Palette (from Current Design):

```css
:root {
  --primary: #E95C2B;           /* Brand orange */
  --success: #059669;           /* Green for positive */
  --warning: #D97706;           /* Orange for medium */
  --danger: #DC2626;            /* Red for negative/critical */
  --info: #3B82F6;              /* Blue for info */
  --bg: #F8F9FA;                /* Light gray background */
  --card-bg: #FFFFFF;           /* White cards */
  --border: #E5E7EB;            /* Gray borders */
  --text-primary: #111827;      /* Dark text */
  --text-secondary: #6B7280;    /* Gray text */
}
```

### Layout Structure:

1. **Search Section** (top)
   - Keyword input
   - Search button
   - Current keyword display

2. **KPI Grid** (7 cards in 2 rows)
   - Row 1: Volume, Sentiment, Districts, Clusters
   - Row 2: Risk, Engagement, Gap

3. **Content Feeds** (2 columns)
   - Left: Fetched Tweets
   - Right: Fetched News

### Responsive Design:
- Desktop: 2-column grid for KPIs
- Tablet: 1-column stacked
- Mobile: Single column, collapsible KPIs

---

## Performance Considerations

### Caching Strategy:
- **Don't cache API responses** - data is real-time
- Cache static assets (CSS, JS, logos)
- Use browser session storage for current keyword

### Optimization Tips:
1. Show loading skeleton for KPIs
2. Lazy load news images if added
3. Implement virtual scrolling for large tweet lists
4. Debounce search input if implementing auto-search

### Rate Limiting:
- Twitter API: ~1 request per 5 seconds
- News API: No strict limits (RSS-based)
- Backend adds 2-second delay between requests
- Frontend should prevent rapid re-searches

---

## Testing Recommendations

### Test Keywords:

| Keyword | Expected Result |
|---------|----------------|
| `poverty` | High volume, mixed sentiment, multiple districts |
| `education` | Moderate volume, mostly positive |
| `health` | High volume, mentions hospitals, health centers |
| `corruption` | High risk, negative sentiment |
| `development` | Positive sentiment, government mentions |
| `raipur` | District-focused, high volume |

### Edge Cases to Test:

1. **Empty keyword** → Error message
2. **No results** → Empty state UI
3. **API timeout** → Error handling
4. **Rate limit hit** → Retry logic
5. **Very long keyword** → Truncation
6. **Special characters** → Sanitization

---

## Integration Checklist for New Frontend

- [ ] Set up Django CSRF token handling
- [ ] Implement search form with validation
- [ ] Create loading states (3 phases)
- [ ] Build 7 KPI display cards
- [ ] Implement tweet list rendering
- [ ] Implement news list rendering
- [ ] Add error handling and toast notifications
- [ ] Style with color palette
- [ ] Test all 7 analytics KPIs
- [ ] Implement responsive design
- [ ] Add refresh functionality
- [ ] Test edge cases
- [ ] Performance optimization

---

## Backend API Details

### Django View: `RealTimeSearchView`
**File:** `dashboard/views.py` (lines 1143-1174)

### Twitter Scraper: `fetch_realtime_tweets()`
**File:** `twitter/realtime_twitter_scraper.py`
**API:** twitterapi.io
**Rate Limit:** Free tier ~200 requests/day

### News Scraper: `fetch_realtime_news()`
**File:** `news/realtime_news_scraper.py`
**Source:** Google News RSS (no API key needed)

### Analytics Calculator: `RealTimeAnalytics`
**File:** `dashboard/realtime_analytics.py`
**Dependencies:** TextBlob (sentiment), NLTK (NLP)

---

## Environment Variables Required

```bash
# .env file
TWITTER_API_KEY=your_twitterapi_io_key_here
```

**Note:** News scraper doesn't need API keys (uses public RSS)

---

## Sample Full Response (Real Data)

```json
{
  "success": true,
  "keyword": "company",
  "twitter": {
    "success": true,
    "tweets": [
      {
        "tweet_id": "2023669053932663051",
        "username": "Docuwallah",
        "text": "Vedanta is causing havoc on local residents of Korba, Chhattisgarh...",
        "created_at": "Tue Feb 17 08:01:15 +0000 2026",
        "retweet_count": 18,
        "favorite_count": 31,
        "reply_count": 0,
        "quote_count": 1,
        "url": "https://x.com/Docuwallah/status/2023669053932663051",
        "scraped_at": "2026-02-19T10:06:38.783229Z",
        "search_keyword": "company"
      }
      // ... 19 more tweets
    ],
    "stats": {
      "saved": 0,
      "duplicates": 20,
      "total": 20
    },
    "keyword": "company"
  },
  "news": {
    "success": true,
    "articles": [
      {
        "title": "Chhattisgarh govt allots land to company for semiconductor plant",
        "url": "https://news.google.com/rss/articles/...",
        "source": "Business Standard",
        "keyword": "company",
        "content": "Chhattisgarh govt allots land to company for semiconductor material plant",
        "publish_date": "2026-02-19T10:06:42.218800Z",
        "scraped_at": "2026-02-19T10:06:42.218801Z"
      }
      // ... 14 more articles
    ],
    "stats": {
      "saved": 0,
      "duplicates": 15,
      "total": 15
    },
    "keyword": "company"
  },
  "analytics": {
    "keyword": "company",
    "timestamp": "2026-02-19T10:06:42.236378+00:00",
    "total_volume": {
      "tweets": 11,
      "news": 0,
      "total": 11,
      "message": "Total conversation size: 11 items"
    },
    "sentiment": {
      "positive": 3,
      "negative": 1,
      "neutral": 7,
      "positive_pct": 27,
      "negative_pct": 9,
      "neutral_pct": 64,
      "total": 11,
      "is_hostile": false,
      "message": "Sentiment is balanced"
    },
    "districts": {
      "top_districts": [
        {"district": "Raipur", "mentions": 3, "share_pct": 27},
        {"district": "Korba", "mentions": 1, "share_pct": 9}
      ],
      "total_volume": 11,
      "message": "company discussion highest in Raipur"
    },
    "clusters": {
      "clusters": [
        {"phrase": "the company", "frequency": 5, "score": 5},
        {"phrase": "the tribals", "frequency": 4, "score": 4}
      ],
      "total_phrases": 13,
      "message": "What exactly is the issue? the company"
    },
    "risk": {
      "risk_count": 1,
      "alert_status": "LOW",
      "color": "#27ae60",
      "top_keywords": [{"keyword": "protest", "count": 1}],
      "risky_items": [
        {
          "type": "tweet",
          "text": "Vedanta is causing havoc on local residents...",
          "keywords": ["protest"]
        }
      ],
      "message": "LOW risk detected with 1 sensitive mentions"
    },
    "engagement": {
      "avg_engagement": 12.27,
      "total_likes": 78,
      "total_retweets": 52,
      "total_replies": 5,
      "total_tweets": 11,
      "total_engagement": 135,
      "is_trending": true,
      "message": "Issue is gaining traction!"
    },
    "gap": {
      "public_mentions": 11,
      "official_mentions": 0,
      "total_mentions": 11,
      "gap_ratio": 1.0,
      "gap_percentage": 100,
      "status": "CRITICAL",
      "color": "#e74c3c",
      "message": "Severe communication vacuum - officials silent"
    }
  }
}
```

---

## Contact & Support

For questions about the API or data format, refer to:
- **Backend Code:** `dashboard/views.py` (RealTimeSearchView)
- **Analytics Logic:** `dashboard/realtime_analytics.py`
- **Scraper Code:** `twitter/realtime_twitter_scraper.py`, `news/realtime_news_scraper.py`

---

**Document Version:** 1.0  
**Last Updated:** February 19, 2026  
**Compatible with:** Django 5.0.4, DRF 3.15.1
