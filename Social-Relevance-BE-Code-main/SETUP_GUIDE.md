# Social Relevance Backend - Setup Guide

## 📋 Project Overview

This is a Django REST API project that provides news and Twitter data scraping and analysis services for Dubai sports related content. It uses AI-powered insights (Google Gemini) and external APIs (RapidAPI) to fetch and analyze content.

---

## 🔧 System Requirements

### 1. **Python**
- Python 3.8 or higher
- Conda environment manager

### 2. **Google Chrome & ChromeDriver**
- **Google Chrome Browser** (latest version)
- **ChromeDriver** (matching your Chrome version)
  - Download from: https://chromedriver.chromium.org/
  - Or install via conda: `conda install -c conda-forge selenium chromedriver`

### 3. **Conda Environment**
- Anaconda or Miniconda installed
- Environment name: `social_env`

---

## 📦 Python Dependencies

All required packages are listed in `requirements.txt`. The project uses:

### Core Framework
- Django 5.0.4
- Django REST Framework 3.15.1
- Django CORS Headers 4.3.1

### Web Scraping & Automation
- Selenium (browser automation)
- BeautifulSoup4 (HTML parsing)
- newspaper3k (article extraction)
- lxml (XML/HTML parsing)

### AI & Machine Learning
- google-generativeai (Gemini API)
- langdetect (language detection)
- nltk (natural language processing)

### Data Processing
- pandas (data manipulation)
- numpy (numerical operations)
- dateparser (date parsing)

### APIs & HTTP
- requests (HTTP library)
- pydantic (data validation)

---

## 🔑 Required API Keys & Credentials

### 1. **Google Gemini API Key** ⭐ REQUIRED
   - **Purpose**: AI-powered sentiment analysis, insights generation, trending topics
   - **Get it from**: https://makersuite.google.com/app/apikey
   - **Used in**:
     - News sentiment analysis
     - Tweet sentiment analysis
     - Generating related keywords
     - Trending topics identification
     - News insights generation
     - Tweet insights generation

### 2. **RapidAPI Key** ⭐ REQUIRED
   - **Purpose**: Twitter data scraping and Google News scraping
   - **Get it from**: https://rapidapi.com/
   - **Required APIs**:
     - **Twitter154 API**: https://rapidapi.com/omarmhaimdat/api/twitter154
     - **Google News13 API**: https://rapidapi.com/roftcomp-laGmBwlWLm/api/google-news13
   - **Used in**:
     - Fetching tweets about Dubai sports
     - Fetching news articles from Google News
     - User engagement data
     - Influencer identification

### 3. **Django Secret Key** ⭐ REQUIRED
   - **Purpose**: Django security and cryptographic signing
   - **Generate using**: 
     ```bash
     python -c 'from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())'
     ```

---

## 📝 Environment Variables (.env file)

Create a `.env` file in the project root with the following variables:

```env
# Django Configuration
SECRET_KEY=your-django-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# CORS Configuration
CORS_ALLOWED_ORIGINS=http://localhost:5173,http://3.111.217.195:5173
CORS_ALLOW_ALL_ORIGINS=True

# Google Gemini API
GOOGLE_API_KEY=your-google-gemini-api-key-here

# RapidAPI Credentials
RAPIDAPI_KEY=your-rapidapi-key-here
RAPIDAPI_TWITTER_HOST=twitter154.p.rapidapi.com
RAPIDAPI_NEWS_HOST=google-news13.p.rapidapi.com

# Optional: ChromeDriver Path
CHROMEDRIVER_PATH=

# Optional: Scraping Configuration
HEADLESS_BROWSER=False
DEFAULT_MIN_FOLLOWERS=2000
DEFAULT_TWEET_LIMIT=20
NEWS_DATE_RANGE=100
```

**Note**: A `.env.example` file is provided as a template. Copy it to `.env` and fill in your actual credentials.

---

## 🚀 Installation Steps

### Step 1: Create Conda Environment

```bash
# Create a new conda environment
conda create -n social_env python=3.10

# Activate the environment
conda activate social_env
```

### Step 2: Install Dependencies

```bash
# Make sure you're in the project directory and social_env is activated
conda activate social_env

# Install all Python packages
pip install -r requirements.txt
```

### Step 3: Install ChromeDriver (if not already installed)

**Option A: Using Conda**
```bash
conda activate social_env
conda install -c conda-forge selenium chromedriver
```

**Option B: Manual Installation**
1. Check your Chrome version: `chrome://version/`
2. Download matching ChromeDriver from: https://chromedriver.chromium.org/
3. Add ChromeDriver to your system PATH or specify path in `.env`

### Step 4: Setup Environment Variables

```bash
# Copy the example file
copy .env.example .env

# Edit .env and add your API keys
notepad .env
```

### Step 5: Initialize Database

```bash
conda activate social_env

# Run migrations
python manage.py migrate

# Create superuser (optional)
python manage.py createsuperuser
```

### Step 6: Run the Development Server

```bash
conda activate social_env

# Start the Django development server
python manage.py runserver
```

The API will be available at: `http://127.0.0.1:8000/`

---

## 🌐 API Endpoints

### News Endpoints
- **GET** `/news/<keyword>/` - Search news articles about Dubai + keyword
- **GET** `/rwords/<keyword>/` - Get related words and trending topics

### Twitter Endpoints
- **GET** `/tweets/<keyword>/` - Search tweets about Dubai + keyword
- **GET** `/influencers/<keyword>/` - Get top hashtags and trending topics

### Examples:
```bash
# Get news about football
http://127.0.0.1:8000/news/football/

# Get tweets about cricket
http://127.0.0.1:8000/tweets/cricket/

# Get related words for basketball
http://127.0.0.1:8000/rwords/basketball/

# Get hashtags for tennis
http://127.0.0.1:8000/influencers/tennis/
```

---

## 🧪 Testing the Setup

### Test 1: Check if all packages are installed
```bash
conda activate social_env
python -c "import django, selenium, google.generativeai, pandas, newspaper; print('✅ All packages imported successfully')"
```

### Test 2: Check Django setup
```bash
conda activate social_env
python manage.py check
```

### Test 3: Test ChromeDriver
```bash
conda activate social_env
python -c "from selenium import webdriver; driver = webdriver.Chrome(); driver.quit(); print('✅ ChromeDriver working')"
```

### Test 4: Test API Keys
```bash
conda activate social_env
python -c "import google.generativeai as genai; genai.configure(api_key='YOUR_KEY'); print('✅ Gemini API working')"
```

---

## 📂 Project Structure

```
Social-Relevance-BE-Code-main/
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
├── .env                        # Environment variables (create this)
├── .env.example                # Environment variables template
├── db.sqlite3                  # SQLite database
│
├── socialrelevance/            # Main Django project
│   ├── settings.py             # Django settings
│   ├── urls.py                 # Main URL configuration
│   ├── wsgi.py                 # WSGI application
│   └── asgi.py                 # ASGI application
│
├── news/                       # News app
│   ├── views.py                # API views for news
│   ├── urls.py                 # News URL patterns
│   ├── scraper.py              # Google News scraper (Selenium)
│   ├── scraper_new.py          # Google News API scraper
│   ├── auth_scraper.py         # News insights generator
│   └── models.py               # Database models
│
└── twitter/                    # Twitter app
    ├── views.py                # API views for Twitter
    ├── urls.py                 # Twitter URL patterns
    ├── scraper.py              # Twitter scraper
    ├── influ_scraper.py        # Influencer & hashtag generator
    └── models.py               # Database models
```

---

## ⚠️ Common Issues & Solutions

### Issue 1: ChromeDriver not found
**Error**: `selenium.common.exceptions.WebDriverException: 'chromedriver' executable needs to be in PATH`

**Solution**:
```bash
conda activate social_env
conda install -c conda-forge selenium chromedriver
```

### Issue 2: Google API Key invalid
**Error**: `google.api_core.exceptions.Unauthenticated: 401`

**Solution**: 
- Verify your API key at https://makersuite.google.com/app/apikey
- Ensure the API key has Gemini API enabled
- Check that `.env` file is in the project root

### Issue 3: RapidAPI rate limit exceeded
**Error**: `429 Too Many Requests`

**Solution**: 
- Check your RapidAPI subscription tier
- Implement request caching
- Reduce `DEFAULT_TWEET_LIMIT` in `.env`

### Issue 4: Module not found errors
**Error**: `ModuleNotFoundError: No module named 'xxx'`

**Solution**:
```bash
conda activate social_env
pip install -r requirements.txt --force-reinstall
```

### Issue 5: Database errors
**Error**: `django.db.utils.OperationalError`

**Solution**:
```bash
conda activate social_env
python manage.py migrate --run-syncdb
```

---

## 🔒 Security Best Practices

1. **Never commit `.env` file** to version control
2. **Regenerate Django SECRET_KEY** for production
3. **Set DEBUG=False** in production
4. **Restrict CORS_ALLOWED_ORIGINS** in production
5. **Use environment-specific settings** for different deployments
6. **Rotate API keys** regularly
7. **Use HTTPS** in production

---

## 📊 Database Information

The project uses **SQLite** by default (`db.sqlite3`). The database stores:
- Scraped news articles
- Tweet data
- User engagement metrics
- Generated insights

To view the database:
```bash
conda activate social_env
python manage.py dbshell
```

---

## 🔄 Always Use Conda Environment

**IMPORTANT**: Always activate the `social_env` conda environment before running any commands:

```bash
# Activate environment
conda activate social_env

# Run server
python manage.py runserver

# Run migrations
python manage.py migrate

# Install new packages
pip install package-name
```

To deactivate:
```bash
conda deactivate
```

---

## 📞 Support & Resources

- **Django Documentation**: https://docs.djangoproject.com/
- **Django REST Framework**: https://www.django-rest-framework.org/
- **Google Gemini API**: https://ai.google.dev/docs
- **RapidAPI**: https://rapidapi.com/
- **Selenium Documentation**: https://selenium-python.readthedocs.io/

---

## ✅ Post-Setup Checklist

- [ ] Conda environment `social_env` created and activated
- [ ] All dependencies installed from `requirements.txt`
- [ ] ChromeDriver installed and working
- [ ] `.env` file created with all API keys
- [ ] Database migrations completed
- [ ] Development server runs without errors
- [ ] Test API endpoint returns data
- [ ] Google Gemini API working
- [ ] RapidAPI credentials valid

---

**Last Updated**: February 2026
