# The AI Coding Round — 15 Exercises

> **Last verified:** 2026-12-07

GenAI coding rounds test the same fundamentals as backend rounds, plus a domain layer: tokenizers, embeddings math, retrieval, streaming, rate limits, and eval harnesses. The 15 exercises here are the ones that actually appear: every solution is complete and runnable (each file's code blocks pass their own asserts), with complexity notes and what the interviewer is actually testing.

## How to work through them

1. **Write the naive version first, then say its complexity out loud.** Most rounds are passed on the *second* version plus the ability to explain why the first was slow.
2. **Run before you claim.** Every solution here is self-testing — copy it, run it, break it, fix it. Reading solutions is not preparation the same way.
3. **The follow-ups matter more than the solution.** Each exercise lists the follow-up the interviewer asks next; the senior signal is answering the follow-up without being told the trick.

## The exercises

| # | Exercise | Tests |
|---|-----------|-------|
| 01 | [Tokenizer basics (BPE-style merge counting)](./01-tokenizer-basics.md) | Loops, dict manipulation |
| 02 | [Embeddings: cosine similarity + top-k](./02-embeddings-cosine.md) | Vector math, normalization |
| 03 | [BM25 from scratch](./03-bm25-from-scratch.md) | IR math, IDF intuition |
| 04 | [Hybrid fusion with RRF](./04-hybrid-rrf.md) | Rank-based fusion |
| 05 | [Structure-aware chunker](./05-chunker-structure.md) | String processing, recursion |
| 06 | [Token cost estimator with caching](./06-token-cost-estimator.md) | Arithmetic, cache economics |
| 07 | [SSE stream parser](./07-sse-stream-parser.md) | Incremental parsing, state machines |
| 08 | [Robust JSON extraction](./08-json-extraction.md) | Defensive parsing |
| 09 | [Rate limiter (token bucket)](./09-rate-limiter.md) | Concurrency fundamentals |
| 10 | [Prompt cache (LRU + TTL)](./10-cache-lru-ttl.md) | Cache design |
| 11 | [Injection guard with normalization](./11-injection-guard.md) | Unicode, security mindset |
| 12 | [Paired eval test (McNemar)](./12-paired-eval-mcnemar.md) | Statistics you can run |
| 13 | [Flat vector index + recall@k](./13-vector-index-recall.md) | ANN vs brute force |
| 14 | [Two-stage retrieval pipeline](./14-two-stage-retrieval.md) | Composition, benchmarking |
| 15 | [Batched async API calls](./15-batched-async-calls.md) | Async, backoff, partial failure |

## What interviewers calibrate on (beyond correctness)

- **Naming and structure** — a 20-line solution with clear names beats a 12-line clever one.
- **Edge cases offered unprompted** — empty input, unicode, duplicates, integer overflow of cost math.
- **Knowing when to stop** — "this is O(n·k) and fine at our scale; the ANN index is the upgrade when n > 1M" shows judgment better than implementing HNSW from memory.
