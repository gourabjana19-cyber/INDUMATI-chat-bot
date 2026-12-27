import logging
import httpx

from src.config import GEMINI_URL, GEMINI_API_KEY
from src.persona import get_system_prompt

logger = logging.getLogger(__name__)


class GeminiService:

    @staticmethod
    async def generate_reply(
        history: list[dict],
        user_name: str = "jaan"
    ) -> str:
        """Sends chat history to Gemini and returns its response."""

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

        try:
            async with httpx.AsyncClient(timeout=30.0) as client:
                response = await client.post(
                    GEMINI_URL,
                    headers=headers,
                    json=payload
                )

                response.raise_for_status()
                data = response.json()

            reply = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text")
            )

            if not reply:
                raise RuntimeError("Gemini returned an empty response.")

            return reply

        except httpx.TimeoutException:
            logger.error("Gemini API request timed out.")
            raise RuntimeError("The AI service took too long to respond.")

        except httpx.HTTPStatusError as error:
            logger.error(
                "Gemini API returned HTTP status %s",
                error.response.status_code
            )
            raise RuntimeError("Gemini API request failed.")

        except httpx.RequestError:
            logger.exception("Gemini network connection failed.")
            raise RuntimeError("Unable to connect to Gemini.")

        except (ValueError, KeyError, IndexError, TypeError):
            logger.exception("Invalid response received from Gemini.")
            raise RuntimeError("Invalid response from Gemini.")