
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def save_research_to_database(topic, report):

    server_params = StdioServerParameters(
        command="python",
        args=["-m", "app.tools.mcp_servers.database_server"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            result = await session.call_tool(
                "save_research_report",
                arguments={
                    "topic": topic,
                    "report": report
                }
            )

            return result.content[0].text
