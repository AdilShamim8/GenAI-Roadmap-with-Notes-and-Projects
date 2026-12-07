# Quantization Numbers — Bits, Bandwidth, Calibration

> **Level:** INT → ADV · **Last verified:** 2026-12-07 · **Sources:** [AWQ](https://arxiv.org/abs/2306.00978), [vLLM quantization docs](https://docs.vllm.ai/en/latest/features/quantization/)

## The arithmetic they ask on the spot

Model RAM ≈ params × bytes-per-weight. 70B in fp16: 140 GB — doesn't fit an 80 GB H100. 4-bit: ~35 GB — fits one. That's the whole pitch, but the *second* half is the counterintuitive interview point: decode is **memory-bandwidth-bound** — every generated token re-reads weights — so 4-bit weights often decode *faster*, because the same bytes-per-token moved shrink ~4×. Quantization trades precision for the resource that was actually the bottleneck.

## The families (three jobs, not one ladder)

1. **Hardware-native** (FP8 on H100, MXFP4/NVFP4 on Blackwell): the tensor cores do the low-precision math natively; near-lossless (~1%), no calibration; the default when the GPU and checkpoint both support it.
2. **Post-training weight formats** (GPTQ, AWQ): algorithmic encodings calibrated on sample data. AWQ's edge: *activation-aware* — it protects the weights whose activations are large/sensitive. ~1-3% quality cost, works on older hardware and models without official quants.
3. **Training-time** (bitsandbytes nf4): the QLoRA trick — the *frozen base* is 4-bit while LoRA adapters train in 16-bit above it; consumer-GPU fine-tuning exists because of this.

## The failure analysis you must be able to do

Quantization damage is *task-skewed*: code and math degrade first (a wrong digit in code is a wrong program), summarization barely moves, and per-model sensitivity varies. So the ship rule: run the golden set per format, don't trust "1-2%" averages. The debugging story that lands: "FP8 passed general evals and broke SQL generation — a digits-sensitive slice — so high-stakes routes stayed on the bf16 checkpoint while the rest of the fleet took FP8. Measure per route, route by measurement."

## The interview version

"4-bit with no GPU upgrade — what actually improves?" → Three things, in order of size: capacity (fits), concurrency (smaller KV+weights per request → more parallel sessions), and decode speed (bandwidth). What doesn't improve: prefill compute (still FLOPs on the same tokens) and quality above the format's floor. Then the closer: "which tasks keep bf16?" — the ones your golden set says regressed. The eval-gated answer is the senior answer.
