# Project 02 Spotlight: Hybrid RAG Over a Notion Workspace

> How to present project 02 in interviews. Source: [`projects/02-hybrid-rag-over-notion/`](../../../projects/02-hybrid-rag-over-notion/README.md) — 15 tests, stack: pgvector, BGE-M3, BGE Reranker, FastAPI, ragas.

## The 30-second pitch

"I built RAG over a real Notion workspace — real messy documents, not a clean dataset. Hybrid retrieval: BGE-M3 gives dense and sparse signals from one embed pass, pgvector plus BM25, RRF fusion, BGE reranker on top, citations rendered back to the source page. The part that made it production-shaped: ragas metrics over a golden set so every retrieval change is measured, not felt. 15 tests, retrieval-only mode for CI."

## Why this project signals well

It's the project every interviewer has seen — so the bar is *which version* you built. The naive version (embed chunks, cosine, top-5, done) is a red flag at senior level. The hybrid + fusion + rerank + citations + eval version shows you know why the naive version fails: exact-match queries miss on vectors, paraphrase misses on keywords, and precision dies without reranking.

## The architecture you must be able to draw

Notion API -> chunker -> BGE-M3 embedder (dense + sparse) -> pgvector index + BM25 -> query -> hybrid search with RRF (k=60) -> BGE reranker (top-50 -> top-5) -> LLM answer with citations. Be ready to defend each hop: why RRF over score fusion (rank-based, robust to score-scale differences), why the reranker sees 50 not 500 (latency and diminishing returns).

## The three hardest follow-ups

1. **"Your recall is 85%. What's the first thing you fix?"** — Diagnose before fixing: which retriever's error set do the misses belong to? Exact-match misses (page names, tags) mean sparse is missing or absent; paraphrase misses mean dense. Pull the missed gold chunks, bucket them, and the fix names itself. Saying "I'd tune chunk size" without this diagnosis is the junior answer.
2. **"Why BGE-M3 instead of OpenAI embeddings?"** — One embed pass yields dense + sparse + colbert signals, self-hosted means no per-token cost at index time and no re-embedding on pricing changes; the trade is operating the model and accepting a small quality delta on pure English — which the bake-off measured (`03-rag/02-embedding-model-selection.md`).
3. **"Notion pages change constantly. How does the index stay fresh?"** — Incremental sync with page-version watermarking, re-chunk on structural change only, delete handling (tombstones, not hard deletes). The honest extra: re-embedding is the expensive part; a change-frequency-aware queue batches it.

## Numbers to know cold

15 tests. The fusion constant (k=60) and *why* (gentle head flattening). Rerank window (50 -> 5). The ragas triad scores on your golden set — and what pattern the numbers made (low context recall + high faithfulness = retrieval problem, per `07-evals/04-deepeval-ragas.md`).

## The failure story to have ready

"Tables broke everything: chunks that split a table returned the header row alone, retrieval matched them fine, and answers cited a header as if it were a fact. The fix was chunker-level — tables never split, header row duplicated into every chunk — and it moved answer-correctness more than any retrieval tuning I did before or since."

## What NOT to say

- "I used pgvector, so it scales" — say what the scaling limit actually is (brute-force scan vs. HNSW, recall/latency trade).
- "Vector search is better than keyword search" — the whole point of your hybrid is that both fail orthogonally.
