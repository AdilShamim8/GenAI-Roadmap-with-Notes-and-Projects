# Project 09 Spotlight: Self-Hosted Llama Deployment

> How to present project 09 in interviews. Source: [`projects/09-self-hosted-llama-deployment/`](../../../projects/09-self-hosted-llama-deployment/README.md) — 4 tests, vLLM (AWQ, prefix cache) -> OpenAI-compatible API -> Prometheus -> Grafana.

## The 30-second pitch

"Self-hosted Llama 4 Maverick on a single H100 via vLLM: AWQ 4-bit quantization, prefix caching on, an OpenAI-compatible endpoint, Prometheus metrics, and a Grafana cost dashboard. The deliverable isn't the server — it's the *breakeven math* that says when self-hosting wins: GPU-hours × 730 ÷ utilization + ops overhead versus API spend. My deployment only wins at steady high utilization; the honest answer is that most teams should stay on APIs longer than they think."

## Why this project signals well

"Should we self-host?" is a 2026 staff-level interview question, and the strongest signal is *restraint*: this project demonstrates you can run the stack AND that you know when not to. The cost dashboard shows infra maturity — self-hosting without measurement is just a more expensive way to guess.

## The architecture you must be able to draw

vLLM serve (model: Llama 4 Maverick AWQ 4-bit, prefix caching on, continuous batching) -> OpenAI-compatible API -> app traffic -> Prometheus (throughput, TTFT, TPS, KV-cache hit rate, queue depth) -> Grafana (cost per 1M tokens vs API baseline). Be ready to explain *why* 4-bit can run *faster*: decode is memory-bandwidth-bound — precision-for-bandwidth trade (`09-fine-tuning-and-self-hosting/04-quantization.md`).

## The three hardest follow-ups

1. **"You're at 15% GPU utilization. Is it cheaper than the API?"** — No: a GPU serving 15% of the time costs ~6.7× more per served token than at 90%. Bursty API-shaped traffic on dedicated GPUs is the #1 self-hosting money pit. The math flips with either steady traffic, or a routing layer that only sends the steady fraction self-hosted and bursts to API (`09-fine-tuning-and-self-hosting/05-breakeven-math.md`).
2. **"Quality regressed versus the API. Debug it."** — First question: is it the quantization or the model? Run the golden set on the FP16 checkpoint on the same box — that isolates AWQ loss (~1-2% expected) from model-fit gap. If the model itself can't carry the traffic (frontier-reasoning tasks), the deployment is non-functional, not cheaper.
3. **"Why vLLM and not SGLang or TensorRT-LLM?"** — vLLM for general throughput and ecosystem; SGLang's RadixAttention wins on shared-prefix workloads (chatbots with the same system prompt); TensorRT-LLM for NVIDIA-only maximum throughput with ops capacity. The engine is a *scheduler* whose product is GPU utilization — choosing it is choosing a scheduling policy (`09-fine-tuning-and-self-hosting/03-vllm-sglang-tgi.md`).

## Numbers to know cold

4 tests. H100 on-demand hourly (~$3/hr class, from the breakeven note) and what 730 hours of it costs. The KV-cache hit rate on your prefix cache and the throughput multiplier it buys (2-5× on shared-prefix traffic). AWQ's expected quality loss (~1-2%).

## The failure story to have ready

"Nightly traffic dropped to zero and an autoscaling config kept at least one GPU warm 'for safety' — the dashboard showed a $2K/month floor for a workload the API would have billed at $40. Autoscaling-to-zero with cold-start latency tolerance was the fix; the cost dashboard earned its keep by catching it."

## What NOT to say

- "Self-hosting is cheaper" without the utilization math — that's the junior version of this whole topic.
- "vLLM is the best engine" — it's the best *default*; the workload decides.
