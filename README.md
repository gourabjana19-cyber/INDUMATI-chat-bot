# Indumati – AI-Powered Telegram Chatbot

Indumati is an AI-powered Telegram chatbot developed using Python and Google's Gemini API. It provides conversational interactions through Telegram, maintains temporary conversation context, and uses a customized AI personality to deliver more natural and engaging responses.

The project demonstrates practical implementation of API integration, asynchronous programming, conversational memory management, and modular Python application development.

## Features

- **AI-Powered Conversations:** Generates context-aware responses using Google's Gemini API.
- **Telegram Integration:** Allows users to interact with the AI assistant through Telegram.
- **Conversational Memory:** Maintains conversation history during application runtime.
- **Custom AI Personality:** Uses system instructions to maintain a consistent conversational personality.
- **Asynchronous API Communication:** Uses HTTPX AsyncClient for asynchronous HTTP requests.
- **Modular Architecture:** Separates configuration, AI services, personality management, memory, and message handling.
- **Secure Configuration:** Uses environment variables to manage API credentials.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Telegram Bot API | User interaction |
| Google Gemini API | AI response generation |
| HTTPX | Asynchronous HTTP communication |
| python-telegram-bot | Telegram bot framework |
| python-dotenv | Environment variable management |

## Project Structure

```text
indumati-chat-bot/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── persona.py
│   ├── memory.py
│   ├── gemini_service.py
│   └── handlers.py
│
├── .env.example
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

### Core Components

| File | Description |
|---|---|
| `main.py` | Initializes and starts the Telegram bot. |
| `config.py` | Loads environment variables and configures API settings. |
| `persona.py` | Defines the chatbot's personality and system instructions. |
| `memory.py` | Manages temporary conversation history. |
| `gemini_service.py` | Handles communication with Google's Gemini API. |
| `handlers.py` | Processes incoming Telegram messages and bot commands. |

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- A Telegram account.
- A Telegram Bot Token generated through BotFather.
- A Google Gemini API key.

### 1. Clone the Repository

```bash
git clone https://github.com/gourabjana19-cyber/indumati-chat-bot.git
```

### 2. Navigate to the Project Directory

```bash
cd indumati-chat-bot
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```cmd
venv\Scripts\activate.bat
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

Create a `.env` file in the root directory of the project.

Use `.env.example` as a reference and add your credentials:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your actual credentials.

Do not commit the `.env` file or expose API credentials publicly.

### 6. Run the Application

```bash
python main.py
```

Once the application starts, open Telegram and send a message to your bot.

## Conversation Memory

Indumati currently uses temporary in-memory storage to maintain conversational context.

Key characteristics:

- Maintains conversation history during runtime.
- Uses previous messages to provide context-aware responses.
- Stores conversation data temporarily in application memory.
- Conversation history is cleared when the application restarts.

Persistent database storage is not currently implemented.

## API Integration and Security

The application integrates with Google's Gemini API to generate AI-powered responses.

Security practices include:

- API credentials are loaded through environment variables.
- Gemini API authentication uses the `x-goog-api-key` HTTP header.
- API keys are not embedded in request URLs.
- Sensitive environment files are excluded from Git tracking.
- Credentials are not hardcoded into the application source code.

## Deployment

The application can be deployed on cloud platforms that support Python applications and long-running background processes.

For deployment using Render:

1. Connect the GitHub repository to Render.
2. Configure the required environment variables:
   - `GEMINI_API_KEY`
   - `TELEGRAM_BOT_TOKEN`
3. Install dependencies using:

```bash
pip install -r requirements.txt
```

4. Configure the appropriate startup command:

```bash
python main.py
```

5. Deploy the application.

## Future Improvements

- Persistent conversation storage using SQLite.
- Improved user-specific memory management.
- Enhanced API error handling and retry mechanisms.
- User preference management.
- Additional personality customization options.

## Author

**Gourab Kumar Jana**

- GitHub: [gourabjana19-cyber](https://github.com/gourabjana19-cyber)
- LinkedIn: [Gourab Jana](https://www.linkedin.com/in/gourab-jana-84560b377/)

---

Developed as a personal project to explore Python backend development, REST API integration, asynchronous programming, and AI-powered application development.