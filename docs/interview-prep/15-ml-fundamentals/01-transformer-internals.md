# Transformer Internals — The Whiteboard Version

> **Level:** INT → ADV · **Last verified:** 2026-12-07 · **Sources:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762), [GQA](https://arxiv.org/abs/2305.13245)

## The one formula, decoded

`Attention(Q, K, V) = softmax(QKᵀ / √dₖ) V`

- **QKᵀ** — every query dot-products with every key: an n×n matrix of "how much does token i care about token j." This is the O(n²) everyone quotes.
- **√dₖ** — dot products of d-dim vectors have variance ~d; without the scaling, softmax inputs are huge, gradients vanish. It's a *numerical stability* term, and saying so is the mid-level answer.
- **softmax** — rows become probability distributions: each token's attention over all tokens, summing to 1.
- **V-weighting** — each output token is a convex mix of value vectors, weighted by its attention row.

## Multi-head = parallel relational views

One head = one similarity geometry. h heads at d/h dimensions each = h different notions of relevance (syntax, coreference, position-adjacent) computed in parallel, concatenated, and mixed back. The GQA refinement: share K/V across groups of query heads — quality stays, the KV cache (per-layer, per-head, per-token) shrinks by the group factor. That's why serving engines love GQA models.

## Pre-norm residuals — the trainability trick

`x = x + Attn(LN(x)); x = x + FFN(LN(x))` — normalize *before* the sublayer. Post-norm (the original paper) trains deeper nets poorly; pre-norm keeps the residual path identity-clean, gradients flow through the sum, depth stops fighting you. Every frontier architecture is pre-norm. The FFN between attentions: two matmuls expanding to ~4×d and back (with an activation) — this is where most *parameters* live, and MoE replaces it with routed experts (`00-foundations/03-mixture-of-experts.md`).

## The interview version of "why transformers won"

Three properties, in order of importance: (1) **parallel over positions** — recurrence serializes; attention trains on the whole sequence at once, so GPUs saturate; (2) **path length is O(1)** — token 1 attends directly to token 9000, no 9000-step gradient path; (3) **scale-friendly** — no inductive bias that stops working at scale. Recurrence's *sequential* property is precisely what made it trainable-but-slow; attention removed the last sequential bottleneck in training (decode stays sequential — that's the KV-cache story).

## What gets you the senior nod

Connecting internals to serving: QKᵀ n² is *prefill* compute; decode is one row at a time using cached K/V — so TTFT scales with input length, TPS doesn't, and every latency budget in [`08-production/02-latency-slos.md`](../../../08-production/02-latency-slos.md) falls out of this one split. The math isn't trivia; it's the API's physics.
