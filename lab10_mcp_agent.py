"""Lab 10: an agent whose tools come from the market MCP server, over the network, like AgriVibe and FieldSat."""

import asyncio
import warnings

from langchain.agents import create_agent

from common import make_model

with warnings.catch_warnings():
    warnings.simplefilter("ignore")  # langchain.mcp is marked beta; the warning is expected
    from langchain.mcp import MCPAdapter

MARKET_URL = "http://127.0.0.1:8002/mcp"


async def main():
    async with MCPAdapter(MARKET_URL) as adapter:
        tools = await adapter.list_tools()  # the server tells us which tools it has
    print("Tools from the server:", [tool.name for tool in tools])

    agent = create_agent(
        make_model(),
        tools=tools,
        system_prompt="You answer questions about rice prices. Use the tools for every price; never guess one.",
    )
    question = "What was the price of Nadu rice last week, and what is its guaranteed price?"
    result = await agent.ainvoke({"messages": [{"role": "user", "content": question}]})  # MCP tools need ainvoke
    print(result["messages"][-1].text)


asyncio.run(main())
