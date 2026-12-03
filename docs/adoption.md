# Adoption and public demo

## Metrics
Run Package adoption metrics and OpenSSF Criticality measurement from GitHub Actions after merging. Weekly artifacts record PyPI Stats download estimates and the official criticality tool output (deps.dev disabled). Downloads are not unique users or dependent projects; missing data is not zero. Record dates, external merged contributors, and verified dependent projects separately. Never manufacture activity.

## Demo
Use a separate public demo deployment with synthetic examples only. Install the dashboard extra and run the existing Streamlit entry point. Before exposing it publicly, verify offline-only mode, disable credential entry and outbound provider calls, configure resource limits and test browser sessions. The existing authenticated Docker deployment is not a public anonymous demo. Hosting and domain configuration require a maintainer account.

## Community
Invite users to report real use cases and reproducible bugs. Review contributions for correctness and tests, not contributor-count targets. Keep contribution issues small and avoid duplicates.
