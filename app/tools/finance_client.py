
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


server_params = StdioServerParameters(
    command="python",
    args=["-m", "app.tools.mcp_servers.finance_server"]
)


async def main():

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            print("\nConnected to Finance MCP Server!")

            tools = await session.list_tools()

            print("\nAvailable Finance Tools:")

            for tool in tools.tools:
                print("-", tool.name)

            result = await session.call_tool(
                "calculate_profit",
                arguments={
                    "revenue": 100000,
                    "expenses": 60000
                }
            )

            print("\nProfit Calculation Result:")

            for content in result.content:
                if hasattr(content, "text"):
                    print(content.text)


if __name__ == "__main__":
    asyncio.run(main())
