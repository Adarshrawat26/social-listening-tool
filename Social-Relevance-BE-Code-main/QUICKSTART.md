# ⚡ QUICK START - Copy & Paste These Commands

## 🚀 First Time Setup (Run Once)

```powershell
# Step 1: Activate conda environment
conda activate social_env

# Step 2: Install dependencies
pip install -r requirements.txt

# Step 3: Download NLTK data (required for sentiment analysis)
python -c "import nltk; nltk.download('brown'); nltk.download('punkt')"

# Step 4: Create .env file
copy .env.example .env

# Step 5: Generate Django secret key
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
# ↑ Copy the output and paste it in .env as SECRET_KEY

# Step 6: Edit .env file (add your keys)
notepad .env

# Step 7: Setup database
python manage.py makemigrations
python manage.py migrate

# Step 8: Create admin user (optional)
python manage.py createsuperuser
```

---

## ▶️ Every Time You Want to Run

```powershell
# Activate environment
conda activate social_env

# Run server
python manage.py runserver
```

**Server will start at:** http://127.0.0.1:8000/

---

## 🧪 Test the API

### Browser Tests:

```
http://127.0.0.1:8000/news/Chhattisgarh%20farmers/
http://127.0.0.1:8000/news/poverty/
http://127.0.0.1:8000/admin/
```

### PowerShell Tests:

```powershell
# Test news scraping
Invoke-WebRequest -Uri "http://127.0.0.1:8000/news/poverty/" | Select-Object -ExpandProperty Content

# Test dashboard (POST request)
$body = @{
    keywords = @("poverty", "farmers", "protest")
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://127.0.0.1:8000/news/dashboard/" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body | Select-Object -ExpandProperty Content
```

---

## 🔑 Where to Get API Keys

### 1. SECRET_KEY (FREE - Generate locally)
```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### 2. RAPIDAPI_KEY (FREE tier available)
1. Go to: https://rapidapi.com/auth/sign-up
2. Sign up (free account)
3. Subscribe to **Twitter154 API** (free plan)
4. Go to: https://rapidapi.com/developer/security
5. Copy your API key
6. Paste in `.env` file

---

## 📝 Your .env File Should Look Like This:

```env
SECRET_KEY=django-insecure-a8f#k2m$9vp@3h&xn4w*1g!r5s...
RAPIDAPI_KEY=97fbea618cmsh880a72edb8fd6abp1c89dbjsn7f9cc8da63d2
```

---

## ✅ Verify Installation

```powershell
# Activate environment
conda activate social_env

# Check all imports work
python -c "import django, selenium, textblob, pandas, newspaper; print('✅ All packages working!')"

# Check Django
python manage.py check

# Check NLTK data
python -c "import nltk; nltk.data.find('tokenizers/punkt'); print('✅ NLTK data ready!')"
```

---

## 🎯 API Endpoints Available

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/news/<keyword>/` | GET | Scrape news + get KPIs |
| `/news/kpis/<keyword>/` | GET | Get KPIs for stored data |
| `/news/dashboard/` | POST | Multi-keyword dashboard |
| `/admin/` | GET | Admin panel |

---

## 🐛 Common Issues & Fixes

### Issue: "ModuleNotFoundError"
```powershell
conda activate social_env
pip install -r requirements.txt --force-reinstall
```

### Issue: "ChromeDriver not found"
```powershell
conda activate social_env
pip install webdriver-manager --upgrade
```

### Issue: "NLTK data not found"
```powershell
python -c "import nltk; nltk.download('all')"
```

### Issue: "django.core.exceptions.ImproperlyConfigured"
```powershell
# Make sure .env file exists with SECRET_KEY
notepad .env
```

---

## 📊 Expected Response Format

```json
{
  "keyword": "poverty",
  "scraped_at": "2026-02-05T15:30:00",
  "total_count": 75,
  "articles": [...],
  "kpis": {
    "positive_narrative_index": {
      "score": 32.5,
      "positive_count": 24,
      "total_count": 75
    },
    "negative_narrative_index": {
      "score": 45.3,
      "negative_count": 34,
      "total_count": 75
    },
    "issue_intensity_score": {
      "score": 68.2
    },
    "governance_risk_score": {
      "score": 71.5,
      "risk_level": "high"
    },
    "top_emerging_issues": [
      {"issue": "unemployment", "mention_count": 45},
      {"issue": "inflation", "mention_count": 38}
    ]
  }
}
```

---

## 🎉 You're Ready!

**That's it!** You now have:
- ✅ Google News scraping (no API key!)
- ✅ Sentiment analysis (TextBlob - free!)
- ✅ All 9 KPIs calculated
- ✅ Database storage
- ✅ REST API ready for dashboard

**Total cost: $0** (using free tiers)

**Next:** Provide Twitter scraping code and I'll integrate it!

---

## 💡 Pro Tips

1. **Always activate conda first:**
   ```powershell
   conda activate social_env
   ```

2. **Check server is running:**
   ```powershell
   # Should see: "Starting development server at http://127.0.0.1:8000/"
   ```

3. **View scraped data in admin:**
   ```
   http://127.0.0.1:8000/admin/news/newsarticle/
   ```

4. **Stop server:**
   ```
   Ctrl + C
   ```

5. **For large scrapes, increase timeout:**
   Edit `google_news_selenium_scraper.py`:
   ```python
   max_articles=200  # More articles
   max_scrolls=20    # More scrolling
   ```

---

**Need help?** Check the other documentation files:
- `README.md` - Complete guide
- `CHANGES_SUMMARY.md` - What changed
- `REQUIREMENTS_SUMMARY.md` - Quick reference

**Happy scraping! 🚀**
