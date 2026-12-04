"""Lab 13: watch the cache work. The weather tool counts how often it really runs."""

from tool_cache import ToolCache

calls = []


def get_weather(field_id):
    """A pretend weather tool. Every real run is counted."""
    calls.append(field_id)
    return f"{field_id}: 42 mm of rain in the last 7 days."


cache = ToolCache(ttl_s=600)
print(cache.call("get_weather", get_weather, field_id="SL-PADDY-MINNERIYA"))
print(cache.call("get_weather", get_weather, field_id="SL-PADDY-MINNERIYA"))  # the same question again
print(cache.call("get_weather", get_weather, field_id="SL-PADDY-KALA-WEWA"))  # a different field
print("The tool really ran", len(calls), "times for 3 questions:", calls)
