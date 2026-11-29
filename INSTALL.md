# DAT Product Research V3.2 — Installation
Repository: https://github.com/ngtuandat0910/DAT-Product-Research

## User (ChatGPT)
This repo contains the portable plugin under `plugin/dat-product-research/` and the remote server source. Ask an authorized ChatGPT/Codex agent to inspect that directory and use the supported plugin installer. Do not run unreviewed code or claim a connection from a GitHub URL alone. The package currently has skills and runtime bootstrap, not a live MCP binding. Once the operator supplies the actual HTTPS /mcp endpoint, add it using ChatGPT Plugins > + > Add custom MCP server. Choose API key/Bearer if available; enter the operator-provided key through the supported credential UI, not chat or GitHub. Review and approve the connection. Run dat_preflight; a real PASS is needed. If account policy disallows custom MCP or API key, use an authorized workspace/Tunnel. Do not send confidential data to this shared-key gateway.

## Operator: Render
[Deploy Blueprint on Render](https://dashboard.render.com/blueprint/new?repo=https://github.com/ngtuandat0910/DAT-Product-Research)
Use the repo's render.yaml; confirm hosting terms and plan in your account. Free is a trial configuration and may have cold starts, memory/time limits. Render generates DAT_API_KEY; keep it private. Once service is running, copy its real HTTPS URL, append /mcp, and test authenticated tool discovery, preflight, report resource delivery and denial without key. Only then bind the endpoint to the plugin. CI checksPass triggers redeployment when linked service and Git provider are configured. No endpoint is assumed or reserved. Public data only; for internal engineering add per-user OAuth, rate limits and data isolation before production.

## Codex
Clone repo, inspect plugin directory, use verified runtime v3.1.1 release and bootstrap or run install.py in pinned runtime. Local execution depends on host permissions.

## Share
Send repository URL plus this INSTALL.md. A complete one-link installation still depends on supported host installation capability, live MCP, permission/approval and private/workspace sharing or public review. Do not confuse source availability with installed plugin.
