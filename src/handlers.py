import logging
from telegram import Update
from telegram.ext import ContextTypes
from src.memory import memory_manager
from src.gemini_service import GeminiService

logger = logging.getLogger(__name__)


def clean_name_input(text: str) -> str:
    """Extracts the user's name from their input."""
    cleaned = text.strip()

    prefixes = [
        "my name is ", "i am ", "call me ",
        "it's ", "its ", "myself ", "naam "
    ]

    for prefix in prefixes:
        if cleaned.lower().startswith(prefix):
            cleaned = cleaned[len(prefix):].strip()
            break

    return cleaned.title()


async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles /start and resets the user's session."""
    user_id = update.effective_user.id
    memory_manager.reset_session(user_id)

    await update.message.reply_text(
        "Hey there! ❤️ Indumati here.\n\n"
        "Before we start chatting... what's your name? What should I call you? 😊"
    )


async def reset_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles /reset and clears conversation memory."""
    user_id = update.effective_user.id
    memory_manager.reset_session(user_id)

    await update.message.reply_text(
        "Memory reset! Let's start fresh. 💕\n\n"
        "Remind me, what's your name? 😊"
    )


async def text_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles incoming text messages."""

    user_id = update.effective_user.id
    user_text = update.message.text.strip()

    # STEP 1: Collect the user's name
    if memory_manager.is_waiting_for_name(user_id):

        name = clean_name_input(user_text)

        if not name or len(name) > 50:
            await update.message.reply_text(
                "Please enter a valid name (1–50 characters)."
            )
            return

        memory_manager.set_user_name(user_id, name)

        greeting = (
            f"Aww, {name}... such a lovely name! 🥰\n\n"
            f"I'm so happy to talk to you, {name} jaan. "
            "How was your day? Tell me everything! ❤️"
        )

        memory_manager.add_message(
            user_id=user_id,
            role="user",
            text=f"My name is {name}"
        )

        memory_manager.add_message(
            user_id=user_id,
            role="model",
            text=greeting
        )

        await update.message.reply_text(greeting)
        return

    # STEP 2: Handle regular conversations
    user_name = memory_manager.get_user_name(user_id)

    await context.bot.send_chat_action(
        chat_id=update.effective_chat.id,
        action="typing"
    )

    memory_manager.add_message(
        user_id=user_id,
        role="user",
        text=user_text
    )

    try:
        history = memory_manager.get_history(user_id)

        reply_text = await GeminiService.generate_reply(
            history,
            user_name=user_name
        )

        memory_manager.add_message(
            user_id=user_id,
            role="model",
            text=reply_text
        )

        await update.message.reply_text(reply_text)

    except Exception:
        logger.exception("Failed to generate Gemini response")

        await update.message.reply_text(
            f"Sorry {user_name}, my network glitched for a second... "
            "what were you saying? 🥺"
        )