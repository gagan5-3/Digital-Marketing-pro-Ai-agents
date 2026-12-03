# Live research preview (v0.3.0)
Install the research extra. Set SERPAPI_API_KEY for indexed website evidence and search competitor candidates. For Google keyword ideas set GOOGLE_ADS_ACCESS_TOKEN (short-lived OAuth access token), GOOGLE_ADS_DEVELOPER_TOKEN, GOOGLE_ADS_CUSTOMER_ID (10 digits), GOOGLE_ADS_API_VERSION (supported version), and optionally GOOGLE_ADS_LOGIN_CUSTOMER_ID. India/English only for keyword ideas. For Meta archive set META_ACCESS_TOKEN and META_GRAPH_VERSION (supported version). Never commit secrets. Access and coverage vary; commercial ads in India may not be available through the archive API. Use the public library links for manual verification. No automated Google competitor creative retrieval. Search candidates require human validation. Website snippets are not a crawler. Optional AI uses MARKETING_PROVIDER and MARKETING_MODEL and corresponding provider key; --ai consents to sharing collected evidence. Use only trusted local operators; public deployment disables live research. PDF uses basic Latin fonts; Excel is a raw evidence sheet. No live credentials are used in CI.

Example:
```bash
marketing-research --brand "Adya Organics" --website https://adyaorganics.com --keyword "bilona ghee" --keyword "cold pressed mustard oil" --export research.json
```
Use .xlsx or .pdf for alternate exports. See source status fields before drawing conclusions.
