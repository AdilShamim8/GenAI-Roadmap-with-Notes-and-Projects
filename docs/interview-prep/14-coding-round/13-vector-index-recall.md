# Exercise 13: Flat Vector Index + Recall@k

> **Level:** INT · **Time:** 30 min · Tests: the brute-force baseline every ANN index is measured against, and the recall@k metric you'll quote forever after.

## The problem

Implement a flat (brute-force) vector index with insert and search, plus `recall_at_k` — the fraction of true top-k a candidate ranking recovers. This is the *evaluation harness* for any ANN discussion.

```python
import math
import random

class FlatIndex:
    def __init__(self, dim: int) -> None:
        self.dim = dim
        self.ids: list[int] = []
        self.vecs: list[list[float]] = []

    def add(self, doc_id: int, vector: list[float]) -> None:
        if len(vector) != self.dim:
            raise ValueError("dimension mismatch")
        self.ids.append(doc_id)
        self.vecs.append(vector)

    def search(self, query: list[float], k: int) -> list[tuple[int, float]]:
        def dot(v): return sum(x * y for x, y in zip(query, v))
        scored = [(i, dot(v)) for i, v in zip(self.ids, self.vecs)]
        return sorted(scored, key=lambda t: t[1], reverse=True)[:k]

def recall_at_k(truth: list[int], candidate: list[int]) -> float:
    """Fraction of the true top-k present in the candidate top-k."""
    return len(set(truth) & set(candidate)) / len(truth)

# --- self-test ---
random.seed(42)
idx = FlatIndex(dim=3)
truth_ids = list(range(100))
for i in truth_ids:
    v = [random.random() for _ in range(3)]
    idx.add(i, v)
q = [random.random() for _ in range(3)]
truth = [i for i, _ in idx.search(q, 5)]
assert len(truth) == 5 and len(set(truth)) == 5

# the index matches itself: recall 1.0
assert recall_at_k(truth, [i for i, _ in idx.search(q, 5)]) == 1.0
# a degraded ranking recovers the right fraction
degraded = truth[:3] + [-1, -2]                 # 3 of 5 true hits
assert abs(recall_at_k(truth, degraded) - 0.6) < 1e-9
# duplicate hits must NOT inflate recall
dupes = truth[:2] + [truth[0], truth[1], -1]
assert abs(recall_at_k(truth, dupes) - 0.4) < 1e-9
print("all asserts passed")
```

**Complexity:** search is O(n·d + n log k). The recall-at-k set-intersection definition is the one that matters in ANN evaluation — a common interview bug is counting duplicates, which the `dupes` assert catches.

## What the interviewer is testing

1. Do you know recall@k against *brute force truth* is how ANN indexes are graded (HNSW/IVF trade recall for latency — "recall@10 = 0.95 at 1/100 the latency" is a real sentence you should be able to say)?
2. Dimension validation and dedupe-aware metrics — the small correctness details that betray experience.

## The follow-up you'll get

"When would you stop using the flat index?" → When n·d latency or memory crosses your SLO — around ~100K-1M vectors for pure-Python-scale thinking; then ANN (or a real vector DB, `docs/decision-guides/choosing-a-vector-db.md`). The strong answer keeps brute force as the *eval baseline* even after going ANN.
