import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv

# Import all 4 agents' run functions
from agents.market_scanner import run_market_scanner
from agents.news_analyst import run_news_analyst
from agents.sentiment_agent import run_sentiment_agent
from agents.risk_flagger import run_risk_flagger
from config.telegram_sender import send_briefing_sync

load_dotenv()

# ── THE BRAIN ─────────────────────────────────────────────────
claude = LLM(
    model="claude-sonnet-4-5",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.3
)

# ── THE AGENT ─────────────────────────────────────────────────
# The Orchestrator is the chief editor — takes all 4 reports
# and writes the final daily briefing
orchestrator = Agent(
    role="Chief Financial Intelligence Orchestrator",
    goal="Synthesise all market intelligence into one clear, actionable daily briefing",
    backstory="""You are the chief intelligence officer at a top hedge fund. 
    Every morning you receive reports from your market scanner, news analyst, 
    sentiment analyst and risk manager. Your job is to synthesise everything 
    into one clean, concise briefing that a busy investor can read in 2 minutes 
    and know exactly what matters today. You cut through noise ruthlessly. 
    You lead with the most important thing. You are direct, clear and always 
    end with 3 specific action points.""",
    llm=claude,
    verbose=True
)


def run_orchestrator():
    print("\n" + "="*60)
    print("🤖 MULTI-AGENT FINANCIAL INTELLIGENCE SYSTEM STARTING")
    print("="*60)

    # Step 1 — Run all 4 agents and collect their reports
    print("\n📊 Step 1/4: Running Market Scanner...")
    market_report = str(run_market_scanner())

    print("\n📰 Step 2/4: Running News Analyst...")
    news_report = str(run_news_analyst())

    print("\n🧠 Step 3/4: Running Sentiment Agent...")
    sentiment_report = str(run_sentiment_agent(
        market_report=market_report,
        news_report=news_report
    ))

    print("\n⚠️  Step 4/4: Running Risk Flagger...")
    risk_report = str(run_risk_flagger(
        market_report=market_report,
        news_report=news_report
    ))

    print("\n🎯 Orchestrating final briefing...")

    # Step 2 — Give all 4 reports to the Orchestrator
    task = Task(
        description=f"""
        You have received intelligence reports from 4 specialist agents.
        Synthesise everything into one clean daily briefing.

        MARKET SCANNER REPORT:
        {market_report}

        NEWS ANALYST REPORT:
        {news_report}

        SENTIMENT ANALYST REPORT:
        {sentiment_report}

        RISK MANAGER REPORT:
        {risk_report}

        Your final briefing must follow this exact format:

        🌅 DAILY FINANCIAL BRIEFING — [DATE]
        ════════════════════════════════

        📊 MARKET PULSE
        [2-3 sentences on overall market direction and top movers]

        📰 TOP STORY
        [The single most important news story and why it matters]

        🧠 MARKET MOOD
        [One sentence sentiment score and what's driving it]

        ⚠️ RISK ALERT
        [The #1 risk to watch today — severity and why]

        🎯 3 ACTION POINTS
        1. [Specific action]
        2. [Specific action]
        3. [Specific action]

        ════════════════════════════════
        Powered by Money Forensics Intelligence System
        """,
        expected_output="A clean formatted daily briefing following the exact template provided",
        agent=orchestrator
    )

    crew = Crew(
        agents=[orchestrator],
        tasks=[task],
        verbose=False  # Keep final output clean
    )

    result = crew.kickoff()

    # Send the final briefing to Telegram
    print("\n📱 Sending briefing to Telegram...")
    send_briefing_sync(str(result))
    print("✅ Briefing delivered to Telegram")

    return result


if __name__ == "__main__":
    result = run_orchestrator()
    print("\n\n")
    print("="*60)
    print("🌅 FINAL MORNING BRIEFING")
    print("="*60)
    print(result)