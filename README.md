# Indumati Bot — AI Telegram Companion

Indumati is an AI-powered Telegram chatbot designed to provide natural, friendly, and engaging conversations. It uses Google's Gemini AI to generate responses and maintains conversational context using temporary in-memory storage.

## Features

- **AI-Powered Conversations:** Generates responses using Google's Gemini AI.
- **Telegram Integration:** Interacts directly through Telegram.
- **Conversation Memory:** Maintains conversational context during runtime.
- **Custom Personality:** Uses a predefined persona to give the chatbot a consistent personality.
- **Modular Architecture:** Separates configuration, AI services, memory, personality, and message handling.
- **Environment Variables:** Keeps API credentials separate from source code.

## Technologies Used

- Python
- Telegram Bot API
- Google Gemini API
- Python-dotenv

## Project Structure

```text
indumati-bot/
│
├── .env.example
├── .gitignore
├── requirements.txt
├── README.md
├── main.py
│
└── src/
    ├── __init__.py
    ├── config.py
    ├── persona.py
    ├── memory.py
    ├── gemini_service.py
    └── handlers.py
```

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/indumati-bot.git
```

### 2. Navigate to the Project

```bash
cd indumati-bot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root directory.

Use `.env.example` as a reference:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your actual credentials.

### 6. Run the Bot

```bash
python main.py
```

Your bot should now be running on Telegram.

## Memory System

Indumati currently uses an in-memory conversation storage system.

- Maintains conversation context while running.
- Stores conversation data temporarily.
- Memory resets when the bot restarts.
- Does not provide permanent conversation storage.

## Security

- API keys are stored in environment variables.
- The `.env` file is excluded from Git tracking.
- Never share your Telegram Bot Token or Gemini API key publicly.

## Future Improvements

- [ ] Persistent conversation memory using SQLite.
- [ ] Individual memory for each Telegram user.
- [ ] Improved contextual understanding.
- [ ] User preference management.
- [ ] Additional chatbot personality customisation.
- [ ] Better error handling and logging.

## Author

**Gourab Kumar Jana**

- GitHub: https://github.com/gourabjana19-cyber
- LinkedIn: https://www.linkedin.com/in/gourab-jana-84560b377

---

If you find this project interesting, feel free to explore the repository.

Built as a personal project to explore Python, AI integration, Telegram Bot development, and modular software architecture.