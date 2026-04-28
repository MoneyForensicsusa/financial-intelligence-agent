# 🧠 Multi-Agent Financial Intelligence System

> An autonomous multi-agent AI system that monitors financial markets, analyses news, reads market sentiment, flags risks, and delivers a daily intelligence briefing — built by Ifechukwu Eyeh, AI Automation Engineer, Austin TX.

---

## 🎯 What It Does

This system runs 5 specialised AI agents that work as a team every day:

1. **Market Scanner** — Fetches live prices for 10 major stocks and crypto
2. **News Analyst** — Reads live financial headlines and extracts what matters
3. **Sentiment Agent** — Cross-references prices and news to read market mood
4. **Risk Flagger** — Identifies hidden risks and danger signals
5. **Orchestrator** — Synthesises all 4 reports into one clean daily briefing and sends to Telegram

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| Python 3.11 | Core language |
| CrewAI 1.14 | Multi-agent orchestration framework |
| Claude API (Anthropic) | LLM brain powering all 5 agents |
| LangSmith | Agent observability and run tracing |
| yfinance | Live stock market data |
| NewsAPI | Live financial headlines |
| Streamlit | Live monitoring dashboard |
| Telegram Bot API | Daily briefing delivery |
| Railway | 24/7 cloud deployment |

---

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- API keys for: Anthropic Claude, NewsAPI, LangSmith, Telegram Bot

### Installation

Clone the repo and set up your environment:

```bash
git clone https://github.com/MoneyForensicsusa/financial-intelligence-agent.git
cd financial-intelligence-agent
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Environment Variables

Create a `.env` file with the following keys:

```
ANTHROPIC_API_KEY=your_key_here
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=financial-intelligence-agent
NEWS_API_KEY=your_newsapi_key
TELEGRAM_BOT_TOKEN=your_telegram_token
TELEGRAM_CHAT_ID=your_chat_id
```

### Run the System

```bash
# Run all 5 agents and deliver briefing to Telegram
python agents/orchestrator.py

# Launch the live dashboard
python -m streamlit run dashboard/app.py

# Test all connections
python config/test_connections.py
```

---

## 📁 Project Structure

```
financial-intelligence-agent/
├── agents/
│   ├── market_scanner.py
│   ├── news_analyst.py
│   ├── sentiment_agent.py
│   ├── risk_flagger.py
│   └── orchestrator.py
├── tools/
│   ├── market_data.py
│   └── news_data.py
├── config/
│   ├── telegram_sender.py
│   └── test_connections.py
├── dashboard/
│   └── app.py
├── requirements.txt
└── README.md
```

---

## 🔑 Key Engineering Decisions

**Why CrewAI?** Industry-standard multi-agent framework with 450M+ monthly workflows. Using a framework demonstrates production-level thinking vs raw script chaining.

**Why LangSmith?** Every agent run is traced, logged and monitored. This is what separates a portfolio project from a production system — full observability.

**Why Claude API?** Anthropic's Claude delivers the most reliable and nuanced financial analysis among available LLMs.

**Why separate agents?** Each agent has a specialised role and persona. The Sentiment Agent thinks differently from the Risk Flagger — specialisation produces better outputs than a single generalist prompt.

---

## 👨‍💻 Author

**Ifechukwu Wonderful Eyeh**
AI Automation Engineer and Cloud Architect | Austin, TX

- Portfolio: moneyforensicsusa.github.io
- LinkedIn: linkedin.com/in/ifechukwu-e-802a38138
- Email: wonderfuleyeh25@gmail.com
- GitHub: github.com/MoneyForensicsusa

---

## 📜 License

MIT License