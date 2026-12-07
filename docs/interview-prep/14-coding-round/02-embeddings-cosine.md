# Exercise 02: Embeddings — Cosine Similarity + Top-K

> **Level:** BEG · **Time:** 20 min · Tests: vector math fluency, the normalization trick, and avoiding the O(n) dot-product trap in loops.

## The problem

Implement cosine similarity and a top-k retrieval over a corpus of vectors. Then make it not-slow.

```python
import math

def cosine(a: list[float], b: list[float]) -> float:
    if len(a) != len(b):
        raise ValueError("dimension mismatch")
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a))
    nb = math.sqrt(sum(y * y for y in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)

def top_k(query: list[float], corpus: list[list[float]], k: int) -> list[tuple[int, float]]:
    scored = [(i, cosine(query, doc)) for i, doc in enumerate(corpus)]
    scored.sort(key=lambda t: t[1], reverse=True)
    return scored[:k]

# --- self-test ---
q = [1.0, 0.0]
docs = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0], [0.5, 0.0], [0.0, 0.0]]
res = top_k(q, docs, 3)
assert res[0] == (0, 1.0)          # exact match
assert res[1][0] == 3               # 0.5-scaled identical vector
assert abs(res[1][1] - 1.0) < 1e-9  # cosine is scale-invariant
assert res[2][0] == 2 and abs(res[2][1] - math.sqrt(0.5)) < 1e-9  # 45 degrees
print("all asserts passed")
```

**Complexity:** top_k is O(n·d) scoring + O(n log n) sort; partial selection (`heapq.nlargest`) makes it O(n·d + n log k). The scale-invariance assert is the vector-search insight: cosine doesn't see magnitude.

## What the interviewer is testing

1. Do you handle the zero vector (embedding models emit near-zero vectors for empty inputs)?
2. Do you know **why normalized vectors turn cosine into a plain dot product** — and that pre-normalizing the corpus once (at index time) removes the division from every query?

## The follow-up you'll get

"How would you speed this up beyond numpy?" → Pre-normalize at index time so query-time is pure matmul; then the real answer: approximate nearest-neighbor indexes (HNSW/IVF) trade recall for latency — brute force stays honest at small n, the ANN discussion is the senior part (`docs/decision-guides/choosing-a-vector-db.md`).
