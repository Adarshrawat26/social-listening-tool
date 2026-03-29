# 🤖 AI Chatbot for Chhattisgarh Social Intelligence

## 📌 Overview

This chatbot integrates with your scraped Twitter and News data to provide **AI-powered analysis** of social issues in **Chhattisgarh state**. It combines:
- **Database Context**: Your scraped tweets and news articles with sentiment/KPI data
- **Web Search**: Live Chhattisgarh-specific web search results
- **LLM Analysis**: AI-powered explanations of WHY issues are happening

---

## 🚀 Quick Start

### 1️⃣ Get Free Groq API Key (Recommended - Fast & Free)

```bash
# Visit: https://console.groq.com
# Sign up with Google/Email (30 seconds)
# Copy your API key
```

### 2️⃣ Configure API Key

Open `socialrelevance/settings.py` and update:

```python
# LLM CHATBOT CONFIGURATION
LLM_PROVIDER = 'groq'
LLM_API_KEY = 'gsk_YOUR_API_KEY_HERE'  # ← Paste your key here
LLM_MODEL = 'llama-3.1-70b-versatile'
```

### 3️⃣ Test the Chatbot

```bash
# Start your Django server (if not running)
conda activate social_env
python manage.py runserver

# Visit test endpoint in browser:
http://127.0.0.1:8000/chatbot/test/?keyword=farmers
```

---

## 📡 API Endpoints

### 1. **Main Chat Endpoint** 🎯

**POST** `/chatbot/ask/`

Ask questions about issues in Chhattisgarh based on your scraped data.

**Request Body:**
```json
{
    "keyword": "farmers",
    "question": "Why is this happening in Chhattisgarh?",
    "session_id": "optional-uuid-for-conversation-history"
}
```

**Response:**
```json
{
    "question": "Why is this happening in Chhattisgarh?",
    "answer": "Based on the scraped data and web research, the farmer issues in Chhattisgarh are primarily driven by...",
    "context": {
        "keyword": "farmers",
        "news_count": 20,
        "tweet_count": 0,
        "has_kpis": true,
        "web_sources": 5
    },
    "session_id": "session-uuid",
    "timestamp": "2026-02-05T12:00:00Z"
}
```

**cURL Example:**
```bash
curl -X POST http://127.0.0.1:8000/chatbot/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "farmers",
    "question": "What are the main causes of this issue?"
  }'
```

**Python Example:**
```python
import requests

response = requests.post('http://127.0.0.1:8000/chatbot/ask/', json={
    'keyword': 'poverty',
    'question': 'Why is poverty increasing in Chhattisgarh?'
})

print(response.json()['answer'])
```

---

### 2. **Chat History** 📜

**GET** `/chatbot/history/?keyword=farmers`
**GET** `/chatbot/history/?session_id=uuid`

Retrieve past conversations.

**Response:**
```json
{
    "total": 5,
    "history": [
        {
            "keyword": "farmers",
            "question": "Why are farmers protesting?",
            "answer": "Analysis based on data...",
            "timestamp": "2026-02-05T10:30:00Z",
            "session_id": "session-123"
        }
    ]
}
```

---

### 3. **Test Endpoint** 🧪

**GET** `/chatbot/test/?keyword=farmers`

Check if chatbot components are working (doesn't require API key).

**Response:**
```json
{
    "status": "Chatbot components operational",
    "keyword": "farmers",
    "database": {
        "news_articles": 20,
        "tweets": 0,
        "news_kpis_available": true,
        "twitter_kpis_available": false
    },
    "web_search": {
        "results_found": 5,
        "chhattisgarh_filtered": true
    }
}
```

---

## 🧠 How It Works

### Step 1: Retrieve Database Context
```
Your scraped data → News articles (20) + Tweets (if available)
↓
Calculate KPIs → Sentiment (positive/negative %), governance risk, etc.
```

### Step 2: Web Search (Chhattisgarh-Specific)
```
DuckDuckGo Search → "keyword + Chhattisgarh"
↓
Filter results → Only Chhattisgarh-related information
```

### Step 3: AI Analysis
```
LLM (Llama 3.1 70B) receives:
  - Your scraped data + KPIs
  - Web search results
  - Chhattisgarh-focused system prompt
↓
Generates → Contextual explanation with root cause analysis
```

---

## 🎯 Chatbot Capabilities

The chatbot is programmed to:

✅ **Focus ONLY on Chhattisgarh** (ignores data from other states)
✅ **Use your sentiment KPIs** (positive/negative narratives, governance risk)
✅ **Explain root causes** (WHY issues are happening)
✅ **Reference specific tweets/news** (evidence-based responses)
✅ **Provide actionable insights** (for policymakers)
✅ **Balanced analysis** (acknowledges both positive & negative trends)

---

## 📊 Example Questions

### For "farmers" keyword:
- "Why are farmers facing issues in Chhattisgarh?"
- "What does the sentiment data tell us about farmer protests?"
- "How has this issue evolved over time?"
- "What are the governance risks related to farmer welfare?"

### For "poverty" keyword:
- "Why is poverty a concern in Chhattisgarh according to the data?"
- "What are the main factors contributing to poverty?"
- "How do the negative narratives compare to positive ones?"

### For Twitter username (e.g., "BastarDistrict"):
- "What issues is @BastarDistrict highlighting?"
- "What's the public sentiment around this account's tweets?"
- "What governance concerns are being raised?"

---

## ⚙️ Configuration Options

### Option 1: Groq API (Recommended) ⚡

**Pros:**
- ✅ Free tier (generous limits)
- ✅ Very fast responses (~1-2 seconds)
- ✅ Llama 3.1 70B (high quality)
- ✅ No local installation

**Setup:**
```python
# In settings.py
LLM_PROVIDER = 'groq'
LLM_API_KEY = 'gsk_YOUR_KEY_HERE'
LLM_MODEL = 'llama-3.1-70b-versatile'
```

**Get API Key:** https://console.groq.com

---

### Option 2: Ollama (Local - No API Key) 🏠

**Pros:**
- ✅ 100% free & unlimited
- ✅ No API key needed
- ✅ Full privacy (runs locally)

**Cons:**
- ⚠️ Requires GPU (8GB+ VRAM recommended)
- ⚠️ Slower responses (~10-30 seconds)
- ⚠️ Need to download models (~4GB)

**Setup:**
```bash
# 1. Install Ollama
# Download from: https://ollama.ai

# 2. Pull Llama model
ollama pull llama3.1

# 3. Start Ollama server
ollama serve

# 4. Update settings.py
LLM_PROVIDER = 'ollama'
LLM_API_KEY = None
LLM_MODEL = 'llama3.1'
```

---

## 🧪 Testing

### Test 1: Check Components (No API Key Needed)
```bash
# Browser:
http://127.0.0.1:8000/chatbot/test/?keyword=farmers

# cURL:
curl http://127.0.0.1:8000/chatbot/test/?keyword=farmers
```

### Test 2: Ask a Question (Requires API Key)
```bash
curl -X POST http://127.0.0.1:8000/chatbot/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "farmers",
    "question": "Why is this issue important for Chhattisgarh?"
  }'
```

### Test 3: Python Script
```python
import requests

# Test without API key
test = requests.get('http://127.0.0.1:8000/chatbot/test/?keyword=farmers')
print(test.json())

# Chat with API key configured
chat = requests.post('http://127.0.0.1:8000/chatbot/ask/', json={
    'keyword': 'poverty',
    'question': 'What are the root causes in Chhattisgarh?'
})
print(chat.json()['answer'])
```

---

## 💡 Best Practices

### 1. Data First
**Always scrape data before asking questions:**
```bash
# Google News
http://127.0.0.1:8000/news/scrape/farmers/

# Twitter (requires Chrome debug mode)
http://127.0.0.1:8000/twitter/BastarDistrict/
```

### 2. Specific Keywords
Use the **exact same keyword** you scraped:
```json
{
    "keyword": "farmers",  // ✅ Matches /news/scrape/farmers/
    "question": "..."
}
```

### 3. Clear Questions
Be specific about what you want to know:
- ❌ "Tell me about this"
- ✅ "Why are farmers protesting in Chhattisgarh?"
- ✅ "What does the sentiment data reveal?"
- ✅ "What are the governance risks?"

### 4. Session Management
Use `session_id` for multi-turn conversations:
```python
session = str(uuid.uuid4())

# Question 1
response1 = requests.post('/chatbot/ask/', json={
    'keyword': 'farmers',
    'question': 'What is the main issue?',
    'session_id': session
})

# Follow-up
response2 = requests.post('/chatbot/ask/', json={
    'keyword': 'farmers',
    'question': 'How can this be solved?',
    'session_id': session  # Same session
})
```

---

## 🔧 Troubleshooting

### Error: "LLM API key not configured"

**Solution:** Add your Groq API key to `settings.py`:
```python
LLM_API_KEY = 'gsk_YOUR_KEY_HERE'
```

### Error: "No articles/tweets found"

**Solution:** Scrape data first:
```bash
# Google News
http://127.0.0.1:8000/news/scrape/farmers/

# Check database
http://127.0.0.1:8000/news/view/farmers/
```

### Error: "Connection refused" (Ollama)

**Solution:** Start Ollama server:
```bash
ollama serve
```

### Slow Responses

**Solutions:**
- Switch to Groq API (much faster than Ollama)
- Reduce `max_tokens` in `llm_handler.py`
- Limit news/tweets to top 5 in context retriever

### Web Search Not Working

**Note:** DuckDuckGo HTML search is rate-limited. If blocked:
- Wait a few minutes
- Use a VPN
- Or implement Google Programmable Search (requires API key)

---

## 🌐 Frontend Integration Example

### React/JavaScript
```javascript
async function askChatbot(keyword, question) {
  const response = await fetch('http://127.0.0.1:8000/chatbot/ask/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      keyword: keyword,
      question: question
    })
  });
  
  const data = await response.json();
  return data.answer;
}

// Usage
const answer = await askChatbot('farmers', 'What is causing this?');
console.log(answer);
```

### Dashboard Integration
```javascript
// When user clicks on a hashtag (e.g., #farmers)
const hashtag = 'farmers';

// Show chatbot interface
function showChatbot(hashtag) {
  // Display chat UI
  const chatInput = document.getElementById('chat-input');
  const sendBtn = document.getElementById('send-btn');
  
  sendBtn.onclick = async () => {
    const question = chatInput.value;
    const answer = await askChatbot(hashtag, question);
    displayAnswer(answer);
  };
}
```

---

## 📈 Future Enhancements

### Planned Features:
- [ ] Multi-turn conversation memory
- [ ] Voice input/output
- [ ] Chart generation from KPIs
- [ ] Comparison across multiple keywords
- [ ] Real-time streaming responses
- [ ] WhatsApp/Telegram bot integration

### Contribute:
Feel free to extend the chatbot with:
- Additional LLM providers (OpenAI, Anthropic, etc.)
- Better web search (Google Programmable Search, Brave Search)
- Caching for faster responses
- User authentication
- Rate limiting

---

## 📞 Support

**Documentation:** This file + inline code comments
**Test Endpoint:** `/chatbot/test/`
**Fallback Mode:** Works without API key (limited functionality)

---

## 🎉 Summary

You now have an **AI chatbot** that:
1. ✅ Reads your scraped Twitter & News data
2. ✅ Analyzes sentiment/KPI metrics
3. ✅ Searches web for Chhattisgarh context
4. ✅ Generates intelligent explanations
5. ✅ Focuses ONLY on Chhattisgarh state
6. ✅ Provides root cause analysis

**Get started in 3 steps:**
1. Sign up for free Groq API key
2. Add key to settings.py
3. POST to `/chatbot/ask/`

**First question to try:**
```bash
curl -X POST http://127.0.0.1:8000/chatbot/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "farmers",
    "question": "Based on the scraped data, why are farmers facing issues in Chhattisgarh?"
  }'
```

Enjoy your AI-powered social intelligence chatbot! 🚀
