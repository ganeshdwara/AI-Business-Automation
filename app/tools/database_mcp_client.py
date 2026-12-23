
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_database_tools():

    server_params = StdioServerParameters(
        command="python",
        args=["-m", "app.tools.mcp_servers.database_server"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # List available tools
            tools = await session.list_tools()

            print("Available Database MCP Tools:")

            for tool in tools.tools:
                print("-", tool.name)

            # Save business information
            save_result = await session.call_tool(
                "save_business_data",
                arguments={
                    "business_name": "AI Automation Solutions",
                    "industry": "Technology",
                    "status": "active"
                }
            )

            print("\nSave Result:")
            print(save_result.content[0].text)

            # Retrieve business information
            get_result = await session.call_tool(
                "get_business_data",
                arguments={
                    "business_name": "AI Automation Solutions"
                }
            )

            print("\nRetrieved Business:")
            print(get_result.content[0].text)


if __name__ == "__main__":

    asyncio.run(run_database_tools())
