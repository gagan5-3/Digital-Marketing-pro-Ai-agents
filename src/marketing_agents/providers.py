"""Legacy provider names mapped to the canonical HTTP adapter."""
from marketing_ai.providers import HTTPProvider, ProviderError

def generate(provider: str, model: str, prompt: str, timeout: float = 60) -> str:
    if provider not in {"claude", "openai", "gemini", "ollama"}:
        raise ValueError("Unknown provider")
    if not model.strip() or not prompt.strip():
        raise ValueError("Model and prompt are required")
    try:
        return HTTPProvider("anthropic" if provider == "claude" else provider,
                            model, timeout, retries=0).generate(prompt)
    except ProviderError as exc:
        if str(exc).startswith("Missing environment variable:"):
            raise ValueError(str(exc)) from None
        raise
