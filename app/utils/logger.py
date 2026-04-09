from app.utils.logger import logger

logger.info(f"Analyzing sector: {sector}")
# app/utils/logger.py
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)