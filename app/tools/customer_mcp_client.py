
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_customer_tools(name, email, query):

    server_params = StdioServerParameters(
        command="python",
        args=["-m", "app.tools.mcp_servers.customer_server"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # List available customer tools
            tools = await session.list_tools()

            print("Available Customer MCP Tools:")

            for tool in tools.tools:
                print("-", tool.name)

            # Save customer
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

            # Retrieve customer
            get_result = await session.call_tool(
                "get_customer",
                arguments={
                    "email": "rahul@example.com"
                }
            )

            print("\nRetrieved Customer:")
            print(get_result.content[0].text)


if __name__ == "__main__":
    asyncio.run(run_customer_tools())
