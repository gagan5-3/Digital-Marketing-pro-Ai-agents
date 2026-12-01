# Authenticated internet-facing deployment

This reference configuration is for a small trusted group, not an anonymous public service. Use a Linux host with Docker Compose, two DNS names pointing to it, and inbound TCP 80/443. Do not expose backend ports. Keep the host patched.

From the repository root, copy deploy/.env.example to deploy/.env (do not commit it). Generate a bcrypt password hash interactively with:

    docker run --rm -it caddy:2-alpine caddy hash-password

Set both real DNS names, username and hash (single quoted). Restrict permissions with chmod 600 deploy/.env. Use a unique strong password.

    docker compose --env-file deploy/.env -f deploy/compose.yml config --quiet
    docker compose --env-file deploy/.env -f deploy/compose.yml up -d --build

Caddy obtains TLS certificates when DNS and network prerequisites are met. Both sites require HTTP Basic authentication over HTTPS. API and dashboard containers are non-root, resource limited, read-only and on an internal network; dashboard cloud provider selection is disabled. No provider keys are required. MCP remains local.

Before inviting users, verify TLS, unauthenticated 401 responses, authenticated /health, dashboard websocket behavior, request size rejection and resource limits. Rotate credentials and rebuild patched images regularly. Do not log or share confidential input. Basic auth is shared access, not per-user identity; add an identity-aware gateway, per-user authorization, rate limiting and monitoring before broad public use. Streamlit message limits are not a substitute for rate limiting. Image tags and dependencies are not digest locked. No live deployment has been verified.
