"""Lab 13: Case 2 in miniature. A cache for read-only tool results that never stores a failure."""

import time


class ToolCache:
    """Remembers each result by tool name and inputs for ttl_s seconds."""

    def __init__(self, ttl_s, clock=time.monotonic):
        self.ttl_s = ttl_s
        self.clock = clock  # tests pass a fake clock, so they never have to wait
        self.entries = {}  # key -> (time stored, result)

    def call(self, tool_name, tool, **inputs):
        """Returns a fresh stored result if there is one; otherwise calls the tool and stores what it returns."""
        key = (tool_name, tuple(sorted(inputs.items())))
        if key in self.entries:
            stored_at, result = self.entries[key]
            if self.clock() - stored_at < self.ttl_s:
                return result  # a fresh hit: the tool is not called at all
        result = tool(**inputs)  # if the tool raises, we never reach the next line, so a failure is never stored
        self.entries[key] = (self.clock(), result)
        return result
