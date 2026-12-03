"""Lab 12: Case 2 in miniature. Each specialist gets a time limit; any that fail or time out go in a missing list."""

import asyncio
import time

TIME_LIMIT_S = 2


async def weather_specialist():
    await asyncio.sleep(0.5)  # answers quickly
    return "42 mm of rain in the last 7 days."


async def farm_context_specialist():
    await asyncio.sleep(5)  # far too slow, like FieldSat's SL-PADDY-SLOW field
    return "NDVI 0.56."


async def knowledge_specialist():
    raise ConnectionError("the server is not answering")  # broken, like a stopped container


async def ask(name, specialist, findings, missing, time_limit_s=TIME_LIMIT_S):
    """Runs one specialist with a time limit: its answer goes in findings, or its name goes in missing."""
    try:
        findings[name] = await asyncio.wait_for(specialist(), timeout=time_limit_s)
    except TimeoutError:
        findings[name] = f"timed out after {time_limit_s} s"
        missing.append(name)
    except Exception as error:  # noqa: BLE001 - one broken specialist must never stop the others
        findings[name] = f"failed: {error}"
        missing.append(name)


async def run_all(time_limit_s=TIME_LIMIT_S):
    """Asks all three specialists at once, so the slowest one costs at most the time limit."""
    findings, missing = {}, []
    await asyncio.gather(
        ask("weather", weather_specialist, findings, missing, time_limit_s),
        ask("farm_context", farm_context_specialist, findings, missing, time_limit_s),
        ask("knowledge", knowledge_specialist, findings, missing, time_limit_s),
    )
    return findings, sorted(missing)


if __name__ == "__main__":
    start = time.perf_counter()
    findings, missing = asyncio.run(run_all())
    print("Findings:", findings)
    print("Missing:", missing)
    print(f"Took {time.perf_counter() - start:.1f} s, not 5 s: the slow specialist was cut off.")
