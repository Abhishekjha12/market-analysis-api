# app/services/ai_analyzer.py
import google.generativeai as genai
from app.core.config import settings

genai.configure(api_key=settings.GEMINI_API_KEY)

async def generate_report(sector: str, data: str):
    model = genai.GenerativeModel("gemini-pro")

    prompt = f"""
You are a financial analyst.

Analyze the {sector} sector in India using the data below:

{data}

Return ONLY a structured markdown report:

# {sector.title()} Sector Analysis (India)

## Overview
## Current Trends
## Opportunities
## Risks
## Conclusion
"""

    response = model.generate_content(prompt)
    return response.text