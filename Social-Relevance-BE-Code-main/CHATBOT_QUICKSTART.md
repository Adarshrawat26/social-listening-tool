# 🚀 QUICK START - Chatbot Integration

## ⚡ 30-Second Setup

### 1. Get Free API Key
Visit: **https://console.groq.com** → Sign up → Copy API key

### 2. Configure
Open: `socialrelevance/settings.py`
```python
LLM_API_KEY = 'gsk_YOUR_KEY_HERE'  # Line 158
```

### 3. Restart Server
```bash
# Press Ctrl+C to stop current server
conda activate social_env
python manage.py runserver
```

### 4. Test
```bash
python test_chatbot.py
```

---

## 🎯 API Endpoints

### Main Chat Endpoint
```
POST http://127.0.0.1:8000/chatbot/ask/

Body (JSON):
{
    "keyword": "farmers",
    "question": "Why is this happening in Chhattisgarh?"
}

Response:
{
    "answer": "AI-generated explanation...",
    "context": {
        "news_count": 10,
        "tweet_count": 0,
        "has_kpis": true,
        "web_sources": 5
    }
}
```

### Test Endpoint (No API Key Needed)
```
GET http://127.0.0.1:8000/chatbot/test/?keyword=farmers
```

### Chat History
```
GET http://127.0.0.1:8000/chatbot/history/?keyword=farmers
```

---

## 💻 Dashboard Integration

### React/JavaScript Example
```javascript
// When user clicks hashtag on dashboard
const ChatBot = ({ keyword }) => {
  const [question, setQuestion] = useState('');
  const [answer, setAnswer] = useState('');
  
  const askQuestion = async () => {
    const response = await fetch('http://127.0.0.1:8000/chatbot/ask/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ keyword, question })
    });
    
    const data = await response.json();
    setAnswer(data.answer);
  };
  
  return (
    <div className="chatbot">
      <h3>Ask about {keyword} in Chhattisgarh</h3>
      <input 
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Why is this happening?"
      />
      <button onClick={askQuestion}>Ask AI</button>
      <div className="answer">{answer}</div>
    </div>
  );
};
```

### Python Example
```python
import requests

def chat(keyword, question):
    response = requests.post('http://127.0.0.1:8000/chatbot/ask/', json={
        'keyword': keyword,
        'question': question
    })
    return response.json()['answer']

# Usage
answer = chat('farmers', 'Why are they protesting?')
print(answer)
```

### cURL Example
```bash
curl -X POST http://127.0.0.1:8000/chatbot/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "poverty",
    "question": "What are the root causes in Chhattisgarh?"
  }'
```

---

## 🎨 Example Questions by Keyword

### For "farmers":
- "Why are farmers facing issues in Chhattisgarh?"
- "What does the sentiment data show?"
- "What are the main causes of protests?"
- "How serious is the governance risk?"

### For "poverty":
- "Why is poverty a concern in Chhattisgarh?"
- "What factors contribute to this?"
- "How do positive and negative narratives compare?"

### For Twitter username (e.g., "BastarDistrict"):
- "What issues is @BastarDistrict highlighting?"
- "What's the public sentiment?"
- "What are the top concerns?"

---

## 📊 What Context Does It Use?

For keyword "farmers", the chatbot gets:

**From Your Database:**
- 10 news articles
- Sentiment scores (58.6% negative)
- Governance risk: 45.8
- Top issues: loan_waiver, fertilizer, MSP

**From Web Search:**
- 5 latest Chhattisgarh-specific articles
- Real-time news updates
- Government policy info

**AI Processing:**
- Analyzes WHY issues happen
- References specific data points
- Provides evidence-based answers
- Focuses ONLY on Chhattisgarh

---

## ⚠️ Important Notes

### Before Asking Questions:
1. **Scrape data first** for that keyword:
   ```
   http://127.0.0.1:8000/news/scrape/farmers/
   ```

2. **Use exact same keyword** in chatbot:
   ```json
   { "keyword": "farmers" }  // ✅ Matches scraped data
   ```

### Without API Key:
- Chatbot returns fallback response
- Components still work (database, web search)
- Get free key to enable AI: https://console.groq.com

### Rate Limits:
- **Groq Free Tier**: 6,000 requests/minute (very generous)
- **Web Search**: DuckDuckGo may rate limit if too many queries

---

## ✅ Current Status

**Working Now:**
- ✅ Database retrieval (10 farmers articles)
- ✅ Web search (5 Chhattisgarh results)
- ✅ KPI calculation
- ✅ Chat history storage
- ✅ All 3 test cases passing

**Needs Setup:**
- ⚠️ Groq API key for AI responses (30 seconds to set up)

**Awaiting Data:**
- ⏳ Twitter scraping (Chrome debug mode needed)

---

## 🔧 Troubleshooting

### "No articles found"
→ Scrape data first: `/news/scrape/keyword/`

### "LLM API key not configured"
→ Add key to `settings.py` line 158

### Slow responses
→ Groq is fast (~2 sec). Check your internet connection.

### "Connection refused" (Ollama only)
→ Start Ollama: `ollama serve`

---

## 📚 Full Documentation

See these files for details:
- `CHATBOT_GUIDE.md` - Complete usage guide
- `CHATBOT_IMPLEMENTATION_COMPLETE.md` - Technical details
- `test_chatbot.py` - Test suite

---

## 🎉 You're Ready!

**Test it now:**
```bash
python test_chatbot.py
```

**Or try in browser:**
```
http://127.0.0.1:8000/chatbot/test/?keyword=farmers
```

**First question to ask:**
```bash
curl -X POST http://127.0.0.1:8000/chatbot/ask/ \
  -H "Content-Type: application/json" \
  -d '{
    "keyword": "farmers",
    "question": "Based on the data, what are farmers in Chhattisgarh facing?"
  }'
```

Get your API key and start chatting! 🚀
