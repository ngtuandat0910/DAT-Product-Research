import asyncio,json,os,base64,hashlib,urllib.request,urllib.error,pathlib,sys
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
async def main():
    url=os.environ.get("DAT_MCP_URL","http://127.0.0.1:8787/mcp")
    key=os.environ.get("DAT_API_KEY","")
    if key:
        try:urllib.request.urlopen(urllib.request.Request(url,method="POST",data=b"{}"),timeout=10)
        except urllib.error.HTTPError as e:assert e.code==401,e.code
        else:raise AssertionError("Unauthenticated request accepted")
    async with streamablehttp_client(url,headers={"Authorization":"Bearer "+key} if key else None) as (r,w,_):
        async with ClientSession(r,w) as session:
            await session.initialize()
            tools=await session.list_tools()
            assert {x.name for x in tools.tools}=={"dat_preflight","dat_engineering","dat_validate","dat_report_preview"}
            async def call(name,args):
                result=await session.call_tool(name,args)
                assert not result.isError,result
                return json.loads(result.content[0].text)
            pre=await call("dat_preflight",{})
            assert pre["status"]=="PASS",pre
            assert pre["gateway_version"]=="3.2.5",pre
            assert pre["technical_verification"]=="NOT_RUN",pre
            n=await call("dat_engineering",{"mode":"normalize","request":{"value":"22","unit":"kW","field_id":"rated_power"}})
            assert n["status"]=="NORMALIZED_NOT_VERIFIED",n
            assert (await call("dat_engineering",{"mode":"invalid","request":{}}))["status"]=="BLOCKED"
            assert (await call("dat_validate",{"report":{"drawings":[{"path":"/etc/passwd"}]}}))["status"]=="BLOCKED"
            assert (await call("dat_report_preview",{"report":{"state":"COMPLETE","drawings":[]}}))["status"]=="BLOCKED"
            # Positive validation and PDF resource test with synthetic data and real logo.
            root=pathlib.Path(__file__).resolve().parent.parent/"runtime/v3.1.1"
            sys.path.insert(0,str(root/"skills/dat-report-runtime/tests"))
            import test_runtime as fixture
            fixture.RuntimeTests.setUpClass()
            try:
                report=fixture.RuntimeTests.report
                report["drawings"]=[]
                v=await call("dat_validate",{"report":report})
                assert v.get("valid") is True,v
                pdf=await session.call_tool("dat_report_preview",{"report":report})
                assert not pdf.isError,pdf
                meta=json.loads(pdf.content[0].text)
                assert meta["status"]=="PENDING_VISUAL_REVIEW",meta
                data=base64.b64decode(pdf.content[1].resource.blob)
                assert data.startswith(b"%PDF-")
                assert hashlib.sha256(data).hexdigest()==meta["sha256"],meta
                assert meta["state"]=="DRAFT" and meta["site_approval"] is False,meta
            finally:fixture.RuntimeTests.tearDownClass()
            print("MCP auth, handshake, preflight, normalization, validation, PDF and negative cases PASS")
if __name__=="__main__":asyncio.run(main())
