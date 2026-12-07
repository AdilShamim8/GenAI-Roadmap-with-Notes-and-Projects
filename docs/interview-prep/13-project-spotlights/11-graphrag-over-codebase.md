# Project 11 Spotlight: GraphRAG Over a Codebase

> How to present project 11 in interviews. Source: [`projects/11-graphrag-over-codebase/`](../../../projects/11-graphrag-over-codebase/README.md) — 4 tests, repo -> tree-sitter chunker -> entity extraction -> graph -> community summaries -> query.

## The 30-second pitch

"Code Q&A with GraphRAG: tree-sitter chunks the repo respecting syntax boundaries, LLM extraction builds an entity graph (functions, classes, modules, and their relationships), community detection summarizes clusters, and queries route — local entity questions traverse the graph, 'how does X connect to Y' walks relationships, and 'what is this module's architecture' answers from community summaries. The routing decision is the point: vector RAG answers 'where is the login logic,' GraphRAG answers 'how do auth and billing interact' — a chunk contains neither answer, so no top-K retrieval can find it."

## Why this project signals well

GraphRAG is the most-misused technique in the current market — teams bolt it on for buzz. This project shows you know its actual *query fit* (relational and global questions), its cost structure (LLM passes over the whole corpus at index time), and when vector RAG is the right answer instead. The code domain proves you can chunk non-prose corpora (syntax-aware, not `\n\n`).

## The architecture you must be able to draw

Repo -> tree-sitter chunker (function/class boundaries, code blocks never split) -> entity + relationship extraction (per chunk) -> entity graph -> community detection (Leiden) -> community summaries -> query router: local (entity traversal) | relational (path walk) | global (community summaries). Be ready to explain why communities pre-compute the "global view" once at index time (`03-rag/06-graphrag.md`).

## The three hardest follow-ups

1. **"What does the index cost, and when does it re-run?"** — Entity extraction and community summarization are LLM passes over the entire corpus: real money and hours at 100K-chunk scale. Re-runs are triggered by material change (version tags, big merges), incremental where possible (per-chunk re-extraction for changed files, graph merge). The senior answer names the cost before the capability.
2. **"Why not just embed the code and vector-search it?"** — The question *shape* decides: 'where is the JWT validated' is a vector query; 'which modules depend on the auth middleware' is a traversal — the answer is distributed across the graph, not in any chunk. Misrouting either way produces known bad answers (vague summaries for local questions, cherry-picked chunks for global ones).
3. **"Your graph says function A calls B. Code changed. Now what?"** — Staleness: code entity graphs rot. The pipeline pins (commit hash, extraction version), tree-sitter re-parses changed files, and a drift check compares declared relationships against a fresh parse before serving. An entity graph that can't say *when it's from* is a liability, not an asset.

## Numbers to know cold

4 tests. Index-time extraction cost for a representative repo (say, this one: ~180 md/py files). The query router's three routes and one example question each. Community count at your test scale.

## The failure story to have ready

"Early chunking split functions mid-body — the graph had entity fragments and traversal answers quoted half-functions. tree-sitter boundary chunking fixed retrieval AND the graph: entities extract cleanly when the extraction prompt sees whole functions. Garbage graph, garbage traversal — the chunker is the foundation layer people skip."

## What NOT to say

- "GraphRAG is the upgrade from RAG" — it's a different tool for different question shapes; pitching it as an upgrade signals buzzword-driven design.
- "We extract entities with GPT-6" without knowing what it costs per re-index.
