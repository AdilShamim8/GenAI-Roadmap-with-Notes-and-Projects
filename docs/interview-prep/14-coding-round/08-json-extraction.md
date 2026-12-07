# Exercise 08: Robust JSON Extraction

> **Level:** BEG · **Time:** 20 min · Tests: defensive parsing — the code every LLM-backed service writes on day one.

## The problem

A model was supposed to return JSON but wrapped it in prose and code fences, or added a trailing comma. Extract the first balanced JSON object and parse it, tolerantly.

```python
import json

def extract_json(text: str) -> dict:
    """Return the first balanced JSON object in `text`.

    Finds the first '{', scans forward tracking string state and nesting
    depth, and cuts at the matching '}'. Raises ValueError if none found.
    """
    start = text.find("{")
    if start == -1:
        raise ValueError("no JSON object found")
    depth, in_str, escape = 0, False, False
    for i in range(start, len(text)):
        ch = text[i]
        if in_str:
            if escape:
                escape = False
            elif ch == "\\":
                escape = True
            elif ch == '"':
                in_str = False
            continue
        if ch == '"':
            in_str = True
        elif ch == "{":
            depth += 1
        elif ch == "}":
            depth -= 1
            if depth == 0:
                candidate = text[start:i + 1]
                try:
                    return json.loads(candidate)
                except json.JSONDecodeError as e:
                    raise ValueError(f"unparseable JSON: {e}") from e
    raise ValueError("unbalanced JSON object")

# --- self-test ---
FENCE = "`" * 3   # build fenced markdown without literal fences in this block
fenced = "Sure! Here it is:\n" + FENCE + "json\n" + '{"a": 1}' + "\n" + FENCE + "\nDone."
assert extract_json(fenced) == {"a": 1}
assert extract_json('prefix {"outer": {"inner": "has } brace"}} suffix') == {
    "outer": {"inner": "has } brace"}
}
assert extract_json('{"s": "escaped \\" quote and { brace"}')["s"].startswith("escaped")
try:
    extract_json("no json here")
    assert False
except ValueError:
    pass
try:
    extract_json('{"broken": }')
    assert False
except ValueError:
    pass
print("all asserts passed")
```

**Complexity:** O(n). The two traps: braces inside strings (`"has } brace"` — string-state tracking) and escapes (`\"` — the escape flag). A regex like `\{.*\}` fails both.

## What the interviewer is testing

1. Do you write the string-state machine, or reach for the regex that breaks on the first string containing a brace?
2. Do you prefer provider-side structured outputs over post-hoc extraction when available? (The best answer names both: constrain at the source, extract as fallback — `01-llm-calling/04-structured-outputs.md`.)

## The follow-up you'll get

"The model returns valid JSON but wrong types — id is a string sometimes, a number others. Now what?" → Parse into a schema (Pydantic) with coercion rules, not `json.loads` alone: validation is a separate concern from parsing, and the schema is your contract — reject or coerce explicitly, never silently.
