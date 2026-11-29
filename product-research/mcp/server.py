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
        return {"gateway_version":"3.2.0","runtime_distribution":"3.1.1","status":r.get("status","BLOCKED"),"reason":r.get("reason")}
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
            pdf=out/"DAT_report_REVIEW.pdf"
            if not pdf.is_file():return r
            if pdf.stat().st_size>2000000:return {"status":"BLOCKED","reason":"PDF_TOO_LARGE_FOR_MCP_RESOURCE"}
            data=pdf.read_bytes();sha=hashlib.sha256(data).hexdigest()
            return [TextContent(type="text",text=json.dumps({"status":"PENDING_VISUAL_REVIEW","state":"DRAFT","pages":r.get("pages"),"sha256":sha,"site_approval":False})),EmbeddedResource(type="resource",resource=BlobResourceContents(uri="dat://report/"+sha+".pdf",mimeType="application/pdf",blob=base64.b64encode(data).decode("ascii")))]
    result=guard(work)
    return result if isinstance(result,list) else [TextContent(type="text",text=json.dumps(result))]
if __name__=="__main__":mcp.run(transport="streamable-http")
