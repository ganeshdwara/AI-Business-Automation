
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_database_tools():

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.tools.mcp_servers.database_server"],
        env=os.environ.copy()
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("Available Database MCP Tools:")

            for tool in tools.tools:
                print("-", tool.name)


if __name__ == "__main__":
    asyncio.run(run_database_tools())
