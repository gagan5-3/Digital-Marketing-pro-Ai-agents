# Developer guide

Install Python 3.10+ and run pip install -e ".[dev,dashboard]".
Run python -m pytest and marketing-ai workflow examples/demo.json.
Build with python -m build. The baseline CI run 46620715394 passed on
Python 3.10, 3.11 and 3.12; this does not validate later commits.

Agent modules are deterministic functions; workflow.py validates and
passes evidence between them. ai.py adds optional interpretation using
the Provider protocol. Add tests with a fake provider before adding any
live integration. Never use real credentials in CI.

Provider defaults: 60-second request timeout, one retry for HTTP 429,
502, 503 and 504; redirects disabled; response limited to 2 MB.
Retries may incur extra provider charges. Set MARKETING_RETRIES=0
to disable them. Timeout is per request, not a total workflow deadline.
Prompt length is a character limit, not a model token budget.
Model responses remain untrusted free text, not validated structured data.
