"""DAT V3.2 gateway; public technical input only, no persistent customer data."""
import base64, hashlib, json, os, pathlib, subprocess, sys, tempfile, threading
from mcp.server.fastmcp import FastMCP
from mcp.types import ToolAnnotations, TextContent, EmbeddedResource, BlobResourceContents
ROOT=pathlib.Path(os.environ.get("DAT_RUNTIME_ROOT",str(pathlib.Path(__file__).resolve().parent.parent/"runtime/v3.1.1"))).resolve()
SLOTS=threading.BoundedSemaphore(2)
LIMIT=750000
mcp=FastMCP("DAT Product Research",host="0.0.0.0",port=8787,stateless_http=True,json_response=True,instructions="Public technical data only. No customer data or secrets. Screening is not approval. Verified dimensions required, drawings optional.")
READ=ToolAnnotations(readOnlyHint=True,destructiveHint=False,idempotentHint=True,openWorldHint=False)
def bounded(data):
    raw=json.dumps(data,ensure_ascii=False,allow_nan=False).encode("utf-8")
    if len(raw)>LIMIT:raise ValueError("Input too large")
    return raw
def run(relative,*args,timeout=45):
    p=subprocess.run([sys.executable,str(ROOT/relative),*map(str,args)],cwd=ROOT,capture_output=True,text=True,encoding="utf-8",timeout=timeout)
    try:r=json.loads(p.stdout)
    except ValueError:r={}
    if p.returncode:return {"status":"BLOCKED","reason":"CANONICAL_ENGINE_REJECTED","exit_code":p.returncode}
    return r or {"status":"BLOCKED","reason":"INVALID_ENGINE_OUTPUT"}
def guard(fn):
    if not SLOTS.acquire(blocking=False):return {"status":"BLOCKED","reason":"BUSY_RETRY_LATER"}
    try:return fn()
    except subprocess.TimeoutExpired:return {"status":"BLOCKED","reason":"ENGINE_TIMEOUT"}
    except (ValueError,TypeError,KeyError,OSError):return {"status":"BLOCKED","reason":"INVALID_OR_MISSING_INPUT"}
    finally:SLOTS.release()
@mcp.tool(annotations=READ)
def dat_preflight()->dict:
    """Run real canonical preflight; does not validate product facts."""
    def work():
        r=run("skills/dat-report-runtime/scripts/dat_runtime.py","preflight","--package",ROOT)
        return {"gateway_version":"3.2.7","runtime_distribution":"3.1.1","status":r.get("status","BLOCKED"),"reason":r.get("reason"),"runtime":r.get("runtime"),"exit_code":r.get("exit_code"),"technical_verification":"NOT_RUN"}
    return guard(work)
@mcp.tool(annotations=READ)
def dat_engineering(mode:str,request:dict,records:list[dict]|None=None)->dict:
    """Normalize, compare, screen or match public facts under the V3.0 engineering contract. SCREEN_PASS is not DIRECT."""
    def work():
        if mode not in ("normalize","compare","screen","match") or len(records or [])>500:raise ValueError("mode or count")
        with tempfile.TemporaryDirectory(prefix="dat-mcp-") as d:
            p=pathlib.Path(d);(p/"request.json").write_bytes(bounded(request));(p/"records.json").write_bytes(bounded({"records":records or []}))
            out=p/"out.json";args=[mode,p/"request.json","--out",out]
            if mode!="normalize":args.extend(["--records",p/"records.json"])
            r=run("skills/dat-engineering-intelligence/scripts/dat_intelligence.py",*args)
            if not out.is_file():return r
            if out.stat().st_size>LIMIT:return {"status":"BLOCKED","reason":"OUTPUT_TOO_LARGE"}
            return json.loads(out.read_text(encoding="utf-8"))
    return guard(work)
@mcp.tool(annotations=READ)
def dat_validate(report:dict)->dict:
    """Canonical V2.2 validator for report JSON. No file paths or drawings accepted; structure checks are not evidence verification."""
    def work():
        if report.get("drawings"):raise ValueError("drawings unsupported")
        with tempfile.TemporaryDirectory(prefix="dat-mcp-") as d:
            p=pathlib.Path(d)/"report.json";p.write_bytes(bounded(report))
            return run("skills/dat-product-research/scripts/dat_engine_v22.py","validate",p)
    return guard(work)
@mcp.tool(annotations=READ)
def dat_report_preview(report:dict)->list[TextContent|EmbeddedResource]:
    """Generate a DRAFT PDF using canonical runtime and DAT logo. No confidential data or drawings. Embedded resource delivery depends on host; visual approval required."""
    def work():
        if report.get("drawings") or report.get("state")!="DRAFT":raise ValueError("draft only")
        with tempfile.TemporaryDirectory(prefix="dat-mcp-") as d:
            p=pathlib.Path(d);src=p/"report.json";src.write_bytes(bounded(report));out=p/"run"
            r=run("skills/dat-report-runtime/scripts/dat_runtime.py","prepare","--package",ROOT,"--data",src,"--out",out,timeout=100)
            if r.get("status")!="PENDING_VISUAL_REVIEW":return r if r.get("status")=="BLOCKED" else {"status":"BLOCKED","reason":"UNEXPECTED_PREVIEW_STATUS"}
            pdf=out/"DAT_report_REVIEW.pdf"
            manifest_path=out/"run-manifest.json"
            if not pdf.is_file() or not manifest_path.is_file():return {"status":"BLOCKED","reason":"PDF_OR_MANIFEST_MISSING"}
            manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
            if manifest!=r or manifest.get("data_state")!="DRAFT" or manifest.get("site_approval") is not False:return {"status":"BLOCKED","reason":"PREVIEW_MANIFEST_MISMATCH"}
            if pdf.stat().st_size>2000000:return {"status":"BLOCKED","reason":"PDF_TOO_LARGE_FOR_MCP_RESOURCE"}
            data=pdf.read_bytes();sha=hashlib.sha256(data).hexdigest()
            if not data.startswith(b"%PDF-") or sha!=manifest.get("files_sha256",{}).get(pdf.name):return {"status":"BLOCKED","reason":"PDF_INTEGRITY_MISMATCH"}
            return [TextContent(type="text",text=json.dumps({"status":"PENDING_VISUAL_REVIEW","state":"DRAFT","pages":r.get("pages"),"sha256":sha,"site_approval":False})),EmbeddedResource(type="resource",resource=BlobResourceContents(uri="dat://report/"+sha+".pdf",mimeType="application/pdf",blob=base64.b64encode(data).decode("ascii")))]
    result=guard(work)
    return result if isinstance(result,list) else [TextContent(type="text",text=json.dumps(result))]
# Hosted path uses a shared API key for public technical data only.
# Per-user OAuth and isolation are required before confidential use.
import hmac
import logging
import uvicorn

mcp_http_log = logging.getLogger("uvicorn.error")
class Gateway:
    def __init__(self, app, key):
        self.app,self.key=app,key
    async def __call__(self,scope,receive,send):
        if scope["type"]!="http":return await self.app(scope,receive,send)
        method = scope["method"]
        path = scope["path"]
        if path == "/mcp":
            downstream_send = send

            async def send(message):
                if message["type"] == "http.response.start":
                    mcp_http_log.info("MCP HTTP %s /mcp %d", method, message["status"])
                await downstream_send(message)

        async def reply(code, body, extra_headers=()):
            headers = [(b"content-type", b"application/json"), (b"cache-control", b"no-store")]
            headers.extend(extra_headers)
            await send({"type": "http.response.start", "status": code, "headers": headers})
            await send({"type":"http.response.body","body":body})
        if scope["path"]=="/healthz":return await reply(200,b'{"status":"up"}')
        if path == "/mcp" and method == "GET":
            return await reply(405, b'{"error":"Method Not Allowed"}', [(b"allow", b"POST")])
        headers=dict(scope.get("headers",[]))
        authorized=bool(self.key) and hmac.compare_digest(headers.get(b"authorization",b""),b"Bearer "+self.key)
        if self.key and not authorized and scope["method"]!="POST":
            return await reply(401,b'{"error":"Unauthorized"}')
        if scope["method"]=="POST":
            body=bytearray()
            while True:
                event=await receive()
                if event["type"]=="http.disconnect":return
                body.extend(event.get("body",b""))
                if len(body)>1000000:return await reply(413,b'{"error":"Input too large"}')
                if not event.get("more_body"):break
            if self.key and not authorized:
                try:
                    message=json.loads(body)
                    method=message.get("method")
                    params=message.get("params") or {}
                except (ValueError,AttributeError):
                    return await reply(401,b'{"error":"Unauthorized"}')
                public_methods={"initialize","notifications/initialized","tools/list"}
                public_tools={"dat_preflight","dat_engineering"}
                if method not in public_methods and not (method=="tools/call" and params.get("name") in public_tools):
                    return await reply(401,b'{"error":"Bearer required for this tool"}')
            first=True
            async def replay():
                nonlocal first
                if first:
                    first=False
                    return {"type":"http.request","body":bytes(body),"more_body":False}
                return await receive()
            return await self.app(scope,replay,send)
        return await self.app(scope,receive,send)
if __name__=="__main__":
    key=os.environ.get("DAT_API_KEY","").encode()
    if os.environ.get("RENDER") and len(key)<32:raise RuntimeError("Hosted MCP requires a strong DAT_API_KEY")
    uvicorn.run(Gateway(mcp.streamable_http_app(),key),host="0.0.0.0",port=int(os.environ.get("PORT","8787")),limit_concurrency=16,timeout_keep_alive=5,access_log=False)

