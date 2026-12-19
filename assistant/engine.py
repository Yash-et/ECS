from assistant.provider import AssistantProvider
from assistant.math_router import DeterministicMathRouter
class AssistantEngine:
    MAX_MESSAGE_LENGTH = 12000
    MAX_HISTORY_MESSAGES = 20

    def __init__(self, provider: AssistantProvider):
        self.provider = provider
        self.math_router = DeterministicMathRouter()

    @staticmethod
    def _validate_message(message: str) -> str:
        if not isinstance(message, str):
            raise ValueError("Message must be a string.")

        message = message.strip()

        if not message:
            raise ValueError("Message cannot be empty.")

        if len(message) > AssistantEngine.MAX_MESSAGE_LENGTH:
            raise ValueError(
                f"Message cannot exceed "
                f"{AssistantEngine.MAX_MESSAGE_LENGTH} characters."
            )

        return message

    def chat(
        self,
        message: str,
        history: list[dict[str, str]] | None = None,
    ) -> str:
        message = self._validate_message(message)
        history = history or []

        if not isinstance(history, list):
            raise ValueError("History must be a list.")

        valid_history = []

        for item in history[-self.MAX_HISTORY_MESSAGES:]:
            if not isinstance(item, dict):
                raise ValueError("Invalid conversation history.")

            role = item.get("role")
            content = item.get("content")

            if role not in {"user", "assistant"}:
                raise ValueError("Invalid conversation role.")

            if not isinstance(content, str) or not content.strip():
                raise ValueError("Invalid conversation content.")

            valid_history.append({
                "role": role,
                "content": content.strip(),
            })

        # Deterministic symbolic calculations take priority over the LLM.
        math_response = self.math_router.route(message)

        if math_response is not None:
            return math_response

        messages = [
            *valid_history,
            {"role": "user", "content": message},
        ]

        return self.provider.generate(messages)
