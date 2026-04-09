# app/utils/helpers.py
import re

def clean_sector_input(sector: str) -> str:
    sector = sector.strip().lower()
    if not re.match("^[a-zA-Z ]+$", sector):
        raise ValueError("Invalid sector format")
    return sector