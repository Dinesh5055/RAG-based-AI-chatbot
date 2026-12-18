import sys
from langchain_mcp_adapters.client import MultiServerMCPClient

async def load_mcp_tools():
    client = MultiServerMCPClient({"company": {
        "command": sys.executable, "args": ["-m", "app.mcp.tools"], "transport": "stdio"}})
    return await client.get_tools()
