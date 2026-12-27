import os
import logging
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

if not GEMINI_API_KEY or not TELEGRAM_BOT_TOKEN:
    raise ValueError(
        "CRITICAL: GEMINI_API_KEY or TELEGRAM_BOT_TOKEN is missing."
    )

# Model Configuration
MODEL_NAME = "gemini-3.5-flash-lite"

GEMINI_URL = (
    f"https://generativelanguage.googleapis.com/v1beta/models/"
    f"{MODEL_NAME}:generateContent"
)

# Logging Setup
def setup_logging():
    logging.basicConfig(
        format="%(asctime)s - [%(levelname)s] - %(name)s - %(message)s",
        level=logging.INFO,
    )

    # Suppress verbose HTTP logs from libraries
    logging.getLogger("httpx").setLevel(logging.WARNING)