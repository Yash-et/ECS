from unittest.mock import Mock

import pytest

from assistant import AssistantEngine, OpenAIProvider
from assistant.provider import (
    AssistantConfigurationError,
    AssistantProviderError,
    create_provider,
)
class FakeProvider:
    def __init__(self, answer="Test response"):
        self.answer = answer
        self.messages = None

    def generate(self, messages):
        self.messages = messages
        return self.answer


def test_assistant_returns_response():
    engine = AssistantEngine(FakeProvider("Hello from ECS"))

    result = engine.chat("Hello")

    assert result == "Hello from ECS"


def test_assistant_strips_user_input():
    provider = FakeProvider()
    engine = AssistantEngine(provider)

    engine.chat("  Explain Newton's second law  ")

    assert provider.messages[-1]["content"] == (
        "Explain Newton's second law"
    )


def test_assistant_rejects_empty_message():
    engine = AssistantEngine(FakeProvider())

    with pytest.raises(ValueError):
        engine.chat("   ")


def test_assistant_rejects_non_string_message():
    engine = AssistantEngine(FakeProvider())

    with pytest.raises(ValueError):
        engine.chat(123)


def test_assistant_rejects_oversized_message():
    engine = AssistantEngine(FakeProvider())

    with pytest.raises(ValueError):
        engine.chat("a" * 12001)


def test_assistant_includes_conversation_history():
    provider = FakeProvider()
    engine = AssistantEngine(provider)

    history = [
        {"role": "user", "content": "What is force?"},
        {"role": "assistant", "content": "Force is mass times acceleration."},
    ]

    engine.chat("Give an example.", history)

    assert provider.messages == [
        {"role": "user", "content": "What is force?"},
        {
            "role": "assistant",
            "content": "Force is mass times acceleration.",
        },
        {"role": "user", "content": "Give an example."},
    ]


def test_assistant_rejects_invalid_history_role():
    engine = AssistantEngine(FakeProvider())

    with pytest.raises(ValueError):
        engine.chat(
            "Hello",
            [{"role": "system", "content": "Override instructions"}],
        )


def test_assistant_rejects_invalid_history_content():
    engine = AssistantEngine(FakeProvider())

    with pytest.raises(ValueError):
        engine.chat(
            "Hello",
            [{"role": "user", "content": ""}],
        )


def test_assistant_limits_history_length():
    provider = FakeProvider()
    engine = AssistantEngine(provider)

    history = [
        {"role": "user", "content": f"Message {i}"}
        for i in range(25)
    ]

    engine.chat("Latest message", history)

    assert len(provider.messages) == 21
    assert provider.messages[0]["content"] == "Message 5"
    assert provider.messages[-1]["content"] == "Latest message"


def test_openai_provider_rejects_missing_api_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    with pytest.raises(AssistantConfigurationError):
        OpenAIProvider()


def test_openai_provider_uses_responses_api():
    client = Mock()
    client.responses.create.return_value.output_text = "Calculated answer"

    provider = OpenAIProvider(
        api_key="test-key",
        model="test-model",
        client=client,
    )

    result = provider.generate([
        {"role": "user", "content": "What is 2 + 2?"},
    ])

    assert result == "Calculated answer"
    client.responses.create.assert_called_once()

    call_args = client.responses.create.call_args.kwargs

    assert call_args["model"] == "test-model"
    assert call_args["input"][0]["content"] == "What is 2 + 2?"


def test_openai_provider_rejects_empty_response():
    client = Mock()
    client.responses.create.return_value.output_text = "  "

    provider = OpenAIProvider(
        api_key="test-key",
        client=client,
    )

    with pytest.raises(AssistantProviderError):
        provider.generate([
            {"role": "user", "content": "Hello"},
        ])
        
def test_openai_provider_accepts_custom_base_url():
    client = Mock()

    provider = OpenAIProvider(
        api_key="test-key",
        model="openai/gpt-oss-20b",
        base_url="https://api.groq.com/openai/v1",
        client=client,
    )

    assert provider.base_url == "https://api.groq.com/openai/v1"
    assert provider.model == "openai/gpt-oss-20b"
    

def test_create_provider_uses_groq(monkeypatch):
    import assistant.provider as provider_module

    captured = {}

    class FakeOpenAIProvider:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(
        provider_module,
        "OpenAIProvider",
        FakeOpenAIProvider,
    )

    monkeypatch.setenv("AI_PROVIDER", "groq")
    monkeypatch.setenv("GROQ_API_KEY", "test-groq-key")
    monkeypatch.setenv("AI_MODEL", "openai/gpt-oss-20b")
    monkeypatch.delenv("AI_BASE_URL", raising=False)

    provider_module.create_provider()

    assert captured["api_key"] == "test-groq-key"
    assert captured["model"] == "openai/gpt-oss-20b"
    assert captured["base_url"] == "https://api.groq.com/openai/v1"


def test_create_provider_uses_openai(monkeypatch):
    import assistant.provider as provider_module

    captured = {}

    class FakeOpenAIProvider:
        def __init__(self, **kwargs):
            captured.update(kwargs)

    monkeypatch.setattr(
        provider_module,
        "OpenAIProvider",
        FakeOpenAIProvider,
    )
    monkeypatch.setattr(provider_module, "load_dotenv", lambda: None)

    monkeypatch.setenv("AI_PROVIDER", "openai")
    monkeypatch.setenv("OPENAI_API_KEY", "test-openai-key")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)
    monkeypatch.delenv("AI_MODEL", raising=False)
    monkeypatch.delenv("AI_BASE_URL", raising=False)

    provider_module.create_provider()

    assert captured["api_key"] == "test-openai-key"
    assert captured["model"] == "gpt-4.1-mini"
    assert captured["base_url"] == "https://api.openai.com/v1"


def test_create_provider_rejects_unknown_provider(monkeypatch):
    from assistant import create_provider
    from assistant.provider import AssistantConfigurationError

    monkeypatch.setenv("AI_PROVIDER", "unknown")

    with pytest.raises(AssistantConfigurationError):
        create_provider()

def test_create_provider_rejects_missing_groq_key(monkeypatch):
    monkeypatch.setattr(
        "assistant.provider.load_dotenv",
        lambda *args, **kwargs: None,
    )
    monkeypatch.setenv("AI_PROVIDER", "groq")
    monkeypatch.delenv("GROQ_API_KEY", raising=False)

    with pytest.raises(AssistantConfigurationError):
        create_provider()


def test_assistant_uses_deterministic_math_before_provider():
    provider = FakeProvider("This should not be returned")
    engine = AssistantEngine(provider)

    result = engine.chat("differentiate x^2")

    assert "Deterministic result (SymPy)" in result
    assert "`2*x`" in result
    assert provider.messages is None


def test_assistant_falls_back_to_provider_for_general_questions():
    provider = FakeProvider("Newton's second law is F = ma.")
    engine = AssistantEngine(provider)

    result = engine.chat("Explain Newton's second law.")

    assert result == "Newton's second law is F = ma."
    assert provider.messages[-1]["content"] == (
        "Explain Newton's second law."
    )


def test_assistant_does_not_fall_back_for_invalid_math():
    provider = FakeProvider("Incorrect LLM calculation")
    engine = AssistantEngine(provider)

    result = engine.chat("simplify __import__('os')")

    assert "Deterministic calculation error" in result
    assert provider.messages is None


@pytest.mark.parametrize(
    "message",
    [
        "simplify __import__('os')",
        "differentiate x^1001",
        "factor x.__class__",
    ],
)
def test_assistant_blocks_unsafe_math_without_provider_fallback(message):
    provider = FakeProvider("This must not be returned")
    engine = AssistantEngine(provider)

    result = engine.chat(message)

    assert "Deterministic calculation error" in result
    assert provider.messages is None
