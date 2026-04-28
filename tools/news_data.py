import os
from newsapi import NewsApiClient
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

newsapi = NewsApiClient(api_key=os.getenv("NEWS_API_KEY"))

# Keywords we care about for financial news
FINANCIAL_KEYWORDS = [
    "stock market", "Federal Reserve", "inflation", "earnings",
    "recession", "interest rates", "Wall Street", "S&P 500",
    "cryptocurrency", "bitcoin", "economy"
]


def get_top_financial_news(max_articles: int = 10):
    """
    Fetches top financial headlines from major sources.
    Returns a clean formatted string agents can read.
    """
    print("📰 Fetching latest financial news...")

    try:
        response = newsapi.get_top_headlines(
            category="business",
            language="en",
            page_size=max_articles
        )

        articles = response.get("articles", [])

        if not articles:
            return "No articles found."

        results = []
        for i, article in enumerate(articles, 1):
            title = article.get("title", "No title")
            source = article.get("source", {}).get("name", "Unknown")
            published = article.get("publishedAt", "")[:10]
            description = article.get("description", "No description")

            results.append(
                f"{i}. [{source}] {title}\n"
                f"   {description}\n"
                f"   Published: {published}"
            )

        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        news_block = "\n\n".join(results)

        return f"TOP FINANCIAL NEWS — {timestamp}\n{'='*40}\n{news_block}"

    except Exception as e:
        return f"Error fetching news: {str(e)}"


def get_news_by_keyword(keyword: str, max_articles: int = 5):
    """
    Searches for news articles about a specific topic.
    Agents use this to dig deeper into a specific story.
    """
    print(f"🔍 Searching news for: {keyword}")

    try:
        from_date = (datetime.now() - timedelta(days=2)).strftime("%Y-%m-%d")

        response = newsapi.get_everything(
            q=keyword,
            language="en",
            from_param=from_date,
            sort_by="relevancy",
            page_size=max_articles
        )

        articles = response.get("articles", [])

        if not articles:
            return f"No recent articles found for: {keyword}"

        results = []
        for i, article in enumerate(articles, 1):
            title = article.get("title", "No title")
            source = article.get("source", {}).get("name", "Unknown")
            description = article.get("description", "No description")

            results.append(
                f"{i}. [{source}] {title}\n"
                f"   {description}"
            )

        return f"NEWS SEARCH: '{keyword}'\n{'='*40}\n" + "\n\n".join(results)

    except Exception as e:
        return f"Error searching news: {str(e)}"


if __name__ == "__main__":
    # Test both functions
    print(get_top_financial_news(5))
    print("\n\n")
    print(get_news_by_keyword("Federal Reserve", 3))