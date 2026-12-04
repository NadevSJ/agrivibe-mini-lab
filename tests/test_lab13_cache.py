"""Lab 13's tests: the same four checks Case 2 asks for, on a counting tool with a fake clock."""

import pytest

from tool_cache import ToolCache


class FakeClock:
    """A clock the test moves by hand, so no test ever has to wait."""

    def __init__(self):
        self.now = 0.0

    def __call__(self):
        return self.now


def counting_tool(calls, fail=False):
    def tool(field_id):
        calls.append(field_id)
        if fail:
            raise ConnectionError("FieldSat is down")
        return f"weather for {field_id}"

    return tool


def test_the_same_question_twice_calls_the_tool_once():
    calls, cache = [], ToolCache(ttl_s=600, clock=FakeClock())
    tool = counting_tool(calls)
    cache.call("get_weather", tool, field_id="SL-PADDY-MINNERIYA")
    cache.call("get_weather", tool, field_id="SL-PADDY-MINNERIYA")
    assert len(calls) == 1


def test_a_different_field_is_not_served_from_the_cache():
    calls, cache = [], ToolCache(ttl_s=600, clock=FakeClock())
    tool = counting_tool(calls)
    cache.call("get_weather", tool, field_id="SL-PADDY-MINNERIYA")
    cache.call("get_weather", tool, field_id="SL-PADDY-KALA-WEWA")
    assert len(calls) == 2


def test_a_failure_is_never_stored():
    calls, cache = [], ToolCache(ttl_s=600, clock=FakeClock())
    broken = counting_tool(calls, fail=True)
    for _ in range(2):
        with pytest.raises(ConnectionError):
            cache.call("get_weather", broken, field_id="SL-PADDY-MINNERIYA")
    assert len(calls) == 2  # the second call tried again instead of reusing the failure


def test_an_old_entry_is_fetched_again():
    calls, clock = [], FakeClock()
    cache = ToolCache(ttl_s=600, clock=clock)
    tool = counting_tool(calls)
    cache.call("get_weather", tool, field_id="SL-PADDY-MINNERIYA")
    clock.now += 601  # just over ten minutes later
    cache.call("get_weather", tool, field_id="SL-PADDY-MINNERIYA")
    assert len(calls) == 2
