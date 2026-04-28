import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from tools.market_data import get_market_snapshot
from tools.news_data import get_top_financial_news

load_dotenv()

# ── THE BRAIN ─────────────────────────────────────────────────
claude = LLM(
    model="claude-sonnet-4-5",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.4  # Slightly higher — sentiment needs some nuance
)

# ── THE AGENT ─────────────────────────────────────────────────
# This agent's personality is a market psychologist —
# reads between the lines of numbers AND news to detect mood
sentiment_agent = Agent(
    role="Market Sentiment Analyst",
    goal="Cross-reference market prices and news to determine the true emotional state of the market",
    backstory="""You are a behavioural finance expert who has studied market 
    psychology for 20 years. You understand that markets are driven by fear 
    and greed, not just numbers. You read price action AND news together to 
    detect what investors are actually feeling — not what they're saying. 
    You identify when sentiment is diverging from fundamentals, which is 
    often where the biggest opportunities and risks hide.""",
    llm=claude,
    verbose=True
)


def run_sentiment_agent(market_report: str = None, news_report: str = None):
    # If no reports passed in, fetch fresh data
    if not market_report:
        market_report = get_market_snapshot()
    if not news_report:
        news_report = get_top_financial_news(10)

    task = Task(
        description=f"""
        Analyse the following market data AND news together to determine 
        the true sentiment and emotional state of the market right now.

        MARKET DATA:
        {market_report}

        NEWS DATA:
        {news_report}

        Your sentiment report must include:
        1. Overall sentiment score: Fear / Greed / Neutral (with intensity: Mild/Moderate/Extreme)
        2. Where prices and news AGREE on sentiment
        3. Where prices and news DIVERGE (this is the most important signal)
        4. Key emotional drivers right now (what is investors are most afraid of or excited about)
        5. Sentiment trend — is fear/greed increasing or decreasing?
        6. One paragraph sentiment summary
        """,
        expected_output="A structured sentiment report with score, agreement/divergence analysis, emotional drivers and summary",
        agent=sentiment_agent
    )

    crew = Crew(
        agents=[sentiment_agent],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    print("🧠 Running Sentiment Agent...\n")
    result = run_sentiment_agent()
    print("\n" + "="*50)
    print("SENTIMENT AGENT OUTPUT:")
    print("="*50)
    print(result)