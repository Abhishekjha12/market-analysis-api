# app/core/security.py
from fastapi import HTTPException, Header
from app.core.config import settings

def verify_token(x_api_key: str = Header(...)):
    if x_api_key != settings.API_KEY:
        raise HTTPException(status_code=401, detail="Unauthorized")
    return x_api_key