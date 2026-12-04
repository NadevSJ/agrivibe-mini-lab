# AgriVibe mini-lab

Practice labs for my STEM Link AI Engineer 3.0 final project, AgriVibe: a multi-agent assistant for Sri Lankan paddy farmers. Each lab builds one core idea in a few lines, with made-up practice data.

## Run it

1. Install [uv](https://docs.astral.sh/uv/).
2. Create a `.env` file with `OPENAI_API_KEY=` and your own key. Git ignores it.
3. `uv sync`
4. Run a lab, for example `uv run python lab1_llm_call.py`
5. Run the tests (no key needed): `uv run pytest`

## The labs

| Lab | Files                                                        | The idea                                                             |
| --- | ------------------------------------------------------------ | -------------------------------------------------------------------- |
| 1   | `common.py`, `lab1_llm_call.py`                              | One LLM call                                                         |
| 2   | `farm_tools.py`, `lab2_tool.py`                              | A tool the model asks for; my code runs it                           |
| 3   | `lab3_agent.py`                                              | An agent with `create_agent`: the loop of model and tools            |
| 4   | `specialists.py`, `lab4_specialists.py`                      | Two specialist agents wrapped as tools                               |
| 5   | `orchestrator.py`, `lab5_orchestrator.py`                    | An orchestrator that picks the right specialist                      |
| 6   | `lab6_structured.py`                                         | Structured output with a Pydantic model                              |
| 7   | `lab7_api.py`                                                | `POST /chat` with FastAPI                                            |
| 8   | `tests/test_lab8_agent.py`                                   | Tests with a scripted fake model, no OpenAI call                     |
| 9   | `market_server.py`                                           | My own MCP server with two tools (Case 1 in miniature)               |
| 10  | `lab10_mcp_agent.py`                                         | An agent that loads those tools over MCP                             |
| 11  | `lab11_gradio.py`                                            | A Gradio chat page over my `/chat` API                               |
| 12  | `lab12_time_limit.py`, `tests/test_lab12_time_limit.py`      | A time limit per specialist and a missing list (Case 2 in miniature) |
| 13  | `tool_cache.py`, `lab13_cache.py`, `tests/test_lab13_cache.py` | A tool cache that never stores a failure (Case 2 in miniature)       |

> **Two-terminal labs:**
> - **Labs 9 & 10 (MCP):** Run `uv run python market_server.py` in Terminal 1 (`http://127.0.0.1:8002/mcp`), then run `uv run python lab10_mcp_agent.py` in Terminal 2.
> - **Labs 7 & 11 (Gradio UI):** Run `uv run uvicorn lab7_api:app --port 8000` in Terminal 1, then run `uv run python lab11_gradio.py` in Terminal 2 (`http://127.0.0.1:7860`).

## What I learned (Day 1)

- **Multi-agent architecture & project scope:** AgriVibe solves real agricultural advisory problems for Sri Lankan paddy farmers by dividing responsibilities across focused specialists (Weather, Farm Context, Knowledge, and Advisory) coordinated by a central orchestrator rather than relying on a single monolithic prompt.
- **Reproducible Python environments with `uv`:** Using `uv init`, `uv add`, and `uv run` locks exact Python (`3.12`) and dependency versions inside an isolated `.venv` (`pyproject.toml` and `uv.lock`), keeping setups fast and consistent across machines.
- **Git hygiene & secret protection:** Keeping API keys strictly inside `.env`, verifying `.gitignore` rules with `git check-ignore -v .env`, and inspecting `git status` before every commit ensures secrets never leak to public GitHub repositories while maintaining a clean, atomic commit history.

## What I learned (Day 2)

- **One LLM call:** Calling `model.invoke()` sends a prompt to the model and returns a response object containing both the generated text (`reply.text`) and token usage metadata (`reply.usage_metadata`), using only the model's general training knowledge unless external tools are connected.
- **Tool calling:** The LLM decides _which_ tool to call and _what arguments_ to pass based on the tool's docstring and type hints, but the model never executes code itself—my Python application runs the local `@tool` function and passes the result back in a `ToolMessage`.
- **The agent loop:** `create_agent` automates the reasoning loop: it sends the conversation to the model, executes any requested tools (including multiple tools in parallel), feeds the tool outputs back to the model, and repeats until the model responds with a final answer that contains no further tool calls.
- **Specialists as tools:** Wrapping a dedicated specialist agent (with its own system prompt and narrow toolset) inside a `@tool` function allows an orchestrator agent to delegate domain-specific sub-tasks cleanly using LangChain's subagents pattern.
- **Structured output:** Passing a Pydantic `BaseModel` via `response_format` forces the agent to return validated, typed data (enforcing field types, numeric values, and `Literal` choices) so downstream code can safely read attributes like `advice.action` instead of parsing unpredictable free text.
- **FastAPI:** Defining `ChatRequest` and `ChatResponse` Pydantic models automatically validates incoming JSON payloads (rejecting invalid inputs like empty strings with HTTP `422` before any LLM call or API cost occurs), serializes responses, and generates interactive OpenAPI documentation at `/docs`.
- **Testing with a fake model:** Replacing the real LLM with a `ScriptedChatModel` via `app.dependency_overrides` makes `pytest` suites deterministic, instantaneous, free of API charges, and runnable completely offline while still verifying the full orchestrator and HTTP endpoint logic.

## What I learned (Day 3)

- **MCP:** A `FastMCP` server exposes tools over a standard HTTP protocol (`/mcp`), and the client agent opens a session and calls `list_tools` to discover each tool's name, docstring, and arguments dynamically from the server rather than hardcoding them in my code.
- **Gradio:** The Gradio chat page is purely a client that sends each message as JSON to my `/chat` API over HTTP using `httpx`, displaying the final answer and which specialists were used just as AgriVibe's frontend communicates with its backend.
- **Time limits:** Running each specialist concurrently inside `asyncio.wait_for` stops any slow specialist at the deadline and records its name in `missing` while keeping the fast specialists' answers, so the farmer waits at most the time limit rather than stalling on the slowest tool.
- **The missing list:** Explicitly reporting what data is missing keeps the advisory honest and safe—a guessed rainfall figure or NDVI value could trigger a costly farming decision, whereas stating what is unavailable never misleads the farmer.
- **The tool cache:** `ToolCache` never stores a raised exception so the next call retries the server immediately, because caching an error would repeat the exact same failure for every incoming question until the TTL entry expired.