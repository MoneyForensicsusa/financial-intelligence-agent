import streamlit as st
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime
from tools.market_data import get_market_snapshot, get_ticker_detail
from tools.news_data import get_top_financial_news

# ── PAGE CONFIG ───────────────────────────────────────────────
st.set_page_config(
    page_title="Financial Intelligence System",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── CUSTOM CSS ────────────────────────────────────────────────
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #00ff88;
        text-align: center;
        padding: 1rem 0;
    }
    .sub-header {
        font-size: 1rem;
        color: #888;
        text-align: center;
        margin-top: -1rem;
        margin-bottom: 2rem;
    }
    .metric-card {
        background: #1a1a2e;
        border-radius: 10px;
        padding: 1rem;
        border: 1px solid #333;
    }
    .agent-active {
        color: #00ff88;
        font-weight: bold;
    }
    .agent-idle {
        color: #888;
    }
    .risk-extreme { color: #ff4444; font-weight: bold; }
    .risk-high { color: #ff8800; font-weight: bold; }
    .risk-elevated { color: #ffcc00; font-weight: bold; }
    .risk-moderate { color: #88ff00; font-weight: bold; }
</style>
""", unsafe_allow_html=True)

# ── HEADER ────────────────────────────────────────────────────
st.markdown('<div class="main-header">🧠 Financial Intelligence System</div>',
            unsafe_allow_html=True)
st.markdown(
    f'<div class="sub-header">Powered by Money Forensics | Last updated: {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</div>',
    unsafe_allow_html=True)

# ── AGENT STATUS ──────────────────────────────────────────────
st.markdown("### 🤖 Agent Status")
col1, col2, col3, col4, col5 = st.columns(5)

agents = [
    ("📊", "Market Scanner", "Monitors live prices"),
    ("📰", "News Analyst", "Reads headlines"),
    ("🧠", "Sentiment Agent", "Reads market mood"),
    ("⚠️", "Risk Flagger", "Hunts danger signals"),
    ("🎯", "Orchestrator", "Synthesises briefing"),
]

for col, (icon, name, desc) in zip([col1, col2, col3, col4, col5], agents):
    with col:
        st.markdown(f"""
        <div class="metric-card" style="text-align:center">
            <div style="font-size:2rem">{icon}</div>
            <div style="font-weight:bold;color:#00ff88">{name}</div>
            <div style="font-size:0.8rem;color:#888">{desc}</div>
            <div style="color:#00ff88;margin-top:0.5rem">● READY</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ── LIVE MARKET DATA ──────────────────────────────────────────
st.markdown("### 📊 Live Market Data")

if st.button("🔄 Refresh Market Data", type="primary"):
    st.cache_data.clear()

@st.cache_data(ttl=300)  # Cache for 5 minutes
def fetch_market_data():
    return get_market_snapshot()

with st.spinner("Fetching live market data..."):
    market_data = fetch_market_data()

# Parse and display market data
lines = market_data.split('\n')
ticker_data = []
for line in lines:
    if '$' in line and '%' in line:
        ticker_data.append(line.strip())

if ticker_data:
    cols = st.columns(5)
    for i, ticker_line in enumerate(ticker_data[:10]):
        col = cols[i % 5]
        with col:
            is_up = '🟢' in ticker_line
            color = "#00ff88" if is_up else "#ff4444"
            st.markdown(f"""
            <div class="metric-card" style="text-align:center;margin-bottom:0.5rem">
                <div style="color:{color};font-size:0.9rem">{ticker_line}</div>
            </div>
            """, unsafe_allow_html=True)

st.markdown("---")

# ── LATEST NEWS ───────────────────────────────────────────────
st.markdown("### 📰 Latest Financial Headlines")

@st.cache_data(ttl=600)  # Cache for 10 minutes
def fetch_news():
    return get_top_financial_news(6)

with st.spinner("Fetching latest news..."):
    news_data = fetch_news()

news_lines = news_data.split('\n')
headlines = []
current_headline = ""
for line in news_lines:
    if line.strip() and line[0].isdigit() and '.' in line[:3]:
        if current_headline:
            headlines.append(current_headline.strip())
        current_headline = line
    elif current_headline and line.strip():
        current_headline += " " + line.strip()

if current_headline:
    headlines.append(current_headline.strip())

col1, col2 = st.columns(2)
for i, headline in enumerate(headlines[:6]):
    col = col1 if i % 2 == 0 else col2
    with col:
        st.markdown(f"""
        <div class="metric-card" style="margin-bottom:0.5rem;padding:0.8rem">
            <div style="color:#ccc;font-size:0.85rem">{headline[:200]}...</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown("---")

# ── RUN FULL SYSTEM ───────────────────────────────────────────
st.markdown("### 🚀 Run Intelligence System")

col1, col2 = st.columns([2, 1])
with col1:
    st.info("Click the button below to run all 5 agents and generate today's briefing. This takes 2-3 minutes.")

with col2:
    run_button = st.button("🧠 Generate Daily Briefing", type="primary", use_container_width=True)

if run_button:
    st.markdown("#### 🔄 Running Agents...")

    progress_bar = st.progress(0)
    status_text = st.empty()
    briefing_container = st.empty()

    try:
        status_text.text("📊 Agent 1/5: Market Scanner running...")
        progress_bar.progress(10)
        from tools.market_data import get_market_snapshot
        market_report_raw = get_market_snapshot()
        progress_bar.progress(20)

        status_text.text("📰 Agent 2/5: News Analyst running...")
        progress_bar.progress(30)
        from agents.news_analyst import run_news_analyst
        news_report = str(run_news_analyst())
        progress_bar.progress(50)

        status_text.text("🧠 Agent 3/5: Sentiment Agent running...")
        from agents.sentiment_agent import run_sentiment_agent
        sentiment_report = str(run_sentiment_agent(
            market_report=market_report_raw,
            news_report=news_report
        ))
        progress_bar.progress(65)

        status_text.text("⚠️ Agent 4/5: Risk Flagger running...")
        from agents.risk_flagger import run_risk_flagger
        risk_report = str(run_risk_flagger(
            market_report=market_report_raw,
            news_report=news_report
        ))
        progress_bar.progress(80)

        status_text.text("🎯 Agent 5/5: Orchestrator synthesising...")
        from agents.orchestrator import run_orchestrator
        final_briefing = str(run_orchestrator())
        progress_bar.progress(100)

        status_text.text("✅ All agents complete!")

        st.success("✅ Daily briefing generated and sent to Telegram!")
        st.markdown("#### 🌅 Today's Briefing")
        st.markdown(final_briefing)

    except Exception as e:
        st.error(f"❌ Error running agents: {str(e)}")
        progress_bar.progress(0)

st.markdown("---")

# ── FOOTER ────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center;color:#555;font-size:0.8rem;padding:1rem">
    🧠 Financial Intelligence System | Built by Ifechukwu Eyeh | Austin, TX<br>
    Stack: CrewAI • Claude API • LangSmith • yfinance • NewsAPI • Streamlit
</div>
""", unsafe_allow_html=True)