# main.py
from fastapi import FastAPI
from app.routes import analyze

app = FastAPI(title="Market Analysis API")

app.include_router(analyze.router)