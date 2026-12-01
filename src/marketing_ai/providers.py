"""Common text generation interface and environment-configured HTTP adapters."""
import json
import os
import time
import logging
import math
from dataclasses import dataclass
from typing import Protocol
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import URLError, HTTPError
from urllib.parse import quote


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def safe_open(request, timeout):
    return build_opener(NoRedirect()).open(request, timeout=timeout)


class ProviderError(RuntimeError):
    pass


class Provider(Protocol):
    def generate(self, prompt: str) -> str: ...


@dataclass
class HTTPProvider:
    name: str
    model: str
    timeout: float = 60
    retries: int = 1

    def __post_init__(self) -> None:
        if not math.isfinite(self.timeout) or not 1 <= self.timeout <= 120 or not 0 <= self.retries <= 3:
            raise ProviderError('Invalid timeout or retry configuration')

    def generate(self, prompt: str) -> str:
        if not isinstance(prompt, str) or not prompt.strip() or len(prompt) > 100_000:
            raise ProviderError('Prompt must contain 1 to 100000 characters')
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
            result = self._request(request)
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

    def _request(self, request: Request) -> dict:
        for attempt in range(self.retries + 1):
            try:
                with safe_open(request, self.timeout) as response:
                    raw = response.read(2_000_001)
                if len(raw) > 2_000_000:
                    raise ProviderError("Provider response exceeds size limit")
                data = json.loads(raw)
                if not isinstance(data, dict):
                    raise ProviderError("Expected a JSON object")
                return data
            except HTTPError as exc:
                status = exc.code
                exc.close()
                if status not in (429, 502, 503, 504) or attempt == self.retries:
                    raise ProviderError(f"Provider HTTP error: {status}") from None
                logging.warning("Transient provider HTTP error %s; retrying", status)
                time.sleep(2 ** attempt)
        raise ProviderError("Provider retries exhausted")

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
    try:
        return HTTPProvider(name, model, float(os.getenv('MARKETING_TIMEOUT', '60')), int(os.getenv('MARKETING_RETRIES', '1')))
    except ValueError:
        raise ProviderError('Invalid timeout or retry configuration') from None
