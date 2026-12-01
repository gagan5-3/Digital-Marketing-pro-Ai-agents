# Authenticated HTTPS deployment preview

Requires Docker Compose, a server with public DNS for two distinct hostnames, and inbound TCP 80/443. Do not expose backend ports. Copy deploy/env.example to .env and set real hostnames. Generate a password hash interactively with:

```sh
docker run --rm -it caddy:2-alpine caddy hash-password
```

Use a strong unique password and put the bcrypt hash in ACCESS_HASH (single quotes). Protect .env with chmod 600. Never commit it. Run docker compose config --quiet then docker compose up -d --build. Caddy obtains TLS certificates when DNS and ports are correct. Both hosts require HTTP Basic authentication over TLS; Streamlit uses WebSocket proxying. Backend containers are nonroot, resource limited, on an internal network, with no provider credentials. Dashboard is offline-only. Do not use confidential data.

Verify unauthenticated requests return 401, authenticated /health returns 200, dashboard loads and downloads work, and oversized HTTP requests are rejected. Check HTTPS and firewall settings. The shared account is intended for a small trusted group, not anonymous multi-tenant SaaS. Add per-user identity, rate limiting, monitoring, dependency scanning and stronger isolation before broader access. WebSocket messages are not bounded by the HTTP request-body limit. Rotate credentials as needed. No deployment or TLS issuance has been verified.

## Rate limiting and CI

The deployed API allows 30 POST requests per rolling minute globally per process, returning 429 with Retry-After. It is not per-user and does not limit Streamlit WebSocket actions. Deployment CI builds containers and checks authentication, health, API limits and unpublished backend ports using local TLS with certificate verification disabled for smoke tests only. Public certificate trust and interactive dashboard behavior require separate verification.
