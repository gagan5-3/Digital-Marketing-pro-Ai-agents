# Optional AI providers

The original offline CLI remains unchanged. Python 3.10+ is sufficient.
Set the relevant API key in your shell environment (never commit secrets).
Choose a model ID available to your account.

| Provider | Environment variable |
| --- | --- |
| claude | ANTHROPIC_API_KEY |
| openai | OPENAI_API_KEY |
| gemini | GEMINI_API_KEY |
| ollama | None; start Ollama locally and pull a model |

Example (replace MODEL_ID with an available model):
```sh
python -m marketing_agents.ai --provider claude --model MODEL_ID seo examples/page.html
python -m marketing_agents.ai --provider openai --model MODEL_ID content "SEO" "small businesses"
python -m marketing_agents.ai --provider gemini --model MODEL_ID competitor examples/page.html examples/competitor.html
python -m marketing_agents.ai --provider ollama --model MODEL_ID seo examples/page.html
```

Cloud providers receive the generated marketing analysis data and may charge
for API usage. Do not send confidential customer data without permission.
Ollama uses the local loopback endpoint. Outputs may contain errors; verify
recommendations before acting. Tests mock HTTP responses and do not establish
live API compatibility or account access.
