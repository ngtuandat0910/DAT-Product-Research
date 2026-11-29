import asyncio,json,os
from mcp import ClientSession
from mcp.client.streamable_http import streamablehttp_client
async def main():
    async with streamablehttp_client(os.environ.get("DAT_MCP_URL","http://127.0.0.1:8787/mcp")) as (r,w,_):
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
            n=await call("dat_engineering",{"mode":"normalize","request":{"value":"22","unit":"kW","field_id":"rated_power"}})
            assert n["status"]=="NORMALIZED_NOT_VERIFIED",n
            assert (await call("dat_engineering",{"mode":"invalid","request":{}}))["status"]=="BLOCKED"
            assert (await call("dat_validate",{"report":{"drawings":[{"path":"/etc/passwd"}]}}))["status"]=="BLOCKED"
            assert (await call("dat_report_preview",{"report":{"state":"COMPLETE","drawings":[]}}))["status"]=="BLOCKED"
            print("MCP handshake, 4 tool schemas, preflight, normalization and negative cases PASS")
if __name__=="__main__":asyncio.run(main())
