# Quick Guide: Scraping Chhattisgarh Tweets

## Step 1: Start Chrome with Debugging

Open PowerShell/Command Prompt and run:

```powershell
# Option 1: If chrome.exe is in PATH
chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"

# Option 2: Full path (common location)
"C:\Program Files\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"

# Option 3: For Chrome Beta/Dev
"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"
```

**Important**: 
- A new Chrome window will open
- This is a separate Chrome instance with its own profile
- You'll need to login to X/Twitter in this window

## Step 2: Login to X/Twitter

1. In the Chrome window that just opened
2. Go to https://x.com or https://twitter.com
3. Login with your account
4. Stay logged in (don't close the window)

## Step 3: Run the Twitter Scraper

In VS Code terminal or PowerShell:

```powershell
conda activate social_env
python scrape_twitter.py
```

The script will scrape these Chhattisgarh accounts:
- @BastarDistrict (Official Bastar District)
- @cggovt (Chhattisgarh Government)
- @ChhattisgarhCMO (Chief Minister Office)
- @RPRPolice (Raipur Police)
- @BhupeshBaghel (Former CM)

## Step 4: Verify Tweets

```powershell
# Check database
conda activate social_env
python -c "import django; import os; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'socialrelevance.settings'); django.setup(); from twitter.models import Tweet; print(f'Total tweets: {Tweet.objects.count()}')"
```

## Step 5: Refresh Dashboard

Visit http://127.0.0.1:8000/ and you should see Chhattisgarh tweets!

---

## Troubleshooting

### Error: "Cannot connect to Chrome"

**Solution**: Make sure Chrome is running with debugging enabled (Step 1)

### Error: "No tweets found"

**Possible causes**:
1. Not logged into X/Twitter in the Chrome debug window
2. Account is private or suspended
3. Rate limiting from X/Twitter

**Solution**: 
- Make sure you're logged in
- Wait a few minutes and try again
- Try a different account

### Error: "ChromeDriver version mismatch"

**Solution**:
```powershell
pip install --upgrade selenium
```

### Chrome closes automatically

**Solution**: Don't close the Chrome window opened with `--remote-debugging-port=9222`. Keep it running while scraping.

---

## Alternative: Scrape via Django API

You can also scrape via the web interface:

1. Start Chrome with debugging (Step 1)
2. Login to Twitter (Step 2)
3. Visit: `http://127.0.0.1:8000/twitter/BastarDistrict/`

This will scrape @BastarDistrict and show the results in your browser.

---

## Expected Output

```
======================================================================
SCRAPING CHHATTISGARH TWITTER ACCOUNTS
======================================================================

⚠️  IMPORTANT: Start Chrome with debugging first!
     chrome.exe --remote-debugging-port=9222 --user-data-dir="C:\chrome-debug"
     Then login to X/Twitter in that browser

Press ENTER when Chrome is ready and logged into Twitter...

======================================================================
Starting Twitter scraping...
======================================================================

🐦 Account: @BastarDistrict
   Existing tweets: 0
   [SCRAPING] Twitter profile: @BastarDistrict
   [SCROLLING] Loading tweets...
   [SCROLL 1] New content loaded
   [SCROLL 2] New content loaded
   ✓ Scraped: 45 tweets
   Total in database: 45

🐦 Account: @cggovt
   Existing tweets: 0
   ✓ Scraped: 78 tweets
   Total in database: 123

======================================================================
SCRAPING COMPLETE
======================================================================
Total tweets scraped: 250+
Total tweets in database: 250+

✅ NEXT STEPS:
  1. Refresh dashboard at http://127.0.0.1:8000/
  2. You should now see Chhattisgarh tweets!
```

---

## Notes

- Scraping takes 2-5 minutes per account
- Older tweets require more scrolling (longer time)
- Some accounts have 1000+ tweets (may take 10+ minutes)
- You can stop scraping anytime with Ctrl+C
- Already scraped tweets won't be duplicated
