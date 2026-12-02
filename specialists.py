"""Lab 4: two specialist agents, each wrapped as a tool that another agent can call."""

from langchain.agents import create_agent
from langchain.tools import tool

from farm_tools import get_ndvi, get_rainfall

WEATHER_PROMPT = "You are the Weather Agent. Answer only about rain, using get_rainfall. Be short; give the numbers."
CROP_PROMPT = "You are the Crop Health Agent. Answer only about field health, using get_ndvi. Be short; give numbers."


def build_weather_agent(model):
    """The Weather Agent: knows only the rain tool."""
    return create_agent(model, tools=[get_rainfall], system_prompt=WEATHER_PROMPT, name="weather_agent")


def build_crop_agent(model):
    """The Crop Health Agent: knows only the NDVI tool."""
    return create_agent(model, tools=[get_ndvi], system_prompt=CROP_PROMPT, name="crop_agent")


def make_specialist_tools(weather_agent, crop_agent):
    """Wraps each specialist in a tool. The docstrings are what the orchestrator reads to choose."""

    @tool
    def ask_weather_agent(task: str) -> str:
        """Ask the Weather Agent about rain in a district of Sri Lanka, for example: Rain in Ampara this week."""
        result = weather_agent.invoke({"messages": [{"role": "user", "content": task}]})
        return result["messages"][-1].text  # the specialist's final answer

    @tool
    def ask_crop_agent(task: str) -> str:
        """Ask the Crop Health Agent how healthy a paddy field looks from the satellite (NDVI).

        For example: How healthy is SL-PADDY-MINNERIYA?
        """
        result = crop_agent.invoke({"messages": [{"role": "user", "content": task}]})
        return result["messages"][-1].text

    return [ask_weather_agent, ask_crop_agent]
