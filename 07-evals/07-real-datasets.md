# Real-World Datasets & Benchmarks for GenAI Evals

> **Level:** INT · **Last verified:** 2026-12-07 · **Sources:** [BEIR](https://github.com/beir-cellar/beir), [HotpotQA](https://hotpotqa.github.io/) — every URL below answered HTTP 200 on 2026-12-07

## Why this matters

Golden sets should come from *your* traffic — but public datasets calibrate your harness and let you compare against published numbers. The failure mode this file prevents: either skipping public benchmarks entirely (no external check on your retriever) or over-trusting them (contaminated numbers read as product quality). Each dataset below is verified live and labeled with what it is actually for.

## Core concepts: the catalog

### Retrieval (RAG evaluation)

| Dataset | What it is | Use it for |
|---------|-----------|-------------|
| [BEIR](https://github.com/beir-cellar/beir) ([paper](https://arxiv.org/abs/2404.16130)) | Heterogeneous zero-shot retrieval benchmark: 18 datasets across domains (science, finance, medicine, Wikipedia) | Sanity-check a retrieval stack across domains you don't have data for; the standard "is my retriever competent" gate |
| [SciFact](https://huggingface.co/datasets/BeIR/scifact) (via BEIR) | 1.4K expert-written scientific claims with evidence abstracts | Small, clean retrieval + verification smoke tests; fast CI-sized runs |
| [HotpotQA](https://hotpotqa.github.io/) ([HF](https://huggingface.co/datasets/hotpotqa/hotpot_qa)) | 113K multi-hop questions requiring two Wikipedia articles | Multi-hop retrieval and agentic-RAG evals — questions where one hop fails the answer |
| [MS MARCO](https://microsoft.github.io/msmarco/) | Large-scale real Bing queries with passages | Realistic query distribution; passage re-ranking at scale |

### Capability & reasoning benchmarks

| Benchmark | What it measures | Use it for |
|-----------|------------------|------------|
| [TruthfulQA](https://huggingface.co/datasets/truthfulqa/truthful_qa) | 817 questions designed to elicit imitative falsehoods | Testing hallucination-prone failure modes — the questions humans answer wrongly by copying common misconceptions |
| [HumanEval](https://github.com/openai/human-eval) | 164 hand-written Python problems | Code-generation sanity checks; the `pass@k` metric originates here |
| [simple-evals](https://github.com/openai/simple-evals) | OpenAI's minimal harness: MMLU, GPQA, HumanEval, etc. | Reference implementation to steal from — shows how little code a serious eval needs (one file per benchmark) |
| [Chatbot Arena](https://lmsys.org/blog/2023-06-22-leaderboard/) | Human pairwise preferences at scale | Understanding leaderboard reality: Elo-from-preferences, its biases, and why your users aren't its population |

## Code: load a benchmark slice (offline-safe)

```python
from datasets import load_dataset  # pip install datasets

# SciFact corpus + queries, straight from the HF mirror of BEIR
corpus = load_dataset("BeIR/scifact", "corpus")["train"]     # id, title, text
queries = load_dataset("BeIR/scifact", "queries")["train"]  # id, text
gold = load_dataset("BeIR/scifact-qrels")["train"]           # query-id, corpus-id

# A CI-sized retrieval smoke test: can your embedder clear SciFact recall@10?
# (Baseline numbers and method: the BEIR repo linked above.)
assert len(corpus) > 5000 and len(queries) > 300
```

## Production concerns

- **Contamination.** Public datasets are in every model's training distribution — benchmarks are *upper* bounds on nothing; use them for system comparisons, never absolute quality claims.
- **License fit.** MS MARCO restricts some commercial uses; HotpotQA is CC BY-SA; check each dataset's license before internal adoption.
- **Harness drift.** Pin dataset versions (`datasets` revision) — a silently updated benchmark makes your trend lines lie.
- **Cost.** Full MS MARCO is heavy; sample deliberately (queries are the expensive side of a re-ranking eval).

## Anti-patterns

- ❌ **Training on the eval set.** Contaminated evals measure memorization, not capability.
- ❌ **Reporting MMLU as product quality.** Public benchmarks calibrate the harness; only your traffic golden set measures your product.
- ❌ **Chasing leaderboard deltas within noise.** Read `06-statistical-rigor.md` before announcing the new model "wins."

## Decision framework

| Need | Reach for |
|------|-----------|
| "Is my retriever competent at all?" | BEIR across domains; SciFact for a fast CI-sized gate |
| Multi-hop / agentic RAG eval cases | HotpotQA patterns, mined into your own tagged golden set |
| Hallucination-prone failure categories | TruthfulQA misconception patterns, same mining approach |
| Harness design reference | simple-evals — the minimal serious implementation |
| Model selection context | Chatbot Arena preferences, with its biases understood |

The durable use of public data: mine it for hard *cases* (multi-hop patterns, misconceptions) tagged by failure category into your own golden set — public scores age, failure patterns don't.

## References

- [BEIR repository](https://github.com/beir-cellar/beir) — verified 2026-12-07
- [BEIR paper (arXiv 2404.16130)](https://arxiv.org/abs/2404.16130) — verified 2026-12-07
- [SciFact via Hugging Face](https://huggingface.co/datasets/BeIR/scifact) — verified 2026-12-07
- [HotpotQA](https://hotpotqa.github.io/) — verified 2026-12-07
- [HotpotQA on Hugging Face](https://huggingface.co/datasets/hotpotqa/hotpot_qa) — verified 2026-12-07
- [MS MARCO](https://microsoft.github.io/msmarco/) — verified 2026-12-07
- [TruthfulQA](https://huggingface.co/datasets/truthfulqa/truthful_qa) — verified 2026-12-07
- [HumanEval](https://github.com/openai/human-eval) — verified 2026-12-07
- [OpenAI simple-evals](https://github.com/openai/simple-evals) — verified 2026-12-07
- [Chatbot Arena leaderboard explainer](https://lmsys.org/blog/2023-06-22-leaderboard/) — verified 2026-12-07

Not listed: `mteb-leaderboard.github.io` and `simple-evals.hf.space` answered 404, and gated HF datasets (UltraChat, MMLU-Pro) answered 401 without credentials at verification time.
