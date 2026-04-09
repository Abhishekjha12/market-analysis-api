# app/services/data_collector.py
import httpx

async def fetch_market_data(sector: str):
    query = f"{sector} sector India latest news trends 2026"

    url = "https://duckduckgo.com/html/"
    params = {"q": query}

    async with httpx.AsyncClient() as client:
        response = await client.get(url, params=params)

    return response.text[:3000]