# KV Cache and Prefill — The Two-Phase Inference Story

> **Level:** INT → ADV · **Last verified:** 2026-12-07 · **Sources:** [vLLM PagedAttention paper](https://arxiv.org/abs/2309.06180), [KV cache mechanics](../../../00-foundations/02-kv-cache-and-inference.md)

## The two phases

1. **Prefill** — the whole prompt processes in parallel: compute K/V for every input token, one QKᵀ pass, first token out. **TTFT is prefill.** Scales with *uncached* input length — which is the entire reason prompt caching (skip the cached prefix's prefill) cuts TTFT 30-60%.
2. **Decode** — one token at a time: the new query attends over all cached K/V. Serial by construction — every token waits on the previous. **TPS is decode**, bounded by memory bandwidth (read the whole cache per token), which is why quantized caches and GQA exist.

## The memory math they make you do

`cache_bytes = 2 (K+V) × layers × kv_heads × head_dim × bytes_per_weight × tokens`

Work it for a mid-size model on the spot: 32 layers, 8 KV heads (GQA from 32 query heads), 128 head_dim, fp16 (2 bytes) → per token: 2 × 32 × 8 × 128 × 2 = **256 KB/token**. A 32K-token session: ~8 GB of KV cache *per concurrent user*. That number is why multi-tenant serving needs paged KV management (vLLM's PagedAttention treats the cache like OS virtual memory pages — no preallocated-per-request fragmentation, 2-3× more concurrent requests per GPU) and why context length is a *memory product*.

## What each latency symptom means

| Symptom | Phase | Lever |
|---------|-------|-------|
| First token slow on long prompts | Prefill | prompt caching, shorter system prompt, prefix-aware routing |
| Tokens flow slowly after | Decode | fewer output tokens, faster tier, quantized cache |
| Concurrent throughput collapses | KV memory | paged cache, GQA models, shorter contexts, batching |

Decode is memory-bandwidth-bound: every generated token re-reads the whole cache — 4-bit weights shrink what gets read, which is why quantized models decode *faster* (`15-ml-fundamentals/05-quantization-numbers.md`).

## The interview version

"Explain why a 600-token answer takes 10 seconds at 60 TPS no matter what you pay." → Decode is serial and bandwidth-bound; you cannot buy parallel decode from an API; the only levers are fewer output tokens, a faster-decoding tier, or restructuring the task (stream partial results, split into parallel calls). Then the follow-up you'll get — "so how do you hit a sub-second voice budget?" → speech-to-speech skips the ASR→LLM→TTS serial chain, and TTFT ≈ prefill is what the user feels (`11-realtime-voice/01-openai-realtime-api.md`). The chain from cache bytes to product budgets is the senior answer.
