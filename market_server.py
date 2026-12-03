"""Lab 9: a tiny MCP server with two tools, like Case 1's market-mcp. The prices are made up for practice."""

from fastmcp import FastMCP
from fastmcp.exceptions import ToolError

# Rupees per kg. MADE UP for practice: not real market prices.
PRICES = {
    "Nadu": {1: 98, 2: 101, 3: 104},
    "Samba": {1: 118, 2: 121, 3: 119},
}
GUARANTEED = {"Nadu": 102, "Samba": 120}  # also made up

mcp = FastMCP(
    "Market (practice)",
    instructions="Practice prices, made up. Weeks are 1 to 3, where 3 is last week. Never guess a price.",
)


@mcp.tool
def get_price(variety: str, week: int) -> dict:
    """The market price of one rice variety in one week, in rupees per kg. Weeks are 1 to 3; 3 is last week."""
    if variety not in PRICES:
        raise ToolError(f"Unknown variety {variety}. Known varieties: {', '.join(PRICES)}.")
    if week not in PRICES[variety]:
        raise ToolError(f"No price for week {week}. Weeks are 1 to 3.")
    return {"variety": variety, "week": week, "price_rs_per_kg": PRICES[variety][week], "made_up": True}


@mcp.tool
def get_guaranteed_price(variety: str) -> dict:
    """The government's guaranteed price for one rice variety, in rupees per kg."""
    if variety not in GUARANTEED:
        raise ToolError(f"Unknown variety {variety}. Known varieties: {', '.join(GUARANTEED)}.")
    return {"variety": variety, "guaranteed_rs_per_kg": GUARANTEED[variety], "made_up": True}


if __name__ == "__main__":
    mcp.run(transport="http", port=8002)  # serves MCP at http://127.0.0.1:8002/mcp
