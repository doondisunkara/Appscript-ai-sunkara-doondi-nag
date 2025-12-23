from fastapi import FastAPI, Depends
from app.auth import authenticate
from app.rate_limiter import rate_limit
from app.search import fetch_market_news
from app.ai_analysis import analyze_sector
from app.report import generate_markdown

app = FastAPI(title="Trade Opportunities API")

@app.get("/analyze/{sector}")
def analyze_sector_api(
    sector: str,
    auth=Depends(authenticate)
):
    rate_limit("default_user")

    news = fetch_market_news(sector)
    analysis = analyze_sector(sector, news)
    markdown = generate_markdown(sector, analysis)

    return {
        "sector": sector,
        "report": markdown
    }
