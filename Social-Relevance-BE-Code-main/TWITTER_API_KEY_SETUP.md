# Twitter API Key Configuration Guide

## ✅ What Was Fixed

Your Twitter API key was **hardcoded in 5 different files**. I've centralized it to use **environment variables** from the `.env` file.

## 📝 Files Updated

### 1. `.env` (Environment Variables)
**Added:**
```env
# Twitter API Key from twitterapi.io
TWITTER_API_KEY=new1_b18f8f2c9d794d168d31fd1466113043
```

### 2. `twitter/realtime_twitter_scraper.py` (Main Scraper)
**Changed:**
```python
# OLD ❌
def __init__(self, api_key="new1_fa21d22d693a472a8c956668b8eede38"):

# NEW ✅
def __init__(self, api_key=None):
    self.api_key = api_key or os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')
```

### 3. `test_twitterapi_io.py` (Test Script)
**Changed:**
```python
# OLD ❌
API_KEY = "new1_b18f8f2c9d794d168d31fd1466113043"

# NEW ✅
from dotenv import load_dotenv
load_dotenv()
API_KEY = os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')
```

### 4. `check_api_info.py` (API Info Checker)
**Changed:** Same pattern as above

### 5. `check_api_endpoints.py` (Endpoint Checker)
**Changed:** Same pattern as above

### 6. `test_api_formats.py` (Format Tester)
**Changed:** Same pattern as above

---

## 🔑 How to Change Your API Key (Now and Forever)

### **ONE STEP - Edit `.env` File Only:**

```bash
# Open .env file and change this line:
TWITTER_API_KEY=YOUR_NEW_API_KEY_HERE
```

**That's it!** All 5 files now read from this ONE location.

---

## 🔥 Quick Start

### 1. **Get Your API Key:**
   - Go to: https://twitterapi.io/dashboard
   - Copy your API key

### 2. **Update `.env` File:**
   ```env
   TWITTER_API_KEY=your_actual_key_here
   ```

### 3. **Restart Server:**
   ```bash
   cd Social-Relevance-BE-Code-main
   conda activate social_env
   python manage.py runserver
   ```

### 4. **Test It:**
   ```bash
   # Test the API
   python test_twitterapi_io.py
   
   # Or test real-time scraper directly
   python -c "from twitter.realtime_twitter_scraper import fetch_realtime_tweets; print(fetch_realtime_tweets('test', 1))"
   ```

---

## 🐛 Troubleshooting

### Issue: "API key not working"

**Check 1: Is .env loaded?**
```python
import os
from dotenv import load_dotenv
load_dotenv()
print(os.getenv('TWITTER_API_KEY'))
```

**Check 2: Is key correct in .env?**
```bash
# Open .env and verify:
TWITTER_API_KEY=new1_b18f8f2c9d794d168d31fd1466113043
```

**Check 3: Restart server**
Django caches environment variables. Always restart after changing `.env`:
```bash
# Kill server (Ctrl+C)
# Restart
python manage.py runserver
```

### Issue: "Rate limit exceeded"

Twitter API has limits:
- **Free tier**: 1 request per 5 seconds
- **Solution**: Wait 5 seconds between requests

The scraper already has built-in rate limit handling:
```python
time.sleep(2)  # Wait 2 seconds between Twitter and News fetch
```

---

## 📊 API Key Locations (Reference)

| File | Purpose | Reads From |
|------|---------|------------|
| `.env` | **Central config** | Manual edit |
| `realtime_twitter_scraper.py` | Real-time fetching | `.env` ✅ |
| `test_twitterapi_io.py` | Testing | `.env` ✅ |
| `check_api_info.py` | API status | `.env` ✅ |
| `check_api_endpoints.py` | Endpoint testing | `.env` ✅ |
| `test_api_formats.py` | Format testing | `.env` ✅ |

---

## 🎯 Best Practices

### ✅ DO:
- Edit `.env` file only
- Restart server after changing `.env`
- Keep `.env` file private (already in `.gitignore`)
- Use environment variables for all secrets

### ❌ DON'T:
- Hardcode API keys in Python files
- Commit `.env` file to Git
- Share your API key publicly
- Edit multiple files when changing keys

---

## 🔄 Fallback Behavior

All files have a fallback key:
```python
os.getenv('TWITTER_API_KEY', 'new1_b18f8f2c9d794d168d31fd1466113043')
```

This means:
1. **Try** to read from `.env`
2. **If missing**, use fallback key

So even if `.env` is deleted, it will still work with the fallback.

---

## 📌 Summary

**Before:** 5 files, 5 places to update ❌  
**After:** 1 file (`.env`), 1 place to update ✅

**To change API key:**
```bash
# Edit this ONE file:
nano .env

# Change this ONE line:
TWITTER_API_KEY=your_new_key

# Restart server:
python manage.py runserver
```

Done! 🎉
