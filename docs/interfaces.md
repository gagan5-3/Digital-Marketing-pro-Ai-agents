# Local REST and MCP interfaces

Install from the checkout:

```sh
python -m pip install -e ".[api,mcp]"
marketing-api
```

Open http://127.0.0.1:8000/docs for interactive OpenAPI documentation.
GET /health, GET /agents and GET /agents/{task}/example expose discovery.
POST /agents/{task}/run accepts the JSON object shown in the example.

```sh
curl -X POST http://127.0.0.1:8000/agents/content/run -H 'Content-Type: application/json' -d '{"topic":"Bread","audience":"Bakers"}'
```

For MCP clients supporting local stdio, configure a server command using the absolute path to the installed marketing-mcp executable:

```json
{"mcpServers":{"marketing":{"command":"/absolute/path/to/marketing-mcp","args":[]}}}
```

The server exposes all ten agents, workflow and agent_examples. Each analysis tool accepts a data object. See agents.md for schemas. Client-specific setup varies.

Both interfaces are offline only. REST binds to loopback by default and has no authentication, request size limits or rate limiting; do not expose it publicly without appropriate protections. MCP is local stdio, not a hosted connector. No live advertising APIs or automatic cloud model calls.
