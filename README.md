# Digital Marketing AI Agents

An early-stage, MIT-licensed Python toolkit for marketers and developers. Run repeatable marketing analyses locally, without API keys.

## Quick start
Requires Python 3.10+.
```sh
git clone https://github.com/gagan5-3/Digital-Marketing-pro-Ai-agents.git
cd Digital-Marketing-pro-Ai-agents
python -m marketing_agents seo examples/page.html
python -m marketing_agents content "local SEO" "small businesses"
python -m marketing_agents competitor examples/page.html examples/competitor.html
python -m unittest discover -s tests -v
```

## Capabilities
- SEO: inspect saved HTML for titles, descriptions, H1 headings and missing image alt attributes.
- Content: generate a structured, rule-based editorial brief for a topic and audience.
- Competitor: compare on-page signals from two saved HTML documents.

Results are JSON. These are deterministic analysis agents, not LLM-powered agents yet. They do not fetch websites, estimate traffic, or guarantee rankings. Save HTML only from sources you are permitted to analyze.

## Roadmap
Optional LLM providers, richer HTML analysis, keyword research integrations and evaluation datasets are future work.

## Contributing
See [CONTRIBUTING.md](CONTRIBUTING.md). Bug fixes, tests and documented improvements are welcome.

## License
[MIT](LICENSE).
