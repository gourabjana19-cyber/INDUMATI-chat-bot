import logging
from telegram import Update
from telegram.ext import ContextTypes
from src.memory import memory_manager
from src.gemini_service import GeminiService

logger = logging.getLogger(__name__)

def clean_name_input(text: str) -> str:
    """Extracts just the name if the user says 'My name is Gaurav', etc."""
    cleaned = text.strip()
    prefixes = ["my name is ", "i am ", "call me ", "it's ", "its ", "myself ", "naam "]
    for prefix in prefixes:
        if cleaned.lower().startswith(prefix):
            cleaned = cleaned[len(prefix):].strip()
            break
    return cleaned.title()

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles /start: Strictly wipes memory and asks for the name."""
    user_id = update.effective_user.id
    memory_manager.reset_session(user_id)

    await update.message.reply_text(
        "Hey there! ❤️ Indumati here.\n\n"
        "Before we start chatting... what's your name? What should I call you? 😊"
    )

async def reset_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles /reset: Clears memory and asks for the name again."""
    user_id = update.effective_user.id
    memory_manager.reset_session(user_id)

    await update.message.reply_text(
        "Memory reset! Let's start fresh. 💕\n\n"
        "Remind me, what's your name? 😊"
    )

async def text_message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handles incoming messages."""
    user_id = update.effective_user.id
    user_text = update.message.text.strip()

    # STEP 1: If she doesn't have the user's name yet, take this message as the name
    if memory_manager.is_waiting_for_name(user_id):
        name = clean_name_input(user_text)
        memory_manager.set_user_name(user_id, name)

        greeting = (
            f"Aww, {name}... such a lovely name! 🥰\n\n"
            f"I'm so happy to talk to you, {name} jaan. How was your day? Tell me everything! ❤️"
        )

        memory_manager.add_message(user_id=user_id, role="user", text=f"My name is {name}")
        memory_manager.add_message(user_id=user_id, role="model", text=greeting)

        await update.message.reply_text(greeting)
        return

    # STEP 2: Regular ongoing conversation with their saved name
    user_name = memory_manager.get_user_name(user_id)
    await context.bot.send_chat_action(chat_id=update.effective_chat.id, action="typing")

    memory_manager.add_message(user_id=user_id, role="user", text=user_text)

    try:
        history = memory_manager.get_history(user_id)
        reply_text = await GeminiService.generate_reply(history, user_name=user_name)

        memory_manager.add_message(user_id=user_id, role="model", text=reply_text)
        await update.message.reply_text(reply_text)

    except Exception as e:
        logger.error(f"Failed to generate response for user {user_id}: {e}")
        await update.message.reply_text(f"Sorry {user_name}, my network glitched for a second... what were you saying? 🥺")