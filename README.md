# Digital Marketing Pro AI Agents

Development preview: three offline marketing tools with a sequential workflow.
No live model or marketing API integration is implemented yet. Outputs use
supplied evidence and templates, not AI-generated research.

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

## Status

Pre-release development. Tests are supplied; consult actual CI results before
relying on this build. See ROADMAP.md for unfinished work.
