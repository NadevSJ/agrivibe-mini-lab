"""Lab 8: test the orchestrator and /chat with no OpenAI call. A scripted fake model plays the LLM."""

import pytest
from fastapi.testclient import TestClient
from langchain_core.language_models import BaseChatModel
from langchain_core.messages import AIMessage
from langchain_core.outputs import ChatGeneration, ChatResult

from lab7_api import app, get_orchestrator
from orchestrator import build_orchestrator, tools_called


class ScriptedChatModel(BaseChatModel):
    """Replies with a fixed list of messages, one per call. The real AgriVibe tests use the same idea."""

    replies: list[AIMessage]
    calls: int = 0

    @property
    def _llm_type(self) -> str:
        return "scripted"

    def bind_tools(self, tools, **kwargs):
        return self

    def _generate(self, messages, stop=None, run_manager=None, **kwargs):
        reply = self.replies[self.calls]
        self.calls += 1
        return ChatResult(generations=[ChatGeneration(message=reply)])


def ask_for(tool_name, args, call_id):
    """A model reply that asks for one tool."""
    return AIMessage(content="", tool_calls=[{"name": tool_name, "args": args, "id": call_id}])


def rain_script():
    """Four replies: the orchestrator asks the Weather Agent, which asks for the rain tool, then both answer."""
    return ScriptedChatModel(
        replies=[
            ask_for("ask_weather_agent", {"task": "Rain in Polonnaruwa this week"}, "call_1"),
            ask_for("get_rainfall", {"district": "Polonnaruwa"}, "call_2"),
            AIMessage(content="Polonnaruwa had 42 mm of rain in the last 7 days."),
            AIMessage(content="Polonnaruwa had 42 mm of rain this week, so the soil is wet."),
        ]
    )


def test_orchestrator_asks_the_weather_agent():
    model = rain_script()
    result = build_orchestrator(model).invoke({"messages": [{"role": "user", "content": "Rain in Polonnaruwa?"}]})
    assert tools_called(result) == ["ask_weather_agent"]
    assert "42 mm" in result["messages"][-1].text # change the value 42 to 99 to check the test accuracy and clearly occurs an error , change it back to 42 after testing
    assert model.calls == 4  # every scripted reply was used: the loop ran exactly as planned


@pytest.fixture
def client():
    """A test client whose /chat uses the scripted model, so no real model is ever built."""
    app.dependency_overrides[get_orchestrator] = lambda: build_orchestrator(rain_script())
    yield TestClient(app)
    app.dependency_overrides.clear()


def test_chat_endpoint_returns_the_answer_and_the_tools(client):
    response = client.post("/chat", json={"message": "Rain in Polonnaruwa?"})
    assert response.status_code == 200
    assert response.json()["tools_called"] == ["ask_weather_agent"]
    assert "42 mm" in response.json()["answer"]


def test_empty_message_is_rejected(client):
    response = client.post("/chat", json={"message": ""})
    assert response.status_code == 422  # Pydantic refused it before any agent ran
