# Project 10 Spotlight: Agent With Episodic Memory

> How to present project 10 in interviews. Source: [`projects/10-agent-with-episodic-memory/`](../../../projects/10-agent-with-episodic-memory/README.md) — 4 tests, conversation -> memory writer (extract facts) -> vector store -> per-turn retrieval.

## The 30-second pitch

"An agent that remembers across conversations: an extraction-based memory writer pulls *durable facts* from each turn (preferences, decisions, stable attributes — not transcript), embeds them into a vector store, and each new turn retrieves the relevant few and injects them as context. The two design decisions that matter: write-time extraction with dedupe — raw transcript storage is a write-everything-remember-nothing design — and read-time *relevance*, not recency: memories surface because they match the turn, not because they're recent."

## Why this project signals well

Memory is the topic where most candidates reach for buzzwords ("we'll add a memory layer") and this project shows the actual mechanics: what gets written, what gets retrieved, and — the senior part — the failure modes (stale memories, contradiction handling, memory poisoning) with answers for each.

## The architecture you must be able to draw

Conversation turn -> memory writer (LLM extracts new/updated facts vs. existing memory list) -> embed + store (text, timestamp, source) in vector index -> next turn: embed current query -> top-k recall (k=3) -> inject as context block. Be ready to explain extraction-vs-transcript: an extraction pass with dedupe against existing facts, so the store stays small and *high-signal* (`05-agents/06-agent-memory-patterns.md`).

## The three hardest follow-ups

1. **"The user says they're vegetarian in March, and in October orders the chicken sandwich. What does your memory system do?"** — Contradiction handling: the write path must support *updates* keyed to facts, not appends — the October turn should supersede, and the recall step should surface the superseded fact's history if the task needs it. The naive design (append-only store) retrieves both and the model guesses. Say "supersede with timestamped history" and you've separated yourself from the pack.
2. **"How do you stop a poisoned memory from persisting forever?"** — Memory poisoning is a real attack: injected content in one turn becomes durable context in all future turns. Mitigations: provenance on every memory (source turn), write-time filtering (same injection detection as inputs), a decay/verification pass, and an easy per-user memory wipe. Treat the memory store as untrusted input *at read time* too.
3. **"Why vector recall instead of a database query with keys?"** — Memory is fuzzy by nature: 'I prefer email over calls' should surface for 'how should I send you the report?' — no key matches that. Structured memory is right when attributes are known ahead of time; episodic memory handles open-ended relevance. Hybrid (typed attributes + episodic store) is the production answer.

## Numbers to know cold

4 tests. Recall k (3) and the latency budget it must fit. Extraction call cost per turn (it's an extra LLM call — say what tier and why a cheap model suffices). Store growth rate per active user.

## The failure story to have ready

"Transcript memory worked better in demos and worse in production: the store grew unboundedly, retrieval surfaced stale grievances ('user prefers X' from a context that had changed), and users hated it. Extraction with dedupe + supersede cut the store ~20× and made recall trustworthy — the fix was writing *less*."

## What NOT to say

- "We store everything and let the model figure it out" — that's a context-budget leak and a poisoning vector.
- "Memories make the agent personalized" as the win — the win is *relevant* memory; irrelevant memory is noise at best.
