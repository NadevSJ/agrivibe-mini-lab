"""Lab 12's tests: the slow and the broken specialist end up in missing, and the wait stays short."""

import asyncio
import time

from lab12_time_limit import run_all


def test_slow_and_broken_specialists_are_missing():
    findings, missing = asyncio.run(run_all(time_limit_s=1))
    assert missing == ["farm_context", "knowledge"]
    assert findings["weather"] == "42 mm of rain in the last 7 days."
    assert findings["farm_context"] == "timed out after 1 s"


def test_the_wait_is_capped_by_the_time_limit():
    start = time.perf_counter()
    asyncio.run(run_all(time_limit_s=1))
    assert time.perf_counter() - start < 3  # the slow specialist needs 5 s, but we stop it after 1 s
