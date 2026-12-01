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
    with patch("marketing_ai.providers.urlopen") as request:
        request.return_value.__enter__.return_value.read.return_value = json.dumps(response)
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
