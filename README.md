# INDUMATI – AI-Powered Telegram Chatbot

INDUMATI is an AI-powered Telegram chatbot developed using Python and Google's Gemini API. It provides personalized conversational experiences through Telegram, maintains individual conversation contexts, and uses a customized AI personality to make interactions more natural and engaging.

The project demonstrates practical implementation of Python backend development, REST API integration, asynchronous programming, conversation management, and third-party API authentication.

## Features

- **AI-Powered Conversations:** Generates intelligent and context-aware responses using Google's Gemini API.
- **Telegram Integration:** Allows users to interact with the chatbot directly through Telegram.
- **Personalized Interaction:** Collects and uses individual user names to personalize conversations.
- **Conversational Memory:** Maintains separate conversation histories for individual users during runtime.
- **Custom AI Personality:** Uses customized system instructions to maintain a consistent conversational style.
- **Asynchronous API Communication:** Uses HTTPX AsyncClient for asynchronous communication with Gemini.
- **Session Management:** Supports conversation reset functionality through Telegram commands.
- **Secure API Authentication:** Uses environment variables and HTTP request headers to protect API credentials.
- **Modular Architecture:** Separates configuration, AI services, personality, memory, and Telegram message handling.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Telegram Bot API | User interaction |
| Google Gemini API | AI response generation |
| python-telegram-bot | Telegram bot framework |
| HTTPX | Asynchronous HTTP communication |
| python-dotenv | Environment variable management |

## Project Structure

```text
INDUMATI-chat-bot/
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

## Application Architecture

The application follows a modular architecture in which each component handles a specific responsibility.

| Component | Responsibility |
|---|---|
| `main.py` | Initializes the Telegram bot and registers command and message handlers. |
| `config.py` | Loads environment variables and configures API settings. |
| `persona.py` | Defines the chatbot's personality and system instructions. |
| `memory.py` | Manages individual user sessions, names, and conversation histories. |
| `gemini_service.py` | Handles asynchronous communication with Google's Gemini API. |
| `handlers.py` | Processes Telegram commands, user messages, and AI responses. |

## Installation and Setup

### Prerequisites

- Python 3.10 or later.
- A Telegram account.
- A Telegram Bot Token from BotFather.
- A Google Gemini API key.

### 1. Clone the Repository

```bash
git clone https://github.com/gourabjana19-cyber/INDUMATI-chat-bot.git
```

### 2. Navigate to the Project Directory

```bash
cd INDUMATI-chat-bot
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

Use `.env.example` as a reference.

Add the following credentials:

```env
TELEGRAM_BOT_TOKEN=your_telegram_bot_token
GEMINI_API_KEY=your_gemini_api_key
```

Replace the placeholder values with your actual credentials.

**Security Notice:** Never upload your `.env` file, Telegram bot token, or Gemini API key to GitHub.

### 6. Run the Application

```bash
python main.py
```

Once the application starts, open Telegram and send a message to your bot.

## Available Telegram Commands

| Command | Description |
|---|---|
| `/start` | Starts a new conversation and asks for the user's name. |
| `/reset` | Clears the current conversation history and resets the saved name. |

## Conversation Memory Management

INDUMATI uses an in-memory session management system to maintain individual user conversations.

Key characteristics:

- Each Telegram user has a separate conversation session.
- User names are stored individually.
- Previous messages are used to maintain conversational context.
- Conversation history is limited to 30 messages per user.
- Users can reset their sessions using the `/reset` command.

**Current Limitation:** Conversation data is stored in application memory and is not permanently saved. All sessions and saved names are lost when the application restarts.

## API Integration

INDUMATI integrates with Google's Gemini API to generate conversational responses.

The application uses asynchronous HTTP requests through HTTPX to communicate with the Gemini API.

The integration includes:

- Customized system instructions.
- Context-aware message generation.
- API authentication through the `x-goog-api-key` HTTP header.
- Request timeout handling.
- HTTP error handling.
- Network exception handling.

## Security Practices

The project follows basic security practices:

- API credentials are loaded through environment variables.
- Sensitive credentials are not hardcoded into application source files.
- Gemini API keys are passed through HTTP request headers rather than request URLs.
- `.env` files are excluded from Git tracking.
- `.env.example` contains placeholder values for configuration reference.

## Future Improvements

- Persistent conversation storage using SQLite.
- Long-term user-specific memory.
- Improved conversation history management.
- Enhanced API retry mechanisms.
- User preference customization.
- Additional chatbot personalization features.

## Author

**Gourab Kumar Jana**

- GitHub: https://github.com/gourabjana19-cyber
- LinkedIn: https://www.linkedin.com/in/gourab-jana-84560b377/

## Project Objective

INDUMATI was developed as a personal project to explore Python backend development, third-party API integration, asynchronous programming, Telegram bot development, and AI-powered application architecture.

---

Developed by Gourab Kumar Jana.