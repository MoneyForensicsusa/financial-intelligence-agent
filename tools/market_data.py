import yfinance as yf
from datetime import datetime

# Major market indexes we track
WATCHLIST = ["SPY", "QQQ", "AAPL", "MSFT", "NVDA", "TSLA", "AMZN", "META", "GOOGL", "BTC-USD"]

def get_market_snapshot():
    """
    Fetches live price data for all tickers in our watchlist.
    Returns a clean summary string the agents can read and analyse.
    """
    print("📊 Fetching live market data...")
    results = []

    for symbol in WATCHLIST:
        try:
            ticker = yf.Ticker(symbol)
            info = ticker.fast_info

            current_price = info.last_price
            prev_close = info.previous_close

            if current_price and prev_close:
                change = current_price - prev_close
                change_pct = (change / prev_close) * 100
                direction = "🟢" if change >= 0 else "🔴"

                results.append(
                    f"{direction} {symbol}: ${current_price:.2f} "
                    f"({change_pct:+.2f}%)"
                )
        except Exception as e:
            results.append(f"⚠️ {symbol}: Error fetching data")

    snapshot = "\n".join(results)
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return f"MARKET SNAPSHOT — {timestamp}\n{'='*40}\n{snapshot}"


def get_ticker_detail(symbol: str):
    """
    Gets detailed info on a specific stock.
    Used when agents need to dig deeper into one company.
    """
    try:
        ticker = yf.Ticker(symbol)
        info = ticker.info

        return {
            "symbol": symbol,
            "name": info.get("longName", "N/A"),
            "price": info.get("currentPrice", "N/A"),
            "52w_high": info.get("fiftyTwoWeekHigh", "N/A"),
            "52w_low": info.get("fiftyTwoWeekLow", "N/A"),
            "market_cap": info.get("marketCap", "N/A"),
            "pe_ratio": info.get("trailingPE", "N/A"),
            "summary": info.get("longBusinessSummary", "N/A")[:300]
        }
    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    # Test it directly
    print(get_market_snapshot())
    print("\n--- AAPL Detail ---")
    detail = get_ticker_detail("AAPL")
    for key, value in detail.items():
        print(f"{key}: {value}")