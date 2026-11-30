"""Optional OAuth resource server for DAT's existing MCP endpoint.
Authorization code, PKCE, registration, users and token refresh belong to a trusted IdP.
No credentials are stored here. Public technical data only.
"""
import os
from urllib.parse import urlsplit
import jwt

SCOPE = "dat:research"
RESOURCE = "https://dat-product-research-mcp-vm95.onrender.com/mcp"

def https_url(value):
    p = urlsplit(value)
    if p.scheme != "https" or not p.hostname or p.username or p.password or p.query or p.fragment:
        raise ValueError("OAuth configuration requires an absolute HTTPS URL without credentials, query or fragment")
    return value

class OAuthResource:
    def __init__(self, issuer, jwks_url, resource=RESOURCE, jwks=None):
        self.issuer = https_url(issuer)
        self.jwks_url = https_url(jwks_url)
        self.resource = https_url(resource)
        self.jwks = jwks if jwks is not None else jwt.PyJWKClient(
            self.jwks_url, cache_jwk_set=True, lifespan=300, timeout=4)
        self.metadata_url = self.resource.removesuffix("/mcp") + "/.well-known/oauth-protected-resource/mcp"

    @classmethod
    def from_env(cls):
        issuer = os.environ.get("DAT_OAUTH_ISSUER", "")
        jwks = os.environ.get("DAT_OAUTH_JWKS_URL", "")
        resource = os.environ.get("DAT_OAUTH_RESOURCE", "")
        if not any((issuer, jwks, resource)):
            return None
        if not all((issuer, jwks, resource)):
            raise ValueError("Configure all three DAT_OAUTH variables together")
        if os.environ.get("RENDER") and resource != RESOURCE:
            raise ValueError("OAuth resource must match the recovered hosted MCP endpoint")
        return cls(issuer, jwks, resource)

    def metadata(self):
        return {"resource": self.resource, "authorization_servers": [self.issuer],
                "scopes_supported": [SCOPE], "bearer_methods_supported": ["header"]}

    def challenge(self):
        return ('Bearer resource_metadata="' + self.metadata_url + '", scope="' + SCOPE + '"').encode("ascii")

    def valid(self, token):
        if not isinstance(token, str) or len(token) > 8192 or token.count(".") != 2:
            return False
        try:
            header = jwt.get_unverified_header(token)
            # RFC 9068 access-token profile, not OIDC ID tokens; fixed algorithm.
            if header.get("alg") != "RS256" or header.get("typ", "").lower() not in ("at+jwt", "application/at+jwt"):
                return False
            if not isinstance(header.get("kid"), str) or not header["kid"] or len(header["kid"]) > 128:
                return False
            key = self.jwks.get_signing_key_from_jwt(token).key
            claims = jwt.decode(token, key, algorithms=["RS256"], issuer=self.issuer,
                                audience=self.resource, leeway=15,
                                options={"require": ["exp", "iat", "iss", "aud", "sub", "client_id"]})
            sub = claims["sub"]
            if not isinstance(sub, str) or not sub or sub.endswith("@clients") or claims.get("gty") == "client-credentials":
                return False
            scopes = claims.get("scope", "")
            return isinstance(scopes, str) and SCOPE in scopes.split()
        except (jwt.PyJWTError, ValueError, TypeError, AttributeError, OSError):
            return False
