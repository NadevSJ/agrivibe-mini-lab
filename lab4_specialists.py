"""Lab 4: try each specialist tool on its own, before any orchestrator uses them."""

from common import make_model
from specialists import build_crop_agent, build_weather_agent, make_specialist_tools

model = make_model()
ask_weather_agent, ask_crop_agent = make_specialist_tools(build_weather_agent(model), build_crop_agent(model))

print("Weather Agent says:", ask_weather_agent.invoke({"task": "Rain in Ampara this week"}))
print("Crop Health Agent says:", ask_crop_agent.invoke({"task": "How healthy is SL-PADDY-MINNERIYA?"}))
