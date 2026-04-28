import os
from dotenv import load_dotenv

load_dotenv()

print("Testing all connections...\n")

# Test 1 - Environment variables loaded
print("1. Checking API keys are loaded...")
keys = {
    "ANTHROPIC_API_KEY": os.getenv("ANTHROPIC_API_KEY"),
    "LANGCHAIN_API_KEY": os.getenv("LANGCHAIN_API_KEY"),
    "NEWS_API_KEY": os.getenv("NEWS_API_KEY"),
    "TELEGRAM_BOT_TOKEN": os.getenv("TELEGRAM_BOT_TOKEN"),
}
for name, value in keys.items():
    status = "✅ Found" if value else "❌ Missing"
    print(f"   {name}: {status}")

# Test 2 - Claude API
print("\n2. Testing Claude API...")
try:
    import anthropic
    client = anthropic.Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=50,
        messages=[{"role": "user", "content": "Say OK"}]
    )
    print(f"   ✅ Claude connected: {message.content[0].text}")
except Exception as e:
    print(f"   ❌ Claude failed: {e}")

# Test 3 - NewsAPI
print("\n3. Testing NewsAPI...")
try:
    from newsapi import NewsApiClient
    newsapi = NewsApiClient(api_key=os.getenv("NEWS_API_KEY"))
    top = newsapi.get_top_headlines(category="business", language="en", page_size=1)
    print(f"   ✅ NewsAPI connected: Got {top['totalResults']} articles")
except Exception as e:
    print(f"   ❌ NewsAPI failed: {e}")

# Test 4 - yfinance
print("\n4. Testing yfinance...")
try:
    import yfinance as yf
    ticker = yf.Ticker("AAPL")
    price = ticker.fast_info.last_price
    print(f"   ✅ yfinance connected: AAPL = ${price:.2f}")
except Exception as e:
    print(f"   ❌ yfinance failed: {e}")

# Test 5 - LangSmith
print("\n5. Testing LangSmith...")
try:
    from langsmith import Client
    client = Client()
    projects = list(client.list_projects())
    print(f"   ✅ LangSmith connected: {len(projects)} project(s) found")
except Exception as e:
    print(f"   ❌ LangSmith failed: {e}")

print("\n--- Smoke test complete ---")