import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai import Agent, Task, Crew, LLM
from dotenv import load_dotenv
from tools.news_data import get_top_financial_news, get_news_by_keyword

load_dotenv()

# ── THE BRAIN ─────────────────────────────────────────────────
claude = LLM(
    model="claude-sonnet-4-5",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.3
)

# ── THE AGENT ─────────────────────────────────────────────────
# This agent's personality is a news editor — cuts through noise,
# finds the stories that actually move markets
news_analyst = Agent(
    role="Financial News Analyst",
    goal="Read financial headlines and extract only the news that actually matters for investors",
    backstory="""You are a senior financial news editor at Bloomberg with 15 years 
    of experience. You read hundreds of headlines daily and instantly know which 
    stories will move markets and which are noise. You are concise, direct, and 
    always explain WHY a story matters to investors. You never sensationalise.""",
    llm=claude,
    verbose=True
)

def run_news_analyst():
    # Fetch live news using our data tool
    top_news = get_top_financial_news(10)
    fed_news = get_news_by_keyword("Federal Reserve interest rates", 3)
    earnings_news = get_news_by_keyword("earnings results", 3)

    task = Task(
        description=f"""
        Analyse the following financial news and produce a structured report.
        Focus only on news that could impact stock prices or investor decisions.

        TOP HEADLINES:
        {top_news}

        FEDERAL RESERVE NEWS:
        {fed_news}

        EARNINGS NEWS:
        {earnings_news}

        Your report must include:
        1. Top 3 most market-moving stories and WHY they matter
        2. Any Federal Reserve or interest rate developments
        3. Any significant earnings or corporate news
        4. Overall news sentiment (positive/negative/neutral for markets)
        5. One paragraph news summary for investors
        """,
        expected_output="A structured news analysis report with top stories, Fed news, earnings, sentiment and summary",
        agent=news_analyst
    )

    crew = Crew(
        agents=[news_analyst],
        tasks=[task],
        verbose=True
    )

    result = crew.kickoff()
    return result


if __name__ == "__main__":
    print("📰 Running News Analyst Agent...\n")
    result = run_news_analyst()
    print("\n" + "="*50)
    print("NEWS ANALYST OUTPUT:")
    print("="*50)
    print(result)