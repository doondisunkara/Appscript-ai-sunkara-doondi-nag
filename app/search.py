from duckduckgo_search import ddg

def fetch_market_news(sector: str):
    query = f"India {sector} sector market news 2025"
    results = ddg(query, max_results=5)
    return [r["body"] for r in results]
