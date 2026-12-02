"""Lab 5: the orchestrator. One agent that calls the right specialist for each question."""

from langchain.agents import create_agent

from specialists import build_crop_agent, build_weather_agent, make_specialist_tools

ORCHESTRATOR_PROMPT = (
    "You are AgriVibe's orchestrator. You never answer from memory. "
    "For rain, ask the Weather Agent. For field health, ask the Crop Health Agent. "
    "If a question needs both, ask both. Then write one short answer for the farmer."
)


def build_orchestrator(model):
    """Builds both specialists, wraps them as tools, and gives those tools to the orchestrator."""
    specialist_tools = make_specialist_tools(build_weather_agent(model), build_crop_agent(model))
    return create_agent(model, tools=specialist_tools, system_prompt=ORCHESTRATOR_PROMPT, name="orchestrator")


def tools_called(result) -> list[str]:
    """The names of the tools the orchestrator asked for, in order."""
    return [call["name"] for message in result["messages"] for call in getattr(message, "tool_calls", [])]
