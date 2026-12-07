# Exercise 05: Structure-Aware Chunker

> **Level:** INT · **Time:** 30 min · Tests: recursion, state machines, and the production instinct that code and tables are never split.

## The problem

Split a markdown document into chunks of at most `max_chars`, but never split a fenced code block or a table; prefer splitting on structural boundaries (headings, paragraphs) over mid-sentence.

```python
FENCE = "`" * 3  # avoid literal fences inside this code block

def split_structured(text: str, max_chars: int = 500) -> list[str]:
    # Pass 1: atomic units — headings, fenced blocks, tables, paragraphs.
    units, buf, in_fence = [], [], False
    for line in text.splitlines(keepends=True):
        if line.lstrip().startswith(FENCE):
            in_fence = not in_fence
            buf.append(line)
            if not in_fence:                 # fence closed -> flush atomic
                units.append("".join(buf)); buf = []
            continue
        if not in_fence and line.lstrip().startswith("|"):   # table row
            buf.append(line)
            continue
        if buf and buf[-1].lstrip().startswith("|") and not line.lstrip().startswith("|"):
            units.append("".join(buf)); buf = []              # table ended
        buf.append(line)
        if not in_fence and not line.strip():                 # blank line ends unit
            units.append("".join(buf)); buf = []
    if buf:
        units.append("".join(buf))
    # Pass 2: greedily pack atomic units into chunks <= max_chars.
    chunks: list[str] = []
    for unit in units:
        if len(unit) > max_chars:            # never split atomic content
            unit = unit.rstrip()[:max_chars] + "\n[TRUNCATED]"
        if chunks and len(chunks[-1]) + len(unit) <= max_chars:
            chunks[-1] += unit
        else:
            chunks.append(unit)
    return [c for c in (ch.strip() for ch in chunks) if c]

# --- self-test ---
doc_lines = ["# Title", "", "Intro paragraph with some words.", "",
            FENCE + "python",
            "def f():",
            "    return 1",
            FENCE,
            "", "| a | b |", "|---|---|", "| 1 | 2 |", "", "Closing paragraph."]
doc = "\n".join(doc_lines) + "\n"
chunks = split_structured(doc, max_chars=60)
joined = "\n".join(chunks)
assert "def f():" in joined and "return 1" in joined   # code intact
assert any("| a | b |" in c and "| 1 | 2 |" in c for c in chunks)  # table intact
assert all(len(c) <= 60 + len("\n[TRUNCATED]") for c in chunks)
assert len(chunks) >= 3      # boundaries respected, not one giant chunk
print("all asserts passed")
```

**Complexity:** O(n) two passes. The truncation branch is the honest production caveat: an atomic unit larger than the budget is either truncated (lossy) or carried oversized — the chunker shouldn't decide silently; the real one logs it.

## What the interviewer is testing

1. The fence toggle and the table-starts/ends state — most bugs are state-machine bugs.
2. Priority of invariants: never-split-atomic beats never-exceed-size.

## The follow-up you'll get

"How would you add parent-expansion (small-to-big)?" → Store both levels: embed the small chunks, but keep a `parent_id` pointer to the section-level unit, and return parents at query time — dedup children that share a parent or you'll burn context on duplicates (`03-rag/01-chunking-strategies.md`).
