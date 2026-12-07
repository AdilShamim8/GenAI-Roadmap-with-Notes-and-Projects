# Sampling Parameters — Temperature, Top-p, and the Rest

> **Level:** BEG → INT · **Last verified:** 2026-12-07 · **Sources:** [Holtzman et al., The Curious Case of Neural Text Degeneration](https://arxiv.org/abs/1904.09751)

## The mechanics

1. **Temperature** divides logits before softmax: T→0 sharpens toward argmax (deterministic-ish extraction), T=1 the model's calibrated distribution, T>1 flattens (creative chaos). The math worth saying: softmax(x/T) — low T exponentiates differences, high T compresses them.
2. **Top-k** keeps the k most likely tokens, renormalizes, samples. Top-k=50 on a confident distribution throws away nothing; on a flat one it cuts the tail arbitrarily — the knob is distribution-blind.
3. **Top-p (nucleus)** keeps the smallest set whose cumulative probability ≥ p — *adaptive*: narrow on confident tokens, wide on uncertain ones. The paper's whole point; usually top-p 0.9 beats fixed top-k.
4. **Frequency/presence penalties** subtract from logits of tokens by (respectively) how often they've appeared (fights loops) / whether they've appeared at all (fights topic fixation). Anti-pattern: cranking both to fix repetition that's actually a prompt saying "list the same things in different words."

## The production defaults (2026)

| Task | T | top-p |
|------|---|-------|
| Extraction, classification, routing | 0 | 1 |
| General chat, support | 0.3-0.7 | 0.9 |
| Creative writing, brainstorm | 0.8-1.0 | 0.95 |

The engineering point: sampling is an *API contract* problem — for anything downstream of the model (tests, pipelines, evals), nondeterminism is a bug factory; set T=0 and seed-replicate, because provider nondeterminism exists even then. Statistical rigor over evals starts here: one draw measures nothing (`07-evals/06-statistical-rigor.md`).

## The interview version

"Your summarizer hallucinates occasionally and the team wants temperature 0. Will that fix it?" → No: low temperature makes the *most likely* output, and the most likely output can still be ungrounded — hallucination is a grounding problem (RAG + faithfulness evals), not a randomness problem. Temperature 0 buys reproducibility, not truthfulness — conflating them is the classic junior tell.

Follow-up: "T=0 but you get different outputs run-to-run anyway — why?" → Batching-dependent floating-point reduction order, MoE routing nondeterminism, and provider-side hardware variance — exact-match tests flake on it; tolerate string equality at the *parse* level (schema match), not the byte level.
