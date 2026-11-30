# DAT Product Research V3.2.5 — Remote MCP recovery
Runtime v3.1.1 with optional drawings. Tools: real preflight, engineering, validation, bounded draft PDF. No persistent customer storage.

## Operator (one time)
1. On an authorized Docker host, clone the repo and run `docker compose -f product-research/mcp/compose.yaml up -d --build`. Port 8787 binds loopback.
2. Configure Secure MCP Tunnel or authenticated HTTPS proxy following https://developers.openai.com/plugins/deploy/connect-chatgpt . Do not expose raw port publicly. Configure request limits (1 MB), rate limits and timeout. For confidential work, implement MCP OAuth 2.1 and per-user authorization before deployment; this candidate is for public technical data only.
3. Test actual endpoint /mcp. In ChatGPT Plugins > Add custom MCP server, enter the real endpoint or tunnel and approve. Verify PDF resource delivery; an embedded PDF is not guaranteed to become a downloadable attachment in ChatGPT.
4. CI builds and tests the container and publishes a commit-tagged GHCR image. Deploy by digest after verification. Image publication is not live hosting. A hosting account and deployment credentials must be configured separately.

## End user
Use the connected/sharable plugin once the operator supplies its actual installation link. No local runtime needed for remote tools. A repository URL is not an MCP endpoint; ChatGPT installation still requires supported connection and approval. Codex can clone and execute the local runtime.

## Status
New Render deployment is LIVE: https://dat-product-research-mcp-vm95.onrender.com/mcp (Free Singapore). Recovery CI passed with synthetic data. Authenticated ChatGPT calls, downloadable PDF, real-product benchmarks and per-user OAuth remain unverified.
