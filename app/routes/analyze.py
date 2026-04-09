# app/routes/analyze.py
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import PlainTextResponse

from app.services.data_service import fetch_market_data
from app.services.ai_service import generate_report
from app.core.security import verify_token
from app.core.rate_limit import rate_limit
from app.utils.validators import clean_sector_input
from app.core.session import track_session  # <-- import this

router = APIRouter()

@router.get(
    "/analyze/{sector}",
    summary="Analyze Indian market sector",
    description="Fetches latest market data and generates a structured markdown report with trends, opportunities, risks, and conclusion.",
    response_description="Markdown formatted market analysis report"
)
async def analyze_sector(
    sector: str,
    user=Depends(verify_token)
):
    try:
        sector = clean_sector_input(sector)

        await rate_limit(user)
        track_session(user)  # ✅ correct placement

        data = await fetch_market_data(sector)
        report = await generate_report(sector, data)

        # ✅ return markdown properly
        return PlainTextResponse(
            content=report,
            media_type="text/markdown"
        )

    except ValueError as ve:
        raise HTTPException(status_code=400, detail=str(ve))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))