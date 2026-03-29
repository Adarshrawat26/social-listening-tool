"""
Quick Test - Single Profile Scraper
Test if Chrome CDP setup is working
"""
import json
import time
import base64
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

USERNAME = "BastarDistrict"

print("\n" + "="*60)
print("🧪 QUICK TEST - Chrome CDP Method")
print("="*60)
print("\n⚠️  Before running, make sure:")
print("1. Chrome is running with: --remote-debugging-port=9222")
print("2. You're logged into Twitter in that Chrome")
print("3. You can manually see tweets on the profile")
print("\nPress Enter to continue...")
input()

# Connect to Chrome
print("\n[1/5] Connecting to Chrome...")
opts = Options()
opts.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
opts.set_capability("goog:loggingPrefs", {"performance": "ALL"})

try:
    driver = webdriver.Chrome(options=opts)
    print("✅ Connected to Chrome")
except Exception as e:
    print(f"❌ Cannot connect: {e}")
    print("\nRun this command first:")
    print('"C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe" --remote-debugging-port=9222 --user-data-dir="C:\\chrome-debug"')
    exit(1)

# Navigate to profile
print(f"\n[2/5] Opening @{USERNAME} profile...")
driver.get(f"https://x.com/{USERNAME}")
time.sleep(8)

# Scroll
print("\n[3/5] Scrolling to load tweets...")
last_height = driver.execute_script("return document.body.scrollHeight")
same_height = 0
scroll_count = 0

while scroll_count < 10:  # Max 10 scrolls for test
    driver.execute_script("window.scrollTo(0, document.body.scrollHeight)")
    time.sleep(3)
    scroll_count += 1
    
    new_height = driver.execute_script("return document.body.scrollHeight")
    
    if new_height == last_height:
        same_height += 1
        print(f"   Scroll {scroll_count}: Height unchanged ({same_height}/3)")
        if same_height >= 3:
            print("   🛑 Reached end")
            break
    else:
        same_height = 0
        print(f"   Scroll {scroll_count}: New content loaded ✓")
    
    last_height = new_height

# Capture network logs
print("\n[4/5] Capturing tweet data from network logs...")
logs = driver.get_log("performance")
timelines = []

for e in logs:
    msg = json.loads(e["message"])["message"]
    
    if msg.get("method") != "Network.responseReceived":
        continue
    
    response = msg.get("params", {}).get("response", {})
    url = response.get("url", "")
    
    # Look for UserTweets API calls
    if "UserTweets" not in url:
        continue
    
    request_id = msg["params"]["requestId"]
    
    try:
        body = driver.execute_cdp_cmd(
            "Network.getResponseBody",
            {"requestId": request_id}
        )
        
        raw = body.get("body", "")
        if not raw:
            continue
        
        if body.get("base64Encoded"):
            raw = base64.b64decode(raw).decode("utf-8", errors="ignore")
        
        timelines.append(json.loads(raw))
    except Exception:
        continue

# Save results
print("\n[5/5] Saving results...")

if timelines:
    # Save raw JSON
    with open("test_bastar.json", "w", encoding="utf-8") as f:
        json.dump(timelines, f, indent=2, ensure_ascii=False)
    
    # Count tweets
    tweet_count = 0
    for timeline in timelines:
        try:
            instructions = timeline.get("data", {}).get("user", {}).get("result", {}).get("timeline_v2", {}).get("timeline", {}).get("instructions", [])
            
            for instruction in instructions:
                if instruction.get("type") == "TimelineAddEntries":
                    entries = instruction.get("entries", [])
                    tweet_count += sum(1 for e in entries if e.get("entryId", "").startswith("tweet-"))
        except:
            continue
    
    print("\n" + "="*60)
    print("✅ SUCCESS!")
    print("="*60)
    print(f"📄 Captured {len(timelines)} timeline pages")
    print(f"🐦 Found ~{tweet_count} tweets")
    print(f"💾 Saved to: test_bastar.json")
    print("\n✅ YOUR SCRAPER SETUP IS WORKING!")
    print("="*60 + "\n")
else:
    print("\n" + "="*60)
    print("❌ FAILED - No tweets captured")
    print("="*60)
    print("\nPossible issues:")
    print("1. Not logged into Twitter in debugging Chrome")
    print("2. Profile is private or has no tweets")
    print("3. Twitter API format changed")
    print("\nTry:")
    print("1. Visit https://x.com/BastarDistrict manually in debugging Chrome")
    print("2. Verify you can see tweets")
    print("3. Run this test again")
    print("="*60 + "\n")

driver.quit()
