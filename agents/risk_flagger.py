import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from tools.market_data import get_market_snapshot
from tools.news_data import get_top_financial_news, get_news_by_keyword

load_dotenv()

# ── THE BRAIN ─────────────────────────────────────────────────
claude = LLM(
    model="claude-sonnet-4-5",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.2  # Very low — risk analysis must be precise and conservative
)

# ── THE AGENT ─────────────────────────────────────────────────
# This agent's personality is a risk manager — always looking
# for what could go wrong, never complacent
risk_flagger = Agent(
    role="Financial Risk Manager",
    goal="Identify and flag all significant risks that could harm investors in the current market environment",
    backstory="""You are a chief risk officer at a major investment bank with 
    25 years of experience. You have lived through the 2008 financial crisis, 
    the COVID crash, and multiple market cycles. Your job is to find what 
    everyone else is missing — the hidden risks, the warning signs, the 
    canaries in the coal mine. You are not a pessimist, but you are ruthlessly 
    honest about danger. You rate every risk by severity and probability. 
    You have saved portfolios by speaking up when others stayed silent.""",
    llm=claude,
    verbose=True
)


def run_risk_flagger(market_report: str = None, news_report: str = None):
    if not market_report:
        market_report = get_market_snapshot()
    if not news_report:
        news_report = get_top_financial_news(10)
        news_report += "\n\n" + get_news_by_keyword("market crash risk", 3)
        news_report += "\n\n" + get_news_by_keyword("recession warning", 3)

    task = Task(
        description=f"""
        Analyse the following market data and news to identify ALL significant 
        risks facing investors right now. Be thorough — missing a risk is worse 
        than flagging a false alarm.

        MARKET DATA:
        {market_report}

        NEWS & INTELLIGENCE:
        {news_report}

        Your risk report must include:
        1. TOP RISKS — List each risk with:
           - Risk name
           - Severity: CRITICAL / HIGH / MEDIUM / LOW
           - Probability: HIGH / MEDIUM / LOW
           - Time horizon: IMMEDIATE (today) / SHORT (1-4 weeks) / MEDIUM (1-3 months)
           - Why it matters
        2. MOST URGENT risk requiring immediate attention
        3. HIDDEN RISKS — risks others might be missing
        4. RISK INTERACTIONS — where multiple risks compound each other
        5. Overall risk level: EXTREME / HIGH / ELEVATED / MODERATE / LOW
        6. One paragraph risk summary
        """,
        expected_output="A structured risk report with rated risks, urgent flags, hidden risks, interactions and overall level",
        agent=risk_flagger
    )

    crew = Crew(
        agents=[risk_flagger],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    print("⚠️ Running Risk Flagger Agent...\n")
    result = run_risk_flagger()
    print("\n" + "="*50)
    print("RISK FLAGGER OUTPUT:")
    print("="*50)
    print(result)