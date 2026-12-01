# Digital Marketing AI Agents

An MIT-licensed, early-stage Python marketing research toolkit. It offers
three local analysis agents, optional Claude/OpenAI/Gemini/Ollama text
interpretation, a second structured evidence workflow, and a Streamlit
development-preview dashboard.

**Status:** experimental. Local analyses use supplied evidence; they do not
fetch live websites, measure search traffic, or guarantee SEO rankings. Cloud
AI calls require the provider's API key, may cost money, and have not been
live-verified.

## Quick start: lightweight offline agents

Requires Python 3.10+. No third-party dependencies for this CLI:

```sh
python -m marketing_agents seo examples/page.html
python -m marketing_agents content "local SEO" "small businesses"
python -m marketing_agents competitor examples/page.html examples/competitor.html
```

Outputs are JSON. The SEO agent checks title, description, H1 count and
image alt attributes. The content agent creates a rule-based editorial
brief. The competitor agent compares two supplied HTML pages.

### Optional AI interpretation

Use a model identifier available in your account, and set one of
`ANTHROPIC_API_KEY`, `OPENAI_API_KEY` or `GEMINI_API_KEY` in your shell,
or start Ollama locally:

```sh
python -m marketing_agents.ai --provider ollama --model MODEL_ID seo examples/page.html
```

See [AI provider instructions](docs/ai-providers.md). No secrets should be
committed. Supplied marketing data is shared with cloud providers if selected.

## Structured research workflow and dashboard

An additional `marketing_ai` Python package provides JSON-input SEO,
editorial and competitor-feature analysis with a sequential workflow.

```sh
python -m pip install -e ".[dev]"
marketing-ai workflow examples/demo.json
python -m pytest -v
```

To optionally obtain model recommendations for the workflow, configure
`MARKETING_PROVIDER` and `MARKETING_MODEL` plus the required API key as
shown in [.env.example](.env.example) and run:

```sh
marketing-ai workflow examples/demo.json --ai
```

To run the **development-preview dashboard**:

```sh
python -m pip install -e ".[dashboard]"
streamlit run dashboard.py
```

The dashboard takes workflow JSON and can download results. The two Python
packages are currently separate interfaces; they are **not yet unified**.
Provider adapters are available but live behavior remains unverified.

## Tests, documentation and contribution

```sh
python -m pip install -e ".[dev]"
python -m pytest -v
python -m unittest discover -s tests -v
```

See [CONTRIBUTING.md](CONTRIBUTING.md), [ROADMAP.md](ROADMAP.md),
[developer instructions](docs/development.md), and [MIT LICENSE](LICENSE).
The repository includes synthetic examples and GitHub Actions CI. Do not
interpret template output as real marketing research.

## Release candidate

The upgraded dashboard supports four task modes, optional provider selection, and JSON/Markdown downloads. See [release checklist](docs/release-checklist.md). The primary CLI and dashboard share task dispatch; legacy implementation consolidation is not complete.
