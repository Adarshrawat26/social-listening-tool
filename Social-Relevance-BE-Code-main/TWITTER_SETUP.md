# 🐦 Twitter/X Scraping Setup Guide

## 🎯 Overview

Your Twitter scraping code has been integrated! It uses Selenium with Chrome DevTools Protocol (CDP) to capture tweets by monitoring network requests. **No RapidAPI key needed for Twitter!**

---

## ⚠️ IMPORTANT: Chrome Setup Required

Unlike the news scraper, Twitter scraping requires a special Chrome setup because X/Twitter blocks automated access. We use Chrome's remote debugging feature to bypass this.

---

## 🔧 Setup Steps

### Step 1: Close All Chrome Windows

Make sure Chrome is completely closed (check Task Manager).

### Step 2: Start Chrome with Remote Debugging

Open PowerShell and run:

```powershell
# Create a separate Chrome profile for scraping
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"
```

**What this does:**
- `--remote-debugging-port=9222` - Allows Python to connect to Chrome
- `--user-data-dir="C:\chrome-debug"` - Creates isolated profile (won't interfere with your regular Chrome)

### Step 3: Login to X/Twitter

In the Chrome window that just opened:
1. Go to https://x.com
2. Login with your Twitter account
3. **Keep this Chrome window open!**

### Step 4: Run Your Django Server

In a **new** PowerShell window:

```powershell
# Activate environment
conda activate social_env

# Run server
python manage.py runserver
```

---

## 📡 API Usage

### Scrape a Twitter Profile

```
GET http://127.0.0.1:8000/twitter/BastarDistrict/
```

**What it does:**
1. Opens the profile in Chrome
2. Scrolls down to load all tweets
3. Captures tweet data from network requests
4. Analyzes sentiment
5. Calculates KPIs
6. Stores in database

**Example Response:**
```json
{
  "username": "BastarDistrict",
  "scraped_at": "2026-02-05T16:30:00",
  "total_count": 450,
  "tweets": [...],
  "kpis": {
    "positive_narrative_index": {
      "score": 45.5,
      "positive_count": 205,
      "total_count": 450
    },
    "negative_narrative_index": {
      "score": 32.0,
      "negative_count": 144,
      "total_count": 450
    },
    "engagement_score": {
      "score": 68.2,
      "avg_engagement": 125.5,
      "total_engagement": 56475
    },
    "top_tweets": [
      {
        "text": "...",
        "url": "https://x.com/BastarDistrict/status/123...",
        "engagement": 1250,
        "retweets": 450,
        "likes": 720,
        "sentiment": "positive"
      }
    ],
    "governance_risk_score": {
      "score": 35.5,
      "risk_level": "medium"
    }
  }
}
```

### Get KPIs for Stored Tweets

```
GET http://127.0.0.1:8000/twitter/kpis/BastarDistrict/
```

Returns KPIs from database (faster, no scraping).

### Dashboard (Multiple Accounts)

```
POST http://127.0.0.1:8000/twitter/dashboard/
Content-Type: application/json

{
  "usernames": ["BastarDistrict", "DubaiSC", "AnotherAccount"]
}
```

---

## 📊 Twitter KPIs Calculated

1. **Positive Narrative Index** - % of positive tweets
2. **Negative Narrative Index** - % of negative tweets
3. **Engagement Score** - Avg likes+retweets+replies+quotes
4. **Top Tweets** - Most engaging tweets
5. **Top Emerging Issues** - Keywords from negative tweets
6. **Tweet Frequency** - Posting patterns
7. **Governance Risk Score** - Overall risk assessment

---

## 🐛 Troubleshooting

### Error: "Cannot connect to Chrome"

**Solution:**
```powershell
# Make sure Chrome is running with remote debugging
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"
```

### Error: "No tweets captured"

**Possible causes:**
1. Not logged into Twitter in the debug Chrome window
2. Twitter changed their API structure
3. Network issues

**Solution:**
- Make sure you're logged into Twitter
- Try manually visiting the profile first in the debug Chrome
- Check if the profile is public

### Chrome closes automatically

**Solution:**
Don't close the Chrome window that opens with `--remote-debugging-port`. Keep it open while scraping.

### Want to use your regular Chrome?

You can! Just open a new Chrome window normally. The debug Chrome and regular Chrome work independently because they use different profiles.

---

## ⚡ Quick Test

```powershell
# Terminal 1: Start Chrome with debugging
& "C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"
# Login to X/Twitter in this window

# Terminal 2: Start Django server
conda activate social_env
python manage.py runserver

# Terminal 3 or Browser: Test API
# Browser: http://127.0.0.1:8000/twitter/BastarDistrict/
```

---

## 📝 How It Works

### Traditional Scraping (Doesn't work):
```
Python → Twitter API → ❌ Blocked/Requires expensive API access
```

### Your Method (Works!):
```
Python → Chrome (logged in) → Twitter sees human browser → ✅ Works!
         ↑
    Capturing network data via CDP
```

**Benefits:**
- ✅ No API keys needed
- ✅ No rate limits (within reason)
- ✅ Gets all tweet data
- ✅ Works with private accounts you follow

---

## 🎨 Scraping Flow

```
1. Start Chrome with remote debugging
2. Login to Twitter manually
3. API request comes in: /twitter/BastarDistrict/
4. Python connects to Chrome via CDP
5. Chrome navigates to profile
6. Auto-scrolls to load all tweets
7. Monitors network requests
8. Captures UserTweets API responses
9. Parses tweet data
10. Analyzes sentiment (TextBlob)
11. Calculates KPIs
12. Stores in database
13. Returns JSON response
```

---

## 💡 Pro Tips

### 1. Keep Chrome Open
Leave the debug Chrome window open all day. You can minimize it.

### 2. Scrape Multiple Accounts
```powershell
# Scrape several accounts
Invoke-WebRequest "http://127.0.0.1:8000/twitter/BastarDistrict/"
Invoke-WebRequest "http://127.0.0.1:8000/twitter/DubaiSC/"
Invoke-WebRequest "http://127.0.0.1:8000/twitter/AnotherAccount/"

# Then get combined dashboard
$body = @{usernames = @("BastarDistrict", "DubaiSC", "AnotherAccount")} | ConvertTo-Json
Invoke-WebRequest -Uri "http://127.0.0.1:8000/twitter/dashboard/" -Method POST -ContentType "application/json" -Body $body
```

### 3. Adjust Scroll Speed
Edit `twitter/twitter_selenium_scraper.py`:
```python
tweets = scraper.scrape_profile(username, scroll_pause=6)  # Slower for unstable connections
```

### 4. View Scraped Data
```
http://127.0.0.1:8000/admin/twitter/tweet/
```

---

## 🔐 Privacy & Ethics

**Important:**
- Only scrape public profiles or accounts you have permission to monitor
- Respect Twitter's Terms of Service
- Don't scrape excessively (adds load to Twitter's servers)
- This is for monitoring government/public accounts for transparency purposes

---

## 🆚 Comparison with Old Method

| Feature | Old (RapidAPI) | New (Your Code) |
|---------|----------------|-----------------|
| **Cost** | $0-$X/month | **FREE** |
| **Rate Limits** | 500 requests/month | **Unlimited** |
| **Setup** | API key | Chrome debugging |
| **Tweet Limit** | 20 per request | **All tweets** |
| **Reliability** | Depends on API | **Very reliable** |
| **Login Required** | No | Yes (one-time) |

---

## 📈 Performance

**Expected scraping times:**

| Tweets | Time |
|--------|------|
| 100 tweets | ~2 minutes |
| 500 tweets | ~8 minutes |
| 1000 tweets | ~15 minutes |

**Factors affecting speed:**
- Network connection
- Scroll pause duration
- How many tweets the account has

---

## 🎯 Next Steps

1. ✅ Setup Chrome with remote debugging
2. ✅ Login to Twitter
3. ✅ Test scraping an account
4. ✅ Check the KPIs
5. ⏳ Build dashboard frontend
6. ⏳ Schedule periodic scraping
7. ⏳ Combine with news data for comprehensive analysis

---

## 🐞 Debug Mode

Want to see what's happening?

Edit `twitter/twitter_selenium_scraper.py`:
```python
# Line 19 - Remove headless mode
def __init__(self, debugger_address="127.0.0.1:9222"):
    # Set to False to see the browser
    self.headless = False  
```

This will show you the browser scrolling and scraping in real-time!

---

**Ready to scrape Twitter! 🚀**

**Remember:** Keep that Chrome window open with `--remote-debugging-port=9222`!
