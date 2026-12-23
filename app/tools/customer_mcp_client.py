
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_customer_tools(name, email, query):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.tools.mcp_servers.customer_server"],
        env=os.environ.copy()
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            tools = await session.list_tools()

            print("Available Customer MCP Tools:")

            for tool in tools.tools:
                print("-", tool.name)

            save_result = await session.call_tool(
                "save_customer",
                arguments={
                    "name": name,
                    "email": email,
                    "query": query
                }
            )

            print("\nSave Result:")
            print(save_result.content[0].text)

            get_result = await session.call_tool(
                "get_customer",
                arguments={
                    "email": email
                }
            )

            print("\nRetrieved Customer:")
            print(get_result.content[0].text)


if __name__ == "__main__":
    asyncio.run(
        run_customer_tools(
            "Test Customer",
            "test@example.com",
            "Product enquiry"
        )
    )
