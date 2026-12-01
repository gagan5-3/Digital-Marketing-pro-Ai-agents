import json
from unittest.mock import patch
import pytest
from marketing_ai.providers import HTTPProvider, ProviderError
from marketing_ai.ai import interpret


@pytest.mark.parametrize("name,key,response", [
    ("openai", "OPENAI_API_KEY", {"choices": [{"message": {"content": "ok"}}]}),
    ("anthropic", "ANTHROPIC_API_KEY", {"content": [{"type": "text", "text": "ok"}]}),
    ("gemini", "GEMINI_API_KEY", {"candidates": [{"content": {"parts": [{"text": "ok"}]}}]}),
    ("ollama", "UNUSED", {"response": "ok"}),
])
def test_provider_contract(name, key, response, monkeypatch):
    monkeypatch.setenv(key, "test-only")
    with patch("marketing_ai.providers.safe_open") as request:
        request.return_value.__enter__.return_value.read.return_value = json.dumps(response).encode()
        assert HTTPProvider(name, "test-model").generate("test") == "ok"


def test_missing_key(monkeypatch):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    with pytest.raises(ProviderError):
        HTTPProvider("openai", "test").generate("test")


def test_interpret():
    class Fake:
        def generate(self, prompt):
            assert "Do not invent metrics" in prompt
            return "Review title"
    assert interpret("seo", {"title": ""}, Fake()) == "Review title"

def test_retry(monkeypatch):
    from urllib.error import HTTPError
    monkeypatch.setenv("OPENAI_API_KEY", "test-only")
    with patch("marketing_ai.providers.safe_open") as request, patch("marketing_ai.providers.time.sleep"):
        response = request.return_value
        response.__enter__.return_value.read.return_value = b'{"choices":[{"message":{"content":"ok"}}]}'
        request.side_effect = [HTTPError("https://example.invalid", 429, "limited", {}, None), response]
        assert HTTPProvider("openai", "test").generate("test") == "ok"
        assert request.call_count == 2


def test_no_retry_on_auth_error(monkeypatch):
    from urllib.error import HTTPError
    monkeypatch.setenv("OPENAI_API_KEY", "test-only")
    with patch("marketing_ai.providers.safe_open") as request:
        request.side_effect = HTTPError("https://example.invalid", 401, "secret", {}, None)
        with pytest.raises(ProviderError, match="401") as exc:
            HTTPProvider("openai", "test").generate("test")
        assert "secret" not in str(exc.value)
        assert request.call_count == 1


def test_prompt_limit():
    with pytest.raises(ProviderError):
        HTTPProvider("ollama", "test").generate("x" * 100001)
