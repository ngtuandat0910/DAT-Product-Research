# V3.2.6 OAuth integration — deployment gate

Keep the existing Render Free service and exact MCP endpoint:
https://dat-product-research-mcp-vm95.onrender.com/mcp

This release adds OPTIONAL resource-server support, not an identity provider. Existing DAT_API_KEY remains unchanged. Until the three OAuth variables are configured, OAuth is disabled and existing clients retain their previous behavior. Do not expose the service anonymously or distribute the legacy API key to new users.

## Operator
1. Use an established OAuth authorization server (DAT corporate IdP if MCP-compatible, or an Auth0 development tenant). Confirm plan/features and disable public sign-up; authorize only invited staff. Do not create a paid subscription automatically.
2. Configure an API with identifier equal to the exact MCP URL, RS256, RFC 9068 JWT access-token profile (typ at+jwt, client_id, sub, scope), and scope dat:research. Restrict authorization to approved users. Reject client credentials for this API; use authorization code + PKCE S256. For Auth0 enable RFC 8707 Resource Parameter Compatibility Profile. Enable supported CIMD registration or DCR after checking provider and host compatibility. If using a predefined client, use the exact callback shown by ChatGPT's MCP management UI. Verify discovery metadata, token endpoint auth methods and issuer consistency.
3. In the existing Render Environment UI configure DAT_OAUTH_ISSUER (exact issuer including trailing slash if published), DAT_OAUTH_JWKS_URL (trusted HTTPS jwks_uri), DAT_OAUTH_RESOURCE (exact MCP URL). Keep DAT_API_KEY unchanged. Never put credentials in GitHub or chat. Configure all three in one save; partial configuration fails startup. No provider credentials are needed on the resource server. Confirm deploy LIVE, protected-resource metadata, anonymous 401 and legacy API key regression.
4. Only after live OAuth discovery is verified, change the existing plugin mcp.json auth from api_key to oauth with actual registered mode (CIMD/DCR/predefined) and scopes. Preserve 18 skills and assets. Use the host's secure connection UI to sign in; test on a fresh ChatGPT conversation. Never claim OAuth acceptance based on signed test tokens.
5. Run dat_preflight, all four tools, actual product research and PDF download/visual review. Record separately CI fixture, live API-key and live OAuth results.

## Rollback
Remove all three OAuth environment variables together; legacy API-key access remains. Restore plugin auth to previous API-key release if changed. No runtime, logo, endpoint, plan or database change is required. This service remains restricted to public technical input. OAuth does not implement confidential-data isolation or per-user quotas.

## Tests
test_oauth_resource.py exercises generated RSA test tokens, scope, audience, issuer, expiry, signature, token type, metadata and the two auth paths using an ASGI test client. test_mcp.py retains real container protocol/engine/PDF fixture checks. Neither test creates a real OAuth tenant or proves ChatGPT linking.
