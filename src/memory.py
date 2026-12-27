class SessionManager:
    def __init__(self, max_history: int = 30):
        self.sessions: dict[int, list[dict]] = {}
        self.user_names: dict[int, str] = {}
        self.waiting_for_name: set[int] = set()
        self.max_history = max_history

    def has_name(self, user_id: int) -> bool:
        return (
            user_id in self.user_names
            and bool(self.user_names[user_id].strip())
        )

    def is_waiting_for_name(self, user_id: int) -> bool:
        return not self.has_name(user_id) or user_id in self.waiting_for_name

    def set_user_name(self, user_id: int, name: str) -> None:
        name = name.strip()

        if not name:
            raise ValueError("User name cannot be empty.")

        self.user_names[user_id] = name
        self.waiting_for_name.discard(user_id)

    def get_user_name(self, user_id: int) -> str:
        return self.user_names.get(user_id, "jaan")

    def get_history(self, user_id: int) -> list[dict]:
        if user_id not in self.sessions:
            self.sessions[user_id] = []

        return self.sessions[user_id]

    def add_message(self, user_id: int, role: str, text: str) -> None:
        text = text.strip()

        if not text:
            return

        if role not in ("user", "model"):
            raise ValueError("Invalid message role.")

        history = self.get_history(user_id)

        history.append({
            "role": role,
            "parts": [{"text": text}]
        })

        if len(history) > self.max_history:
            self.sessions[user_id] = history[-self.max_history:]

    def reset_session(self, user_id: int) -> None:
        """Clears the user's conversation history and saved name."""

        self.sessions[user_id] = []
        self.user_names.pop(user_id, None)
        self.waiting_for_name.add(user_id)


# Global memory instance
memory_manager = SessionManager(max_history=30)