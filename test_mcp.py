import asyncio
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

async def main():
    async with streamable_http_client("http://localhost:8000/mcp") as (read, write, _):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # 1. List available tools
            tools = await session.list_tools()
            print("Discovered MCP Tools:")
            for t in tools.tools:
                print(f" - {t.name}: {t.description.strip().splitlines()[0]}")

            # 2. Call get_app_risk_history
            print("\nCalling get_app_risk_history(limit=3)...")
            result = await session.call_tool("get_app_risk_history", {"app_name": "", "limit": 3})
            print(result.content[0].text[:800])

asyncio.run(main())
