# Exercise 14: Two-Stage Retrieval Pipeline

> **Level:** INT · **Time:** 30 min · Tests: composition — can you assemble the previous primitives (rank, fuse, re-rank) into the architecture every production RAG system ships?

## The problem

Implement two-stage retrieval: cheap high-recall stage-1 (top-K candidates from two retrievers, RRF-fused), then a more precise stage-2 re-ranker that keeps the top-N.

```python
def stage_one(retriever_a: list[int], retriever_b: list[int], k: int = 50) -> list[int]:
    """RRF-fuse two ranked lists, return k candidate doc ids."""
    scores: dict[int, float] = {}
    for ranking in (retriever_a, retriever_b):
        for rank, doc in enumerate(ranking, start=1):
            scores[doc] = scores.get(doc, 0.0) + 1.0 / (60 + rank)
    ranked = sorted(scores.items(), key=lambda t: t[1], reverse=True)
    return [doc for doc, _ in ranked[:k]]

def stage_two(candidates: list[int], scores: dict[int, float], n: int = 5) -> list[int]:
    """Re-rank candidates by a stronger signal (cross-encoder, feature blend)."""
    return sorted(candidates, key=lambda d: scores[d], reverse=True)[:n]

def two_stage(a: list[int], b: list[int], rerank_scores: dict[int, float],
              k: int = 50, n: int = 5) -> list[int]:
    return stage_two(stage_one(a, b, k), rerank_scores, n)

# --- self-test ---
# 100 docs; retriever A is decent, retriever B is weak-but-complementary
docs = list(range(100))
gold = docs[:5]                        # the five relevant docs
a = gold[:2] + docs[10:60]             # A finds 2 of 5 gold
b = gold[2:] + docs[60:100]            # B finds the other 3
# re-ranker scores gold docs highest (the expensive-but-smart signal)
rerank = {d: (10.0 if d in gold else 1.0) for d in docs}
final = two_stage(a, b, rerank, k=50, n=5)
assert set(final) == set(gold)          # union recall in stage 1, precision in 2
# k too small truncates recall and nothing downstream recovers it
final_small = two_stage(a, b, rerank, k=10, n=5)
assert len(final_small) == 5
# n larger than useful: bigger context, same quality ceiling
assert len(two_stage(a, b, rerank, k=50, n=8)) == 8
print("all asserts passed")
```

**Complexity:** stage-1 O(R·L + u log u) over R retrievers; stage-2 O(K log K) plus the cost of *whatever computes the stronger signal* — that cost is the entire design decision (a cross-encoder at ~20-50ms per pair × 50 candidates is real latency; an LLM-rerank at ~$0.001-0.005/call is real money).

## What the interviewer is testing

1. The recall/precision division: stage-1 is cheap-over-many, stage-2 is smart-over-few, and the ceiling is set at stage 1 (`03-rag/04-reranking.md`).
2. The k/n geometry: k too small starves stage 2; n too large burns context for the last 1%.

## The follow-up you'll get

"How do you set k and n?" — Measurement, not defaults: sweep k against recall@N-of-reranked on a labeled set; the curve flattens (recall@50 ≈ recall@100 on most corpora), and the elbow is your k. N follows from how much context the generator uses well — more than ~10 rarely helps long-context-weak models.
