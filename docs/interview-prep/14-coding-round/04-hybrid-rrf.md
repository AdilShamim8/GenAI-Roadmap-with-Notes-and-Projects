# Exercise 04: Hybrid Fusion with RRF

> **Level:** BEG · **Time:** 15 min · Tests: rank-based thinking; the classic "don't fuse scores, fuse ranks" lesson.

## The problem

Two retrievers return ranked lists with incomparable score scales. Fuse them with Reciprocal Rank Fusion.

```python
def rrf(rankings: list[list[int]], k: int = 60) -> list[tuple[int, float]]:
    """Fuse ranked doc-id lists. k=60 from the original TREC paper."""
    scores: dict[int, float] = {}
    for ranking in rankings:
        for rank, doc_id in enumerate(ranking, start=1):  # rank 1 = best
            scores[doc_id] = scores.get(doc_id, 0.0) + 1.0 / (k + rank)
    return sorted(scores.items(), key=lambda t: t[1], reverse=True)

# --- self-test ---
dense = [101, 102, 103]      # vector search ranking
sparse = [103, 104, 101]     # BM25 ranking
fused = rrf([dense, sparse])
top_ids = [doc for doc, _ in fused]
assert top_ids[0] == 101      # rank1 + rank3  -> 1/61 + 1/63
assert top_ids[1] == 103      # rank3 + rank1  -> same sum, tie broken by insertion
assert set(top_ids) == {101, 102, 103, 104}   # union recall
# the k question: small k sharpens head competition, big k flattens it
agree = rrf([[1, 2, 3], [1, 3, 2]], k=1)
assert agree[0][0] == 1       # rank-1 in BOTH lists wins under sharp k
print("all asserts passed")
```

**Complexity:** O(total results) scoring + O(u log u) sort over the union u. Why k=60: the reciprocal head flattens so rank-1 vs rank-2 differ by ~1/61 vs 1/62 — neither retriever dominates, strong signals from either side still win (`03-rag/03-hybrid-search.md`).

## What the interviewer is testing

1. Do you fuse **ranks, not scores** — score distributions are incomparable across retrievers, and z-score/min-max fusion is fragile?
2. Union behavior: a doc found by only one retriever still surfaces — that's the recall story of hybrid.

## The follow-up you'll get

"Why not learn the fusion weights?" → You can (weighted RRF, learned rankers), but weights drift with corpus and query mix, need a labeled set to tune, and plain RRF is within noise of tuned fusion on most benchmarks — robust default first, learn the weights when the eval says to.
