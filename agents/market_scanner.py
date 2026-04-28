import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from tools.market_data import get_market_snapshot

load_dotenv()

# ── THE BRAIN ─────────────────────────────────────────────────
# We tell CrewAI to use Claude as the LLM for this agent
# temperature=0.3 means more factual, less creative responses
claude = LLM(
    model="claude-sonnet-4-5",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.3
)

# ── THE AGENT ─────────────────────────────────────────────────
# role = job title
# goal = what they're trying to achieve
# backstory = gives Claude context on how to think and behave
market_scanner = Agent(
    role="Market Scanner",
    goal="Fetch and summarise live market data across major stocks and indexes",
    backstory="""You are a senior market data analyst at a hedge fund.
    Your job is to monitor markets in real time and produce clean,
    accurate snapshots of market conditions. You are precise, factual,
    and never speculate. You report what the numbers say.""",
    llm=claude,
    verbose=True
)

def run_market_scanner():
    # Fetch live market data using our data tool
    market_data = get_market_snapshot()

    # Give the agent its task
    task = Task(
        description=f"""
        Analyse the following live market data and produce a structured report.

        {market_data}

        Your report must include:
        1. Overall market direction (bullish/bearish/mixed)
        2. Top 3 biggest movers up and top 3 biggest movers down
        3. Any notable patterns you observe
        4. A one paragraph market summary
        """,
        expected_output="A structured market analysis report with overall direction, top movers, and summary",
        agent=market_scanner
    )

    # Create the crew with this one agent and kick it off
    crew = Crew(
        agents=[market_scanner],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    print("🚀 Running Market Scanner Agent...\n")
    result = run_market_scanner()
    print("\n" + "="*50)
    print("MARKET SCANNER OUTPUT:")
    print("="*50)
    print(result)