from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, filters
from src.config import TELEGRAM_BOT_TOKEN, setup_logging
from src.handlers import start_command, reset_command, text_message_handler


def main():
    setup_logging()

    # Build Telegram Bot application
    app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

    # Register handlers
    app.add_handler(CommandHandler("start", start_command))
    app.add_handler(CommandHandler("reset", reset_command))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, text_message_handler)
    )

    print("--- Indumati Telegram AI Bot is running ---")

    app.run_polling()


if __name__ == "__main__":
    main()