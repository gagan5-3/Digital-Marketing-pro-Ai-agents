"""Common text generation interface and environment-configured HTTP adapters."""
import json
import os
from dataclasses import dataclass
from typing import Protocol
from urllib.request import Request, urlopen
from urllib.error import URLError
from urllib.parse import quote


class ProviderError(RuntimeError):
    pass


class Provider(Protocol):
    def generate(self, prompt: str) -> str: ...


@dataclass
class HTTPProvider:
    name: str
    model: str

    def generate(self, prompt: str) -> str:
        headers = {"Content-Type": "application/json"}
        if self.name == "openai":
            url = "https://api.openai.com/v1/chat/completions"
            headers["Authorization"] = "Bearer " + self._key("OPENAI_API_KEY")
            body = {"model": self.model, "messages": [{"role": "user", "content": prompt}]}
        elif self.name == "anthropic":
            url = "https://api.anthropic.com/v1/messages"
            headers.update({"x-api-key": self._key("ANTHROPIC_API_KEY"), "anthropic-version": "2023-06-01"})
            body = {"model": self.model, "max_tokens": 2048, "messages": [{"role": "user", "content": prompt}]}
        elif self.name == "gemini":
            url = "https://generativelanguage.googleapis.com/v1beta/models/" + quote(self.model, safe="") + ":generateContent"
            headers["x-goog-api-key"] = self._key("GEMINI_API_KEY")
            body = {"contents": [{"parts": [{"text": prompt}]}]}
        elif self.name == "ollama":
            url = os.getenv("OLLAMA_HOST", "http://localhost:11434").rstrip("/") + "/api/generate"
            body = {"model": self.model, "prompt": prompt, "stream": False}
        else:
            raise ProviderError("Unsupported provider")
        try:
            request = Request(url, data=json.dumps(body).encode(), headers=headers)
            with urlopen(request, timeout=60) as response:
                result = json.load(response)
            if self.name == "openai":
                output = result["choices"][0]["message"]["content"]
            elif self.name == "anthropic":
                output = "\n".join(x["text"] for x in result["content"] if x["type"] == "text")
            elif self.name == "gemini":
                output = "\n".join(x["text"] for x in result["candidates"][0]["content"]["parts"] if "text" in x)
            else:
                output = result["response"]
            if not isinstance(output, str) or not output.strip():
                raise ValueError("Empty response")
            return output
        except (URLError, OSError, ValueError, KeyError, IndexError, TypeError):
            raise ProviderError("Provider request failed or returned an invalid response") from None

    @staticmethod
    def _key(name: str) -> str:
        value = os.getenv(name)
        if not value:
            raise ProviderError(f"Missing environment variable: {name}")
        return value


def from_env() -> Provider:
    name = os.getenv("MARKETING_PROVIDER", "").lower()
    model = os.getenv("MARKETING_MODEL", "").strip()
    if name not in {"openai", "anthropic", "gemini", "ollama"} or not model:
        raise ProviderError("Set MARKETING_PROVIDER and MARKETING_MODEL")
    return HTTPProvider(name, model)
