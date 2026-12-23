
import asyncio

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def run_research_tools(query):

    server_params = StdioServerParameters(
        command="python",
        args=["-m", "app.tools.mcp_servers.research_server"]
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            # Tool 1: Business topic research
            topic_result = await session.call_tool(
                "search_business_topic",
                arguments={"topic": query}
            )

            # Tool 2: Market insights
            market_result = await session.call_tool(
                "get_market_insights",
                arguments={"industry": query}
            )

            # Tool 3: Competitor analysis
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
