# 📰 Hashtag-Driven Intelligence Dashboard Backend

## 🎯 Overview

This Django REST API scrapes news articles from Google News and provides comprehensive KPI analytics for dashboard visualization. The system analyzes sentiment and calculates governance risk scores **without requiring any paid AI APIs**.

## ✨ Key Features

- ✅ **Google News Scraping** using Selenium (No API key needed!)
- ✅ **Sentiment Analysis** using TextBlob (100% Free, No API key!)
- ✅ **Twitter Integration** (Coming soon - code to be provided)
- ✅ **KPI Dashboard Metrics**:
  - Positive Narrative Index
  - Negative Narrative Index
  - Issue Intensity Score
  - Issue Spike Alerts
  - District-wise Sentiment Heatmap
  - Share of Voice (By Issue)
  - Word Cloud Data
  - Top 5 Emerging Issues
  - Governance Risk Score

---

## 🔑 API Keys Required

### Only 2 API Keys Needed!

1. **SECRET_KEY** (Django) - FREE, Generate locally
2. **RAPIDAPI_KEY** (Twitter only) - FREE tier available

**No Google Gemini API needed!** We use TextBlob for sentiment analysis which runs locally.

---

## 🚀 Quick Start

### Step 1: Setup Environment

```bash
# Activate conda environment (ALWAYS do this first!)
conda activate social_env

# Navigate to project
cd c:\Users\vasum\Downloads\Social-Relevance-BE-Code-main\Social-Relevance-BE-Code-main

# Install dependencies
pip install -r requirements.txt
```

### Step 2: Configure API Keys

```bash
# Copy .env template
copy .env.example .env

# Generate Django secret key
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"

# Edit .env and paste the generated key
notepad .env
```

Your `.env` file:
```env
SECRET_KEY=your-generated-secret-key-here
RAPIDAPI_KEY=your-rapidapi-key-here
```

### Step 3: Initialize Database

```bash
conda activate social_env

# Create database tables
python manage.py makemigrations
python manage.py migrate

# Create admin user (optional)
python manage.py createsuperuser
```

### Step 4: Download NLTK Data (Required for TextBlob)

```bash
conda activate social_env

python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"
```

### Step 5: Run Server

```bash
conda activate social_env
python manage.py runserver
```

🎉 **Server running at**: http://127.0.0.1:8000/

---

## 📡 API Endpoints

### 1. Scrape News & Get KPIs

```
GET /news/<keyword>/
```

**Example**:
```
http://127.0.0.1:8000/news/Chhattisgarh%20farmers/
```

**Response**:
```json
{
  "keyword": "Chhattisgarh farmers",
  "scraped_at": "2026-02-05T10:30:00",
  "articles": [
    {
      "title": "Article title",
      "content": "Article content...",
      "url": "https://...",
      "publish_date": "2026-02-04",
      "authors": ["Author name"]
    }
  ],
  "total_count": 50,
  "kpis": {
    "positive_narrative_index": {
      "score": 35.5,
      "positive_count": 18,
      "total_count": 50
    },
    "negative_narrative_index": {
      "score": 42.0,
      "negative_count": 21,
      "total_count": 50
    },
    "issue_intensity_score": {
      "score": 68.5,
      "avg_negative_polarity": 0.523,
      "negative_article_count": 21
    },
    "issue_spike_alerts": {
      "spike_detected": true,
      "recent_negative_count": 12,
      "alert_level": "high"
    },
    "top_emerging_issues": [
      {"issue": "procurement", "mention_count": 45},
      {"issue": "delay", "mention_count": 38},
      {"issue": "protest", "mention_count": 32}
    ],
    "share_of_voice": {
      "Chhattisgarh farmers protest": {
        "count": 25,
        "percentage": 50.0
      }
    },
    "governance_risk_score": {
      "score": 72.5,
      "risk_level": "high"
    }
  }
}
```

### 2. Get KPIs for Stored Articles

```
GET /news/kpis/<keyword>/
```

Returns KPIs for previously scraped articles from database.

### 3. Dashboard Data (Multiple Keywords)

```
POST /news/dashboard/
Content-Type: application/json

{
  "keywords": [
    "Chhattisgarh farmers protest",
    "Chhattisgarh paddy MSP",
    "Chhattisgarh government scheme"
  ]
}
```

Returns aggregated KPIs across all keywords.

---

## 📊 KPI Metrics Explained

### 1. **Positive Narrative Index**
- Percentage of positive articles vs total
- Range: 0-100%
- Higher is better

### 2. **Negative Narrative Index**
- Percentage of negative articles vs total
- Range: 0-100%
- Lower is better

### 3. **Issue Intensity Score**
- Measures severity of negative sentiment
- Range: 0-100
- Considers both count and polarity
- Higher = More serious issues

### 4. **Issue Spike Alerts**
- Detects sudden increases in negative articles
- Alert levels: low, medium, high
- Time window: Last 24 hours (default)

### 5. **Top Emerging Issues**
- Top 5 most mentioned keywords in negative articles
- Identifies what people are complaining about

### 6. **Share of Voice**
- Distribution of articles by search query/topic
- Helps identify which issues dominate conversation

### 7. **Governance Risk Score**
- Overall risk assessment (0-100)
- Combines multiple factors:
  - Negative narrative index (40% weight)
  - Issue intensity (40% weight)
  - Spike alerts (20% weight)
- Risk levels: low, medium, high, critical

---

## 🗄️ Database Structure

### NewsArticle Model

| Field | Type | Description |
|-------|------|-------------|
| keyword | CharField | Search keyword used |
| title | CharField | Article title |
| content | TextField | Full article text |
| authors | TextField | JSON array of authors |
| publish_date | DateTimeField | When article was published |
| url | URLField | Article URL (unique) |
| scraped_at | DateTimeField | When we scraped it |

---

## 🏗️ Project Structure

```
Social-Relevance-BE-Code-main/
├── manage.py
├── requirements.txt
├── .env                           # Your API keys (create this!)
├── .env.example                   # Template
│
├── news/
│   ├── views.py                   # API endpoints
│   ├── models.py                  # Database models
│   ├── urls.py                    # URL routing
│   ├── admin.py                   # Admin interface
│   ├── google_news_selenium_scraper.py  # Selenium scraper
│   └── kpi_calculator.py          # KPI calculation logic
│
├── twitter/                        # Twitter scraping (coming soon)
│
└── socialrelevance/
    ├── settings.py                # Django settings
    └── urls.py                    # Main URL config
```

---

## 🧪 Testing the API

### Test 1: Scrape News

```bash
# Activate environment
conda activate social_env

# Start server
python manage.py runserver

# In browser or Postman
http://127.0.0.1:8000/news/Chhattisgarh%20farmers/
```

### Test 2: Check Admin Panel

```bash
# Create superuser if not done
python manage.py createsuperuser

# Visit admin
http://127.0.0.1:8000/admin/
```

---

## 🔧 Customization

### Adjust Scraping Parameters

Edit `news/views.py`:

```python
# Change max articles per scrape
articles = scrape_google_news(query=keyword, max_articles=200)  # Default: 100
```

Edit `news/google_news_selenium_scraper.py`:

```python
# Change scrolling behavior
max_scrolls=20        # Default: 12
max_articles=500      # Default: 300
```

### Adjust KPI Calculations

Edit `news/kpi_calculator.py`:

```python
# Change spike detection window
def issue_spike_alerts(self, threshold_hours=48):  # Default: 24
```

---

## 🛠️ Troubleshooting

### ChromeDriver Issues

```bash
conda activate social_env
pip install webdriver-manager --upgrade
```

### NLTK Data Missing

```bash
python -c "import nltk; nltk.download('all')"
```

### Database Errors

```bash
conda activate social_env
python manage.py makemigrations news
python manage.py migrate
```

---

## 📈 Dashboard Integration

The API returns data in a format ready for dashboard visualization:

### Example Dashboard Flow

1. User enters keyword (e.g., "#poverty")
2. Backend scrapes Google News
3. Sentiment analysis runs (TextBlob)
4. KPIs calculated
5. Data stored in database
6. Dashboard displays:
   - Sentiment graphs
   - Risk score gauges
   - Word clouds
   - Issue heatmaps
   - Timeline charts

---

## 🎨 Sample Dashboard Widgets

### Widget 1: Risk Gauge
```
Governance Risk Score: 72.5
[====🔴====    ] HIGH RISK
```

### Widget 2: Sentiment Distribution
```
Positive: 35% ████████░░░░░░░░░░░
Neutral:  23% ██████░░░░░░░░░░░░░
Negative: 42% ██████████░░░░░░░░░
```

### Widget 3: Top Issues
```
1. procurement delay (45 mentions)
2. transport problem (38 mentions)
3. protest (32 mentions)
```

---

## 🔒 Security Notes

- Never commit `.env` file
- Set `DEBUG=False` in production
- Use environment variables for all secrets
- Implement rate limiting for production
- Add authentication for sensitive endpoints

---

## 📝 Next Steps

1. ✅ Google News scraping - **DONE**
2. ✅ KPI calculation - **DONE**
3. ⏳ Twitter scraping - **Provide code**
4. ⏳ Word cloud generation endpoint
5. ⏳ District-wise heatmap data endpoint
6. ⏳ Real-time updates via WebSocket

---

## 💡 Tips

- Run scraping in background for large queries
- Cache KPIs to avoid recalculation
- Use database queries for faster KPI retrieval
- Schedule periodic scraping with Django Celery
- Export data as CSV/JSON for offline analysis

---

## 🤝 Support

For issues or questions:
1. Check the troubleshooting section
2. Verify all dependencies are installed
3. Ensure conda environment is activated
4. Check Chrome and ChromeDriver versions match

---

**Last Updated**: February 2026
**Version**: 2.0 (No AI APIs Required!)
