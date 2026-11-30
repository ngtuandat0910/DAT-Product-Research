# DAT Product Research V3.2.5 — Installation

Repository: https://github.com/ngtuandat0910/DAT-Product-Research

Remote MCP is deployed on Render Free (Singapore). Render reports LIVE on the new service; recovery container/protocol CI [passed](https://github.com/ngtuandat0910/DAT-Product-Research/actions/runs/46450871034). The external HTTPS probe was updated to the new endpoint; result pending verification. Endpoint: https://dat-product-research-mcp-vm95.onrender.com/mcp. Authenticated calls from ChatGPT and PDF attachment delivery still require acceptance testing.

## End user
Ask ChatGPT or Codex with supported plugin installation capability to inspect `plugin/dat-product-research/` and install the package. Review and approve. The included mcp.json declares Bearer API key authentication. Enter the operator-provided key via the host's credential UI, never in chat or GitHub. Run dat_preflight, discover tools, then test a public-data request and PDF. If the host cannot install/connect, report BLOCKED; a repo link alone is not installation. No local Python or ZIP upload is required for connected remote tools.

## Operator
Render service: https://dashboard.render.com/web/srv-dc6pe33l550s73b2le8g . Retrieve DAT_API_KEY from the Environment page and distribute securely to authorized users only. Do not store it in the repository. Shared-key service is public-technical-data-only; no confidential customer information. Add per-user authentication and isolation before confidential production use. Free tier may sleep or have resource constraints. GitHub CI and Render automatic deployment are configured; do not assume every code push is live until verified.

## Codex fallback
Use pinned v3.1.1 runtime release, verify SHA-256 and run preflight if remote execution unavailable and host permits local installation.
