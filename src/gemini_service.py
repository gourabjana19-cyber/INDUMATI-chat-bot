import logging
import httpx
from src.config import GEMINI_URL, GEMINI_API_KEY
from src.persona import get_system_prompt

logger = logging.getLogger(__name__)


class GeminiService:
    @staticmethod
    async def generate_reply(history: list[dict], user_name: str = "jaan") -> str:
        """Sends chat history to Gemini with the user's custom name."""

        payload = {
            "system_instruction": {
                "parts": [{"text": get_system_prompt(user_name)}]
            },
            "contents": history
        }

        headers = {
            "x-goog-api-key": GEMINI_API_KEY,
            "Content-Type": "application/json"
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                GEMINI_URL,
                headers=headers,
                json=payload
            )

            data = response.json()

        if response.status_code == 200:
            return data["candidates"][0]["content"]["parts"][0]["text"]

        error_msg = data.get("error", {}).get("message", "Unknown API error")
        logger.error(f"Gemini API Error: {error_msg}")
        raise RuntimeError(error_msg)