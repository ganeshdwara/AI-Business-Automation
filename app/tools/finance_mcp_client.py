
import asyncio
import os
import sys

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def calculate_financial_metrics(
    revenue,
    expenses,
    investment,
    return_amount
):

    server_params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "app.tools.mcp_servers.finance_server"],
        env=os.environ.copy()
    )

    async with stdio_client(server_params) as (read, write):

        async with ClientSession(read, write) as session:

            await session.initialize()

            profit_result = await session.call_tool(
                "calculate_profit",
                arguments={
                    "revenue": revenue,
                    "expenses": expenses
                }
            )

            margin_result = await session.call_tool(
                "calculate_profit_margin",
                arguments={
                    "revenue": revenue,
                    "profit": revenue - expenses
                }
            )

            roi_result = await session.call_tool(
                "calculate_roi",
                arguments={
                    "investment": investment,
                    "return_amount": return_amount
                }
            )

            return {
                "profit": profit_result.content[0].text,
                "profit_margin": margin_result.content[0].text,
                "roi": roi_result.content[0].text
            }
