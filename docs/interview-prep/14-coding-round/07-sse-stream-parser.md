# Exercise 07: SSE Stream Parser

> **Level:** INT · **Time:** 30 min · Tests: incremental parsing, state machines, and the exact code shape behind every streaming LLM client.

## The problem

Parse a Server-Sent Events byte stream that arrives in arbitrary chunks. Events are separated by blank lines; lines are `field: value`. Multi-line `data:` fields concatenate.

```python
class SSEParser:
    def __init__(self) -> None:
        self._buffer = ""
        self._event: dict[str, str] = {}

    def feed(self, chunk: str) -> list[dict[str, str]]:
        """Feed a chunk; return the list of complete events parsed from it."""
        self._buffer += chunk
        events: list[dict[str, str]] = []
        while "\n" in self._buffer:
            line, self._buffer = self._buffer.split("\n", 1)
            line = line.rstrip("\r")                     # CRLF tolerance
            if line == "":                               # blank line = event end
                if self._event:
                    events.append(self._event)
                    self._event = {}
                continue
            if line.startswith(":"):                     # comment/keepalive
                continue
            if ":" in line:
                field, value = line.split(":", 1)
                value = value[1:] if value.startswith(" ") else value
                if field == "data" and "data" in self._event:
                    self._event["data"] += "\n" + value  # multi-line data joins
                else:
                    self._event[field] = value
            else:
                self._event[line] = ""                   # bare field
        return events

# --- self-test ---
p = SSEParser()
# a single event split across three arbitrary chunks
events = []
events += p.feed("data: {\"tok")
events += p.feed("en\": \"hi\"}\n\n")
assert events == [{"data": '{"token": "hi"}'}]

p2 = SSEParser()
events = p2.feed("event: message\ndata: line1\ndata: line2\n\n: keepalive\ndata: next\n\n")
assert events == [
    {"event": "message", "data": "line1\nline2"},
    {"data": "next"},
]
# trailing partial line stays buffered, no phantom event
p3 = SSEParser()
assert p3.feed("data: incom") == []
assert p3.feed("plete\n\n") == [{"data": "incomplete"}]
print("all asserts passed")
```

**Complexity:** O(n) amortized; the buffer split-on-first-newline is the standard incremental idiom. The subtle requirements — CRLF, comments, multi-line data, no phantom events on partial lines — are all in real SSE specs and every provider's stream.

## What the interviewer is testing

1. State machine thinking: never assume chunks align with events.
2. Edge behavior: comments, bare fields, CRLF (proxies rewrite newlines), and the multi-line join rule.

## The follow-up you'll get

"How do you render tokens as they arrive if the JSON object streams across many data events?" → You need a tolerant/incremental JSON reader (feed partial strings into a stateful parser, or accumulate and extract balanced objects) — that's why providers stream either plain text deltas or line-delimited JSON, not one giant JSON. Say "ijson/SSE + tolerant JSON" and connect it to TTFT as the UX metric.
