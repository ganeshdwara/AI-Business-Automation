
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_research_tools(query):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.tools.mcp_servers.research_server"],
        env=os.environ.copy()
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            topic_result = await session.call_tool(
                "search_business_topic",
                arguments={"topic": query}
            )

            market_result = await session.call_tool(
                "get_market_insights",
                arguments={"industry": query}
            )

            competitor_result = await session.call_tool(
                "analyse_competitors",
                arguments={"competitor_data": query}
            )

            return {
                "business_research": topic_result.content[0].text,
                "market_insights": market_result.content[0].text,
                "competitor_analysis": competitor_result.content[0].text
            }


if __name__ == "__main__":

    result = asyncio.run(
        run_research_tools("AI automation for small businesses")
    )

    print(result)
