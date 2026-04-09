# app/core/rate_limiter.py
import time
from fastapi import HTTPException
from app.core.config import settings

requests_log = {}

async def rate_limit(user: str):
    now = time.time()

    if user not in requests_log:
        requests_log[user] = []

    # Clean old requests
    requests_log[user] = [
        t for t in requests_log[user]
        if now - t < settings.RATE_WINDOW
    ]

    if len(requests_log[user]) >= settings.RATE_LIMIT:
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded"
        )

    requests_log[user].append(now)