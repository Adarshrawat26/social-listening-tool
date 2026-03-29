# 🎨 Dashboard Setup Complete!

## ✅ What Was Created

I've built a **beautiful, interactive dashboard** with:

### 🎯 Features:
1. **Left Sidebar** - Quick navigation icons
2. **Top Search Bar** - Search hashtags with auto-suggestions
3. **Bottom Content** - Split view:
   - **Top Tweets** (10 most engaging)
   - **Top News** (10 latest articles)
4. **Right Chatbot Panel** - AI assistant for questions
5. **Smart Integration** - Chatbot knows which hashtag you searched

---

## 🚀 How to Start

### 1. Start Django Server
```bash
cd Social-Relevance-BE-Code-main
conda activate social_env
python manage.py runserver
```

### 2. Open Dashboard
Open your browser and go to:
```
http://127.0.0.1:8000/
```

The dashboard will load automatically!

---

## 🎮 How to Use

### Step 1: View All Content
- On first load, you'll see all tweets and news for Chhattisgarh
- Bottom shows **Top 10 Tweets** and **Top 10 News**

### Step 2: Search Hashtag
1. Click the search bar at top
2. Type: `farmers` (or any keyword)
3. See suggestions dropdown
4. Click a suggestion or press Enter

### Step 3: View Filtered Content
- Dashboard updates to show only content for that hashtag
- Current hashtag shown: `#farmers`

### Step 4: Ask Chatbot
1. Look at right panel (chatbot box)
2. Type question like:
   - "Why is this happening?"
   - "What are the main issues?"
   - "What does the sentiment show?"
3. Press Send
4. Get AI answer based on **your searched hashtag**!

---

## 🎨 Dashboard Layout

```
┌─────────┬──────────────────────────────────┬──────────────┐
│  SIDE   │     SEARCH BAR                   │              │
│  BAR    │  [Search hashtags...]  [Search]  │              │
│         ├──────────────────────────────────┤   CHATBOT    │
│  📊     │  #️⃣ Current: #farmers            │              │
│  ⚙️     ├──────────────────────────────────┤   🤖 AI      │
│  📈     │                                   │   Assistant  │
│  ❓     │  🐦 TOP TWEETS          [10]     │              │
│         │  ┌─────────────────────────────┐ │   [Messages] │
│         │  │ @BastarDistrict             │ │              │
│         │  │ Tweet text here...          │ │   [Input]    │
│         │  │ ❤️ 150  🔄 89               │ │   [Send]     │
│         │  └─────────────────────────────┘ │              │
│         │                                   │              │
│         │  📰 TOP NEWS             [10]    │              │
│         │  ┌─────────────────────────────┐ │              │
│         │  │ Farmer Protests in CG       │ │              │
│         │  │ Article content...          │ │              │
│         │  │ 🏷️ farmers   Read more →    │ │              │
│         │  └─────────────────────────────┘ │              │
└─────────┴──────────────────────────────────┴──────────────┘
```

---

## 📊 API Endpoints Created

### 1. Dashboard Home
```
GET http://127.0.0.1:8000/
```
Returns the HTML dashboard

### 2. Get Top Content
```
GET http://127.0.0.1:8000/dashboard/api/top-content/
GET http://127.0.0.1:8000/dashboard/api/top-content/?keyword=farmers
```
Returns top 10 tweets + top 10 news

### 3. Search Hashtags
```
GET http://127.0.0.1:8000/dashboard/api/search-hashtags/?q=farmer
```
Returns available hashtags with counts

---

## 🎯 Example User Flow

### Scenario: User wants to know about farmer issues

**Step 1:** Open `http://127.0.0.1:8000/`
- See all content loaded

**Step 2:** Type "farmers" in search bar
- See suggestions:
  - `#farmers` (10 news)
  - `#BastarDistrict` (0 tweets)

**Step 3:** Click `#farmers`
- Dashboard updates
- Shows only farmer-related content
- Top tweet: "Loan waiver protest..."
- Top news: "Fertilizer crisis hits CG..."

**Step 4:** Ask chatbot: "Why are farmers protesting?"
- Chatbot knows you're asking about `#farmers`
- Gets 10 news articles from database
- Gets 5 web results about Chhattisgarh farmers
- AI responds: "Based on 10 articles with 58.6% negative sentiment..."

**Step 5:** Follow-up: "What can be done?"
- Chatbot continues conversation
- All answers specific to Chhattisgarh farmers

---

## 🎨 Features Highlight

### ✨ Smart Hashtag System
- **Auto-suggestions** as you type
- Shows **count** of content for each hashtag
- Distinguishes **news** vs **twitter**

### 🔄 Real-Time Updates
- Content refreshes when you search
- Shows current hashtag at top
- Updates tweet/news counts

### 🤖 Context-Aware Chatbot
- **Remembers** your searched hashtag
- **Uses** only that hashtag's data
- **References** sentiment scores
- **Cites** specific tweets/news

### 📱 Beautiful UI
- **Gradient** purple background
- **Smooth** animations
- **Responsive** cards
- **Auto-scroll** chat
- **Typing indicator** for AI

---

## 🎮 Try These Searches

### 1. Search: `farmers`
**Ask chatbot:**
- "Why is this issue happening?"
- "What does the sentiment show?"
- "What are the governance risks?"

### 2. Search: `poverty`
**Ask chatbot:**
- "What are the root causes?"
- "How serious is this?"

### 3. Search: `BastarDistrict`
**Ask chatbot:**
- "What issues are being highlighted?"
- "What's the public sentiment?"

---

## 📂 Files Created

```
dashboard/
├── __init__.py
├── apps.py
├── views.py              # 3 API endpoints
├── urls.py               # URL routing
└── templates/
    └── dashboard/
        └── index.html    # Full dashboard UI (800+ lines)
```

### Updated Files:
- `socialrelevance/settings.py` - Added dashboard app
- `socialrelevance/urls.py` - Added dashboard routes

---

## 🎯 Dashboard Features in Detail

### Left Sidebar Icons:
- 📊 **Dashboard** (active)
- ⚙️ **Settings**
- 📈 **Analytics**
- ❓ **Help**

### Top Search Bar:
- Real-time search suggestions
- Shows hashtag type (news/twitter)
- Shows content count
- Instant navigation

### Tweet Cards Show:
- Username
- Tweet text
- ❤️ Likes count
- 🔄 Retweets count
- Link to original tweet

### News Cards Show:
- Article title
- Content preview (200 chars)
- Keyword tag
- Link to full article
- Publication date

### Chatbot Panel:
- Welcome message
- User messages (right, blue)
- AI responses (left, white)
- Context info (articles used)
- Typing indicator
- Auto-scroll

---

## ⚙️ How It Works Behind the Scenes

### When You Search "farmers":

1. **Frontend** sends: `GET /dashboard/api/top-content/?keyword=farmers`

2. **Backend** queries:
   - NewsArticle.objects.filter(keyword="farmers") → 10 articles
   - Tweet.objects.filter(username="farmers") → 0 tweets

3. **Frontend** displays:
   - 10 news cards with titles/content
   - Empty state for tweets (none found)

4. **When you ask chatbot**:
   - Frontend sends: `POST /chatbot/ask/`
     ```json
     {
       "keyword": "farmers",
       "question": "Why is this happening?"
     }
     ```

5. **Chatbot backend**:
   - Gets 10 farmers news from database
   - Calculates KPIs (sentiment, risk)
   - Searches web for "farmers Chhattisgarh"
   - Sends everything to LLM

6. **LLM responds**:
   - "Based on 10 articles with 58.6% negative sentiment..."

7. **Frontend displays**:
   - AI message in chat
   - Shows context: "Used 10 news, 0 tweets, 5 web sources"

---

## 🎨 Customization

### Change Colors:
Edit `index.html` CSS:
```css
/* Primary purple */
background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);

/* Change to green */
background: linear-gradient(135deg, #48bb78 0%, #38a169 100%);
```

### Change Layout:
```css
/* Grid layout */
grid-template-columns: 60px 1fr 380px;

/* Make chatbot wider */
grid-template-columns: 60px 1fr 500px;
```

### Add More Tweets/News:
In `dashboard/views.py`:
```python
# Change from 10 to 20
tweets = Tweet.objects.all()[:20]  # Was [:10]
news = NewsArticle.objects.all()[:20]  # Was [:10]
```

---

## 🐛 Troubleshooting

### Dashboard shows "No tweets"
→ Normal! You haven't scraped Twitter yet. Chrome debug mode needed.

### Search shows "No hashtags found"
→ Scrape some data first:
```
http://127.0.0.1:8000/news/scrape/farmers/
```

### Chatbot says "Select a hashtag first"
→ Use search bar at top to select a hashtag before asking questions.

### Chatbot not responding
→ Check if API key configured in settings.py (line 158)

---

## 🎉 You're Ready!

**Open now:**
```
http://127.0.0.1:8000/
```

**Try this flow:**
1. ✅ See all content loaded
2. ✅ Search "farmers"
3. ✅ See 10 news articles
4. ✅ Ask chatbot: "Why is this happening?"
5. ✅ Get AI response!

---

## 📸 What You'll See

### Desktop View:
- **Left**: Compact sidebar (60px)
- **Center**: Large content area with tweets + news
- **Right**: Chatbot panel (380px)

### Responsive Design:
- Auto-scrolling content
- Smooth animations
- Hover effects on cards
- Gradient backgrounds
- Professional typography

---

## 🚀 Next Steps

### Add More Data:
```bash
# Google News
http://127.0.0.1:8000/news/scrape/poverty/
http://127.0.0.1:8000/news/scrape/healthcare/

# Check dashboard updates automatically!
```

### Get Full AI (30 seconds):
1. Get Groq API key: https://console.groq.com
2. Add to settings.py line 158
3. Restart server
4. AI chatbot fully powered!

---

## 💡 Tips

**💬 Good chatbot questions:**
- "Why is this happening in Chhattisgarh?"
- "What are the main causes?"
- "What does the sentiment data show?"
- "What are the governance risks?"
- "How serious is this issue?"

**🔍 Good search queries:**
- Single words: `farmers`, `poverty`, `health`
- Twitter usernames: `BastarDistrict`
- Issues: `education`, `roads`, `water`

**🎯 Best practice:**
1. Search hashtag first
2. Read top tweets + news
3. Ask chatbot for deeper analysis
4. Get AI explanation WHY things are happening

---

Enjoy your new dashboard! 🎉

Open: **http://127.0.0.1:8000/**
