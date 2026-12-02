"""Lab 2: a tool the model can ask to run. The model asks; our code runs it and sends the result back."""

from langchain.messages import HumanMessage, ToolMessage

from common import make_model
from farm_tools import get_rainfall

model = make_model().bind_tools([get_rainfall])  # tell the model this tool exists
messages = [HumanMessage("How much rain fell in Polonnaruwa this week?")]

first = model.invoke(messages)
print("1. The model asks for:", first.tool_calls)
messages.append(first)

for call in first.tool_calls:
    result = get_rainfall.invoke(call["args"])  # our code runs the tool, never the model
    print("2. Our code ran the tool and got:", result)
    messages.append(ToolMessage(result, tool_call_id=call["id"]))

final = model.invoke(messages)
print("3. The model's final answer:", final.text)
