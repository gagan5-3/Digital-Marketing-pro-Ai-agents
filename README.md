# Digital Marketing Pro AI Agents

Development preview: three offline marketing tools with a sequential workflow.
Offline outputs use supplied evidence and templates. Optional AI interpretation
uses model adapters for OpenAI, Claude, Gemini or Ollama. Live calls are unverified;
marketing APIs are not implemented.

## Quick start

Python 3.10+:

```sh
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
marketing-ai workflow examples/demo.json
python -m pytest
```

## Agents

- SEO: inspect supplied HTML title, description, headings and missing alt attributes.
- Content: build an editorial brief from topic, audience and goal.
- Competitor: compare explicitly supplied boolean features; missing evidence is unknown.
- Workflow: hand SEO findings and competitor evidence to the content brief.

Individual CLI commands accept JSON objects:
- seo: {"html":"<h1>Example</h1>"}
- content: {"topic":"Bread","audience":"Bakers"}
- competitor: {"own":{"delivery":false},"competitors":{"B":{"delivery":true}}}

See examples/demo.json for a synthetic workflow dataset. No search volume,
rankings, advertising performance or market share is inferred.

## Optional AI interpretation

Set MARKETING_PROVIDER to openai, anthropic, gemini or ollama and
MARKETING_MODEL to a model available in your account or local installation.
Set the corresponding API key in your environment (see .env.example).
The .env.example file is not automatically loaded.

```sh
marketing-ai workflow examples/demo.json --ai
```

This sends supplied evidence to the chosen provider; remove confidential data
before using cloud services. AI output is advisory, not verified fact.
No external marketing actions are performed.

## Dashboard

```sh
python -m pip install -e ".[dashboard]"
streamlit run dashboard.py
```

## Status

Pre-release development. Tests are supplied; consult actual CI results before
relying on this build. See ROADMAP.md for unfinished work.

## Development and license

See [developer guide](docs/development.md) and [MIT license](LICENSE).
