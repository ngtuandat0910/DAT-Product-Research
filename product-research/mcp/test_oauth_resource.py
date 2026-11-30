"""Local deterministic OAuth regression; generated RSA keys are test-only."""
import os, time, unittest
from types import SimpleNamespace
from unittest.mock import patch
import httpx
import jwt
from cryptography.hazmat.primitives.asymmetric import rsa
from oauth_resource import OAuthResource, RESOURCE, SCOPE
from server import Gateway

ISS = "https://idp.example.test/"
KEY = b"ci-test-only-not-a-real-secret-123456"
class OAuthTests(unittest.IsolatedAsyncioTestCase):
    @classmethod
    def setUpClass(cls):
        cls.signer = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        cls.other = rsa.generate_private_key(public_exponent=65537, key_size=2048)
        class Jwks:
            def get_signing_key_from_jwt(self, token):
                return SimpleNamespace(key=cls.signer.public_key())
        cls.oauth = OAuthResource(ISS, ISS+".well-known/jwks.json", jwks=Jwks())

    def token(self, overrides=None, signer=None, typ="at+jwt"):
        now = int(time.time())
        claims = {"iss": ISS, "aud": RESOURCE, "sub": "user:test", "client_id": "test-client",
                  "iat": now, "exp": now+300, "scope": SCOPE}
        claims.update(overrides or {})
        return jwt.encode(claims, signer or self.signer, algorithm="RS256", headers={"typ":typ,"kid":"test"})

    def test_token_gates(self):
        self.assertTrue(self.oauth.valid(self.token()))
        for claims in [{"iss":"https://wrong.example/"},{"aud":"https://wrong.example/mcp"},
                       {"exp":int(time.time())-60},{"nbf":int(time.time())+120},
                       {"scope":"other:read"},{"scope":SCOPE+"x"},{"sub":"machine@clients"},
                       {"gty":"client-credentials"},{"client_id":None}]:
            with self.subTest(claims=claims):
                self.assertFalse(self.oauth.valid(self.token(claims)))
        self.assertFalse(self.oauth.valid(self.token(signer=self.other)))
        self.assertFalse(self.oauth.valid(self.token(typ="JWT")))
        self.assertFalse(self.oauth.valid("invalid"))
        self.assertFalse(self.oauth.valid(jwt.encode({"iss":ISS}, "not-a-real-secret-at-all-1234567", algorithm="HS256")))

    def test_config_disabled_or_partial(self):
        with patch.dict(os.environ, {}, clear=True):
            self.assertIsNone(OAuthResource.from_env())
        with patch.dict(os.environ, {"DAT_OAUTH_ISSUER":ISS}, clear=True):
            with self.assertRaises(ValueError):
                OAuthResource.from_env()
        with self.assertRaises(ValueError):
            OAuthResource("http://idp.example.test/", ISS)

    async def test_gateway(self):
        async def inner(scope, receive, send):
            await send({"type":"http.response.start","status":200,"headers":[]})
            await send({"type":"http.response.body","body":b"ok"})
        for oauth in (None, self.oauth):
            async with httpx.AsyncClient(transport=httpx.ASGITransport(app=Gateway(inner,KEY,oauth)),base_url=RESOURCE.removesuffix("/mcp")) as c:
                path=RESOURCE
                r=await c.post(path,json={})
                self.assertEqual(r.status_code,401)
                self.assertEqual((await c.post(path,json={},headers={"Authorization":"Bearer "+KEY.decode()})).status_code,200)
                self.assertEqual((await c.get("/healthz")).status_code,200)
                if oauth:
                    self.assertIn("resource_metadata=",r.headers["www-authenticate"])
                    meta=await c.get("/.well-known/oauth-protected-resource/mcp")
                    self.assertEqual(meta.json()["resource"],RESOURCE)
                    self.assertEqual(meta.json()["authorization_servers"],[ISS])
                    self.assertEqual((await c.post(path,json={},headers={"Authorization":"Bearer "+self.token()})).status_code,200)
                    self.assertEqual((await c.post(path,json={},headers={"Authorization":"Bearer "+self.token({"scope":"wrong"})})).status_code,401)
                else:
                    self.assertEqual((await c.get("/.well-known/oauth-protected-resource")).status_code,401)

if __name__ == "__main__":
    unittest.main()
