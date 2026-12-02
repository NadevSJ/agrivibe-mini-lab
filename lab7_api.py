"""Lab 7: the orchestrator behind a web API. POST /chat takes a message and returns the answer."""

from functools import lru_cache
from typing import Annotated, Any

from fastapi import Depends, FastAPI
from pydantic import BaseModel, Field

from common import make_model
from orchestrator import build_orchestrator, tools_called

app = FastAPI(title="AgriVibe mini-lab")


class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=2000)


class ChatResponse(BaseModel):
    answer: str
    tools_called: list[str]


@lru_cache
def get_orchestrator():
    """Builds the orchestrator once, on the first request. Tests swap this for a fake."""
    return build_orchestrator(make_model())


@app.post("/chat")
def chat(request: ChatRequest, orchestrator: Annotated[Any, Depends(get_orchestrator)]) -> ChatResponse:
    """Runs one question through the orchestrator."""
    result = orchestrator.invoke({"messages": [{"role": "user", "content": request.message}]})
    return ChatResponse(answer=result["messages"][-1].text, tools_called=tools_called(result))
