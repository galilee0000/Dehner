import pytest

from dehner import BASE_URL, DEFAULT_MODEL, ConfigurationError, chat, create_client


def test_default_model_is_uncensored_1017():
    assert DEFAULT_MODEL == "deepseek/deepseek-v4-1-flash-1017-uncensored"


def test_create_client_uses_env_key(monkeypatch):
    monkeypatch.setenv("TRUSTEDROUTER_API_KEY", "test-key")
    client = create_client()
    assert str(client.base_url) == BASE_URL + "/"
    assert client.api_key == "test-key"


def test_create_client_prefers_explicit_key(monkeypatch):
    monkeypatch.setenv("TRUSTEDROUTER_API_KEY", "env-key")
    client = create_client(api_key="explicit-key")
    assert client.api_key == "explicit-key"


def test_missing_key_raises(monkeypatch):
    monkeypatch.delenv("TRUSTEDROUTER_API_KEY", raising=False)
    with pytest.raises(ConfigurationError, match="TRUSTEDROUTER_API_KEY"):
        create_client()


def test_blank_key_raises(monkeypatch):
    monkeypatch.setenv("TRUSTEDROUTER_API_KEY", "   ")
    with pytest.raises(ConfigurationError):
        create_client()


class _FakeCompletions:
    def __init__(self):
        self.calls = []

    def create(self, **kwargs):
        self.calls.append(kwargs)

        class _Message:
            content = "OK"

        class _Choice:
            message = _Message()

        class _Response:
            choices = [_Choice()]

        return _Response()


class _FakeClient:
    def __init__(self):
        self.chat = type("Chat", (), {})()
        self.chat.completions = _FakeCompletions()


def test_chat_builds_messages_and_uses_default_model():
    client = _FakeClient()
    assert chat("Reply with OK", client=client, max_tokens=5) == "OK"
    call = client.chat.completions.calls[0]
    assert call["model"] == DEFAULT_MODEL
    assert call["messages"] == [{"role": "user", "content": "Reply with OK"}]
    assert call["max_tokens"] == 5


def test_chat_allows_model_and_messages_override():
    client = _FakeClient()
    chat(
        "",
        client=client,
        model="deepseek/deepseek-v4.1-flash",
        messages=[{"role": "system", "content": "be terse"}],
    )
    call = client.chat.completions.calls[0]
    assert call["model"] == "deepseek/deepseek-v4.1-flash"
    assert call["messages"] == [{"role": "system", "content": "be terse"}]
