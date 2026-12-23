
from mcp.server.fastmcp import FastMCP

from app.database.mongodb import customer_collection

mcp = FastMCP("Customer Server")


@mcp.tool()
def save_customer(
    name: str,
    email: str,
    query: str
) -> str:
    """Save customer information into MongoDB."""

    result = customer_collection.insert_one({
        "name": name,
        "email": email,
        "query": query
    })

    return f"Customer saved successfully. ID: {result.inserted_id}"


@mcp.tool()
def get_customer(email: str) -> dict:
    """Retrieve customer information using email."""

    customer = customer_collection.find_one(
        {"email": email},
        {"_id": 0}
    )

    return customer or {"message": "Customer not found"}


if __name__ == "__main__":
    mcp.run()

