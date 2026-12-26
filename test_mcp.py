import asyncio
import os
import httpx
from dotenv import load_dotenv
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

load_dotenv()

MCP_URL = os.environ.get(
    "MCP_URL",
    "https://entra-risk-mcp-2026.kindsea-c55b364f.uksouth.azurecontainerapps.io/mcp",
)
MCP_API_KEY = os.environ["MCP_API_KEY"]

#Make sure MCP_API_KEY=<your-key> is in your .env file, and if you ever want to test locally again, just set $env:MCP_URL="http://localhost:8000/mcp" before running it.

async def main():
    headers = {"Authorization": f"Bearer {MCP_API_KEY}"}
    async with httpx.AsyncClient(headers=headers, timeout=60.0) as http_client:
        async with streamable_http_client(MCP_URL, http_client=http_client) as (read, write, _):
            async with ClientSession(read, write) as session:
                await session.initialize()

                # 1. List available tools
                tools = await session.list_tools()
                print("Discovered MCP Tools:")
                for t in tools.tools:
                    print(f" - {t.name}: {t.description.strip().splitlines()[0]}")

                # 2. Call get_app_risk_history
                print("\nCalling get_app_risk_history(limit=3)...")
                result = await session.call_tool(
                    "get_app_risk_history", {"app_name": "", "limit": 3}
                )
                print(result.content[0].text[:800])


if __name__ == "__main__":
    asyncio.run(main())
