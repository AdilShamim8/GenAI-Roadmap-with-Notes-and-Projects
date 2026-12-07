# ML Fundamentals for AI Engineers — Transformer Internals

> **Level:** INT → ADV · **Last verified:** 2026-12-07 · **Sources:** [Attention Is All You Need](https://arxiv.org/abs/1706.03762), [The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/)

The interview math AI engineers actually get asked. Each file here is a deep-dive on one mechanism — the goal is the version you can *derive on a whiteboard*, not the one you can recite.

## What interviews probe on transformers

1. **Attention math.** `softmax(QKᵀ/√dₖ)V` — every symbol has a job: QKᵀ is similarity scores, √dₖ prevents softmax saturation (dot products scale with dimension), softmax turns scores into weights that sum to 1, V-weighting mixes values. Multi-head = running h attention "views" in parallel, each in d/h dims — diversity of relational patterns, not more capacity per head.
2. **Position information.** Vanilla attention is permutation-invariant — without positional encoding it's a bag of tokens. Modern families differ (learned absolute vs. RoPE rotations), and RoPE's win is *relative* distance in the rotation with clean extrapolation behavior — the thing long-context methods exploit.
3. **The blocks around attention.** Pre-norm residual blocks (LN before attention/FFN — trains deeper without gradient blowup), the FFN's 4× expansion (where most parameters live), and why GQA groups query heads to shrink the KV cache without killing quality.

## The whiteboard derivation they ask for

"Derive the cost of attention for sequence length n." → QKᵀ is n×n×d — quadratic in sequence length, the origin of the context-window story: attention compute grows with the square, KV-cache *memory* grows linearly per token per layer per head, and every context-engineering topic in [`02-context-engineering/`](../../../02-context-engineering/01-context-budgeting.md) exists because of these two curves. Connect the math to the product budget and you've passed the question.

## Study order

1. [`01-transformer-internals.md`](./01-transformer-internals.md) — attention, heads, pre-norm, FFN
2. [`02-kv-cache-and-prefill.md`](./02-kv-cache-and-prefill.md) — prefill vs. decode, TTFT vs. TPS
3. [`03-sampling-parameters.md`](./03-sampling-parameters.md) — temperature, top-p, penalties
4. [`04-lora-math.md`](./04-lora-math.md) — low-rank adaptation, alpha, rank choice
5. [`05-quantization-numbers.md`](./05-quantization-numbers.md) — 4-bit, bandwidth, calibration
6. [`06-rlhf-dpo-grpo.md`](./06-rlhf-dpo-grpo.md) — the post-training stack
