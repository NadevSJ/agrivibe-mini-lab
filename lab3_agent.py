"""Lab 3: an agent. create_agent runs the loop for us: model, tools, model again, until it answers."""

from langchain.agents import create_agent

from common import make_model
from farm_tools import get_ndvi, get_rainfall

agent = create_agent(
    make_model(),
    tools=[get_rainfall, get_ndvi],
    system_prompt="You help Sri Lankan paddy farmers. Use the tools for every number. Answer in two sentences.",
)

question = "How much rain fell in Polonnaruwa this week, and how healthy is SL-PADDY-MINNERIYA?"
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

for message in result["messages"]:  # every message of the loop, in order
    message.pretty_print()
