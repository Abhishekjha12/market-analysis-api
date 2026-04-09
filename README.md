# 📊 Market Analysis API (FastAPI + Gemini)

A FastAPI-based backend service that analyzes Indian market sectors and generates structured **trade opportunity reports** using AI (Google Gemini).

---

## 🚀 Features

- 🔍 Sector-based market analysis (e.g., pharmaceuticals, technology, agriculture)
- 🤖 AI-powered insights using Gemini API
- 🌐 Real-time data collection via web search
- 🔐 API key authentication
- ⚡ Rate limiting (per user/session)
- 📄 Markdown report generation
- 🧠 Clean modular architecture

---

## 🏗️ Project Structure


app/
│── main.py
│
├── core/
│ ├── config.py
│ ├── security.py
│ ├── rate_limiter.py
│ ├── session.py
│
├── routes/
│ └── analyze.py
│
├── services/
│ ├── ai_analyzer.py
│ ├── data_collector.py
│
├── models/
│ └── schemas.py
│
├── utils/
│ ├── helpers.py
│ └── logger.py


---

## ⚙️ Setup Instructions

### 1. Clone Repository

```bash
git clone https://github.com/your-username/market-analysis-api.git
cd market-analysis-api
2. Create Virtual Environment
python -m venv venv
venv\Scripts\activate   # Windows
3. Install Dependencies
pip install -r requirements.txt
4. Configure Environment Variables

Create a .env file in root:

API_KEY=your_secure_api_key
GEMINI_API_KEY=your_gemini_api_key
5. Run Server
uvicorn app.main:app --reload
📡 API Usage
Endpoint
GET /analyze/{sector}
Headers
x-api-key: your_secure_api_key
Example Request
GET /analyze/pharmaceuticals
📄 Sample Output (Markdown)
# Pharmaceuticals Sector Analysis (India)

## Overview
The pharmaceutical sector in India is experiencing steady growth...

## Current Trends
- Increase in exports
- Growth in generic medicines

## Opportunities
- Expansion into global markets
- Government support for manufacturing

## Risks
- Regulatory challenges
- Pricing pressures

## Conclusion
The sector presents strong medium-term investment opportunities...
🔐 Security Features
API Key Authentication (x-api-key)
Input validation (regex + sanitization)
Rate limiting (in-memory)
Session tracking per user
Environment-based configuration
⚠️ Limitations
In-memory storage (no database)
Basic scraping (not production-grade crawler)
Rate limiting resets on server restart
🧠 Tech Stack
Backend: FastAPI
AI: Google Gemini API
HTTP Client: httpx
Validation: Pydantic
Parsing: BeautifulSoup
📌 Design Decisions
Modular architecture (API → Services → Core)
Async implementation for performance
Lightweight solution aligned with 1-day constraint
Focus on clarity, scalability, and maintainability
🚀 Future Improvements
JWT-based authentication
Redis-based rate limiting
Response caching layer
Advanced news/data APIs
Docker + cloud deployment
👨‍💻 Author

Abhishek Kumar Jha
B.Tech CSE | Full Stack Developer

⭐ Notes for Reviewers
Designed with clean architecture principles
Focused on real-world backend practices
Prioritized security, validation, and error handling

---

# ✅ After This

1. Save file as:
```text
README.md
Run:
git add README.md
git commit -m "Add final README"
git push
🚀 You’re Done

👉 Your project is now:

Clean
Professional
Recruiter-ready
