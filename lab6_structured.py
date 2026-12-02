"""Lab 6: structured output. The agent must return a FieldAdvice object, not free text."""

from typing import Literal

from langchain.agents import create_agent
from pydantic import BaseModel, Field

from common import make_model
from farm_tools import get_ndvi, get_rainfall


class FieldAdvice(BaseModel):
    """Advice for one field, in a fixed shape that a program can read."""

    field_id: str = Field(description="The field the advice is for, such as SL-PADDY-MINNERIYA")
    rain_mm_last_7_days: int = Field(description="Rain in the last 7 days, in millimetres")
    ndvi: float = Field(description="The field's NDVI, from 0 to 1")
    action: Literal["fertilise", "wait", "inspect"] = Field(description="What the farmer should do next")
    reason: str = Field(description="One sentence that explains the action")


agent = create_agent(
    make_model(),
    tools=[get_rainfall, get_ndvi],
    system_prompt="You advise Sri Lankan paddy farmers. Use the tools for every number.",
    response_format=FieldAdvice,
)

question = "My field SL-PADDY-MINNERIYA is in Polonnaruwa. Should I fertilise this week?"
result = agent.invoke({"messages": [{"role": "user", "content": question}]})

advice = result["structured_response"]  # a FieldAdvice object, already checked by Pydantic
print(advice)
print("Action only:", advice.action)
