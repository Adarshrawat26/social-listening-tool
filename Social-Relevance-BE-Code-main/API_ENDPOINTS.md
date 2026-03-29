# 🚀 API Endpoints Guide

## ⚡ **INSTANT Endpoints** (Read from Database)

### 📰 View Stored News
```
GET http://127.0.0.1:8000/news/view/<keyword>/
```
**Speed:** ⚡ Instant (reads from database)  
**Example:** http://127.0.0.1:8000/news/view/farmers/

Returns stored articles + KPIs immediately!

---

## 🔄 **Scraping Endpoints** (Fetch Fresh Data)

### 📰 Scrape Fresh News
```
GET http://127.0.0.1:8000/news/scrape/<keyword>/
```
**Speed:** 🐢 ~1 minute (scrapes 5 fresh articles)  
**Example:** http://127.0.0.1:8000/news/scrape/poverty/

Scrapes fresh articles from Google News and saves to database.

---

## 📊 **Dashboard Endpoints**

### Get KPIs Only
```
GET http://127.0.0.1:8000/news/kpis/<keyword>/
```
Returns just the KPI metrics for a keyword.

### Multi-Keyword Dashboard
```
POST http://127.0.0.1:8000/news/dashboard/
Body: {"keywords": ["poverty", "farmers", "healthcare"]}
```
Returns combined dashboard data.

---

## 🎯 **Quick Start**

### 1. Scrape Some Data (First Time):
```
http://127.0.0.1:8000/news/scrape/farmers/
```
Wait ~1 minute, it scrapes and saves 5 articles.

### 2. View Data Instantly (Anytime After):
```
http://127.0.0.1:8000/news/view/farmers/
```
Instant response with stored articles + KPIs!

---

## ⚠️ **Important Notes**

- **`/news/scrape/`** - Scrapes fresh data every time (slow)
- **`/news/view/`** - Reads from database (instant)
- **Always use `/view/` for fast access to scraped data**
- **Only use `/scrape/` when you want fresh articles**

---

## 🐦 **Twitter Endpoints** (Same Pattern)

### Scrape Twitter:
```
http://127.0.0.1:8000/twitter/scrape/<username>/
```
(Requires Chrome debugging)

### View Stored Tweets:
```
http://127.0.0.1:8000/twitter/view/<username>/
```

---

## 📝 **Current Database**

You already have **20 articles about "farmers"** in the database!

Try this NOW for instant results:
```
http://127.0.0.1:8000/news/view/farmers/
```

**This will load instantly! ⚡**
