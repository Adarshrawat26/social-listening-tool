# 📋 Requirements Summary

## ⚙️ System Requirements

1. **Python 3.8+** with Conda environment manager
2. **Google Chrome** browser (latest version)
3. **ChromeDriver** (matching Chrome version)
4. **Conda environment**: `social_env`

---

## 🔑 Required API Keys

### 1. Google Gemini API Key
- **Get from**: https://makersuite.google.com/app/apikey
- **Purpose**: AI-powered sentiment analysis and insights generation
- **Cost**: Free tier available

### 2. RapidAPI Key
- **Get from**: https://rapidapi.com/
- **Required APIs**:
  - Twitter154 API: https://rapidapi.com/omarmhaimdat/api/twitter154
  - Google News13 API: https://rapidapi.com/roftcomp-laGmBwlWLm/api/google-news13
- **Purpose**: Twitter and Google News data fetching
- **Cost**: Free tier available (with rate limits)

### 3. Django Secret Key
- **Generate using**:
  ```bash
  python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
  ```

---

## 📦 Python Packages (from requirements.txt)

### Core Framework (6 packages)
- Django==5.0.4
- djangorestframework==3.15.1
- django-cors-headers==4.3.1
- django-rest-framework==0.1.0
- python-dotenv==1.0.0
- pydantic==2.7.1

### Web Scraping (7 packages)
- selenium==4.19.0
- beautifulsoup4==4.12.3
- newspaper3k==0.2.8
- lxml==5.2.1
- lxml_html_clean==0.1.1
- cssselect==1.2.0
- requests==2.31.0

### Google AI (7 packages)
- google-generativeai==0.5.2
- google-ai-generativelanguage==0.6.2
- google-api-core==2.18.0
- google-api-python-client==2.127.0
- google-auth==2.29.0
- google-auth-httplib2==0.2.0
- googleapis-common-protos==1.63.0

### Data Processing (5 packages)
- pandas==2.2.2
- numpy==1.26.4
- dateparser==1.2.0
- python-dateutil==2.9.0.post0
- emoji==2.14.1

### NLP & Language (3 packages)
- nltk==3.8.1
- langdetect==1.0.9
- jieba3k==0.35.1

### Various Support Libraries (40+ packages)
- See requirements.txt for complete list

**Total**: ~80 packages

---

## 🗂️ .env File Structure

```env
# Django
SECRET_KEY=your-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:5173
CORS_ALLOW_ALL_ORIGINS=True

# APIs
GOOGLE_API_KEY=your-gemini-api-key
RAPIDAPI_KEY=your-rapidapi-key
RAPIDAPI_TWITTER_HOST=twitter154.p.rapidapi.com
RAPIDAPI_NEWS_HOST=google-news13.p.rapidapi.com

# Optional
CHROMEDRIVER_PATH=
HEADLESS_BROWSER=False
DEFAULT_MIN_FOLLOWERS=2000
DEFAULT_TWEET_LIMIT=20
NEWS_DATE_RANGE=100
```

---

## 🚀 Quick Setup Commands

```bash
# 1. Create and activate conda environment
conda create -n social_env python=3.10
conda activate social_env

# 2. Install dependencies
pip install -r requirements.txt

# 3. Install ChromeDriver
conda install -c conda-forge selenium chromedriver

# 4. Setup environment file
copy .env.example .env
# Then edit .env with your API keys

# 5. Initialize database
python manage.py migrate

# 6. Run server
python manage.py runserver
```

---

## 🌐 API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/news/<keyword>/` | GET | Fetch news articles about Dubai + keyword |
| `/rwords/<keyword>/` | GET | Get related words and trending topics |
| `/tweets/<keyword>/` | GET | Fetch tweets about Dubai + keyword |
| `/influencers/<keyword>/` | GET | Get hashtags and trending topics |

---

## 📊 What Each API Key Does

### Google Gemini API
- ✅ News sentiment analysis
- ✅ Tweet sentiment analysis
- ✅ Generate related keywords
- ✅ Identify trending topics
- ✅ Create news insights summary
- ✅ Create tweet insights summary
- ✅ Analyze user engagement patterns

### RapidAPI (Twitter154)
- ✅ Search tweets by keyword
- ✅ Get tweet metadata (likes, retweets, etc.)
- ✅ Get user follower counts
- ✅ Filter by date range
- ✅ Filter by minimum engagement

### RapidAPI (Google News13)
- ✅ Search news articles by keyword
- ✅ Get article metadata (source, date, etc.)
- ✅ Get article thumbnails
- ✅ Filter by date range
- ✅ Get subnews articles

---

## ⚠️ Important Notes

1. **Always use `conda activate social_env`** before running any commands
2. **Never commit `.env` file** to version control
3. **API keys should be kept secret** - use .env file
4. **RapidAPI has rate limits** - check your subscription tier
5. **ChromeDriver version must match Chrome version**
6. **SQLite database** is used by default (db.sqlite3)

---

## 🔍 How to Check if Setup is Complete

```bash
# Activate environment
conda activate social_env

# Check Python packages
python -c "import django, selenium, google.generativeai, pandas; print('✅ All imports successful')"

# Check Django
python manage.py check

# Check ChromeDriver
python -c "from selenium import webdriver; driver = webdriver.Chrome(); driver.quit(); print('✅ ChromeDriver OK')"

# Start server
python manage.py runserver

# Test API (in browser or curl)
# http://127.0.0.1:8000/news/football/
```

---

## 📁 Files Created/Modified

- ✅ `requirements.txt` - Updated with organized dependencies and python-dotenv
- ✅ `.env.example` - Template for environment variables
- ✅ `SETUP_GUIDE.md` - Comprehensive setup documentation
- ✅ `REQUIREMENTS_SUMMARY.md` - This quick reference file

---

## 🎯 Next Steps After Setup

1. Test each API endpoint
2. Monitor API rate limits
3. Review and optimize scraping parameters
4. Consider adding caching for frequent requests
5. Set up proper logging
6. Configure production settings when deploying

---

**Quick Help**: If you get any errors, check the **Common Issues & Solutions** section in `SETUP_GUIDE.md`
