
from mcp.server.fastmcp import FastMCP

from app.database.mongodb import (
    business_collection,
    customer_collection,
    research_collection
)

mcp = FastMCP("Database Server")


@mcp.tool()
def save_business_data(
    business_name: str,
    industry: str,
    status: str
) -> str:

    """Save business information into MongoDB."""

    result = business_collection.insert_one({
        "business_name": business_name,
        "industry": industry,
        "status": status
    })

    return f"Business saved successfully. ID: {result.inserted_id}"


@mcp.tool()
def get_business_data(business_name: str) -> dict:

    """Retrieve business information from MongoDB."""

    business = business_collection.find_one(
        {"business_name": business_name},
        {"_id": 0}
    )

    return business or {"message": "Business not found"}


@mcp.tool()
def save_research_report(
    topic: str,
    report: str
) -> str:

    """Save a research report into MongoDB."""

    result = research_collection.insert_one({
        "topic": topic,
        "report": report
    })

    return f"Research report saved. ID: {result.inserted_id}"


if __name__ == "__main__":
    mcp.run()
