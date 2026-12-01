"""Optional LLM adapters using official HTTP APIs and the standard library."""
import json
import os
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError
from urllib.parse import quote


def generate(provider: str, model: str, prompt: str, timeout: float = 60) -> str:
    if not model.strip() or not prompt.strip():
        raise ValueError("Model and prompt are required")
    headers = {"Content-Type": "application/json"}
    if provider == "claude":
        url = "https://api.anthropic.com/v1/messages"
        headers.update({"x-api-key": _key("ANTHROPIC_API_KEY"),
                        "anthropic-version": "2023-06-01"})
        body = {"model": model, "max_tokens": 1024,
                "messages": [{"role": "user", "content": prompt}]}
    elif provider == "openai":
        url = "https://api.openai.com/v1/chat/completions"
        headers["Authorization"] = "Bearer " + _key("OPENAI_API_KEY")
        body = {"model": model, "messages": [{"role": "user", "content": prompt}]}
    elif provider == "gemini":
        url = "https://generativelanguage.googleapis.com/v1beta/models/" + quote(model, safe="") + ":generateContent"
        headers["x-goog-api-key"] = _key("GEMINI_API_KEY")
        body = {"contents": [{"parts": [{"text": prompt}]}]}
    elif provider == "ollama":
        url = "http://127.0.0.1:11434/api/generate"
        body = {"model": model, "prompt": prompt, "stream": False}
    else:
        raise ValueError("Unknown provider")
    request = Request(url, data=json.dumps(body).encode(), headers=headers, method="POST")
    try:
        with urlopen(request, timeout=timeout) as response:
            result = json.load(response)
    except HTTPError as exc:
        raise RuntimeError(f"{provider} returned HTTP {exc.code}") from None
    except (URLError, TimeoutError, OSError, ValueError):
        raise RuntimeError(f"{provider} request failed") from None
    try:
        if provider == "claude":
            answer = "".join(p["text"] for p in result["content"] if p.get("type") == "text")
        elif provider == "openai":
            answer = result["choices"][0]["message"]["content"]
        elif provider == "gemini":
            answer = "".join(p.get("text", "") for p in result["candidates"][0]["content"]["parts"])
        else:
            answer = result["response"]
        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Empty response")
        return answer
    except (KeyError, IndexError, TypeError, ValueError):
        raise RuntimeError(f"{provider} returned no usable text") from None


def _key(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise ValueError(f"Set {name} before using this provider")
    return value
