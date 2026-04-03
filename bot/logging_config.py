from loguru import logger
import os

LOG_DIR = "logs"
os.makedirs(LOG_DIR, exist_ok=True)

logger.add(
    f"{LOG_DIR}/trading_bot.log",
    rotation="1 MB",
    level="INFO",
    format="{time} | {level} | {message}"
)