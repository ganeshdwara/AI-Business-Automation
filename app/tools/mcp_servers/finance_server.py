
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Finance Server")


@mcp.tool()
def calculate_profit(revenue: float, expenses: float) -> float:
    """Calculate business profit."""
    return revenue - expenses


@mcp.tool()
def calculate_profit_margin(revenue: float, profit: float) -> float:
    """Calculate profit margin percentage."""

    if revenue <= 0:
        raise ValueError("Revenue must be greater than zero.")

    return (profit / revenue) * 100


@mcp.tool()
def calculate_roi(investment: float, return_amount: float) -> float:
    """Calculate return on investment percentage."""

    if investment <= 0:
        raise ValueError("Investment must be greater than zero.")

    return ((return_amount - investment) / investment) * 100


if __name__ == "__main__":
    mcp.run()
