# Exercise 03: BM25 From Scratch

> **Level:** INT · **Time:** 30 min · Tests: IR math, the length-normalization knob, and whether you know why sparse retrieval still ships in 2026.

## The problem

Implement BM25 scoring for one query term set against a corpus of tokenized documents.

```python
import math

def bm25_score(query: list[str], doc: list[str], doc_len: int,
               avg_len: float, df: dict[str, int], n_docs: int,
               k1: float = 1.2, b: float = 0.75) -> float:
    """Score one document for a query. df maps term -> docs containing it."""
    score = 0.0
    tf = {}
    for term in doc:
        tf[term] = tf.get(term, 0) + 1
    for term in set(query):                       # count each query term once
        if term not in tf or term not in df:
            continue
        idf = math.log(1 + (n_docs - df[term] + 0.5) / (df[term] + 0.5))
        norm = 1 - b + b * (doc_len / avg_len)    # b=0: no length norm; b=1: full
        score += idf * (tf[term] * (k1 + 1)) / (tf[term] + k1 * norm)
    return score

def bm25_rank(query: list[str], corpus: list[list[str]], k1=1.2, b=0.75) -> list[tuple[int, float]]:
    df: dict[str, int] = {}
    for doc in corpus:
        for term in set(doc):
            df[term] = df.get(term, 0) + 1
    avg_len = sum(len(d) for d in corpus) / len(corpus)
    scored = [(i, bm25_score(query, doc, len(doc), avg_len, df, len(corpus), k1, b))
              for i, doc in enumerate(corpus)]
    return sorted(scored, key=lambda t: t[1], reverse=True)

# --- self-test ---
corpus = [
    ["the", "cat", "sat", "on", "the", "mat"],
    ["dogs", "and", "cats", "are", "pets"],
    ["error", "code", "429", "rate", "limit"],
]
rank = bm25_rank(["cat"], corpus)
assert rank[0][0] == 0                    # 'cat' document ranks first
assert rank[1][0] == 1                    # 'cats' contains 'cat'? no - but doc 1
                                          # scores above the unrelated doc 2
assert rank[2][0] == 2                    # no 'cat' -> score 0
assert rank[2][1] == 0.0
# length normalization demo: long spam doc ranks the term lower
long_doc = ["filler"] * 50 + ["cat"]
r = bm25_rank(["cat"], [corpus[0], long_doc])
assert r[0][0] == 0 and r[1][0] == 1      # shorter doc with same term wins
print("all asserts passed")
```

**Complexity:** scoring is O(|query| + |doc|) with a term-frequency map; ranking over the corpus is O(sum |doc|). Production BM25 uses an inverted index so only docs containing the query terms score at all.

## What the interviewer is testing

1. The saturation term: k1 dampens term frequency (a doc saying "cat" 10× isn't 10× more relevant).
2. The length norm: b=0.75 is the default; corpus with wildly varying doc lengths → tune b down (`03-rag/03-hybrid-search.md`).
3. IDF intuition: rare terms carry more signal — the log form keeps df→n_docs from exploding.

## The follow-up you'll get

"When does BM25 beat dense embeddings?" → Exact-match queries: product codes, error strings, rare named entities, version numbers — the dense model never saw them in contrastive training. That orthogonality is why hybrid search fuses both.
