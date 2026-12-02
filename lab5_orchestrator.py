"""Lab 5: ask three questions and see which specialists the orchestrator picks for each."""

from common import make_model
from orchestrator import build_orchestrator, tools_called

orchestrator = build_orchestrator(make_model())

questions = [
    "How much rain fell in Polonnaruwa this week?",
    "How healthy is SL-PADDY-KALA-WEWA?",
    "Should I worry about SL-PADDY-MINNERIYA after the rain in Polonnaruwa?",
]
for question in questions:
    result = orchestrator.invoke({"messages": [{"role": "user", "content": question}]})
    print("Question:", question)
    print("Specialists called:", tools_called(result))
    print("Answer:", result["messages"][-1].text)
    print()
