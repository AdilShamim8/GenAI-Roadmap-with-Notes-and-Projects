# LoRA Math — Rank, Alpha, and Why Low-Rank Works

> **Level:** ADV · **Last verified:** 2026-12-07 · **Sources:** [LoRA paper](https://arxiv.org/abs/2106.09685)

## The mechanism

Fine-tuning changes weights by ΔW. LoRA's bet: ΔW ≈ B·A where B is d×r, A is r×d, and r ≪ d. Train only B and A — start B at zero (ΔW starts as zero) and A with small random values. Parameters trained: 2 × d × r per adapted matrix vs. d² for full FT.

**Worked example (the whiteboard math):** d = 4096, r = 16 → full matrix 16.7M params; LoRA pair 4096×16×2 = 131K — 0.8% of full. Across a 7B model's attention projections: training footprint drops to a few percent of full-FT, fits one GPU, and the adapter is a ~100 MB artifact you can hot-swap at serve time.

**Alpha:** the adapter's contribution scales by α/r (commonly α ≈ 2r). Bigger α = louder adapter; the convention couples the two so rank changes don't silently rescale the update.

## Why low-rank is *the right* prior — and its limit

Fine-tune deltas are empirically low intrinsic rank: adaptation adjusts existing capabilities along a few directions; it doesn't add knowledge. The rank is therefore a *capacity ceiling on what you can learn*:

- r = 8-16: style, format, output-shape adjustments.
- r = 32-64 + target MLP projections too: domain adaptation.
- Genuinely high-rank information (a new language, a new modality): the rank becomes the binding constraint; crank r high enough and savings evaporate — that's the "approaching full-FT compute" boundary, and naming it is the senior answer (`09-fine-tuning-and-self-hosting/02-lora-qlora-dpo-orpo.md`).

## The interview version

"Why does B start at zero?" → So the model starts exactly at base behavior — training moves it away deliberately. "What do you target and why?" → q_proj/v_proj is the cheap original setup; k_proj/o_proj + MLP projections cost more and are where domain gains live. "Merged or served separately?" → Merge (fold B·A into W) = zero added inference latency, one fat artifact; unmerged = hot-swap many adapters on one base (multi-tenant style serving — vLLM/SGLang support this). The deployment answer shows you've *shipped* a LoRA, not just run one.
