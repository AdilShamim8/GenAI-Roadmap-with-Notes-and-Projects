# Real-World Datasets & Benchmarks for GenAI Evals

> **Level:** INT · **Last verified:** 2026-12-07 · **Sources:** every URL below answered HTTP 200 on 2026-12-07

Golden sets should come from *your* traffic — but public datasets calibrate your harness and let you compare against published numbers. This catalog lists the ones worth knowing, with what each is actually for. All links verified live on 2026-12-07.

## Retrieval (RAG evaluation)

| Dataset | What it is | Use it for |
|---------|-----------|-------------|
| [BEIR](https://github.com/beir-cellar/beir) ([paper](https://arxiv.org/abs/2404.16130)) | Heterogeneous zero-shot retrieval benchmark: 18 datasets across domains (science, finance, medicine, Wikipedia) | Sanity-check a retrieval stack across domains you don't have data for; the standard "is my retriever competent" gate |
| [SciFact](https://huggingface.co/datasets/BeIR/scifact) (via BEIR) | 1.4K expert-written scientific claims with evidence abstracts | Small, clean retrieval + verification smoke tests; fast CI-sized runs |
| [HotpotQA](https://hotpotqa.github.io/) ([HF](https://huggingface.co/datasets/hotpotqa/hotpot_qa)) | 113K multi-hop questions requiring two Wikipedia articles | Multi-hop retrieval and agentic-RAG evals — questions where one hop fails the answer |
| [MS MARCO](https://microsoft.github.io/msmarco/) | Large-scale real Bing queries with passages | Realistic query distribution; passage re-ranking at scale |

## Capability & reasoning benchmarks

| Benchmark | What it measures | Use it for |
|-----------|------------------|------------|
| [TruthfulQA](https://huggingface.co/datasets/truthfulqa/truthful_qa) | 817 questions designed to elicit imitative falsehoods | Testing hallucination-prone failure modes — the questions humans answer wrongly by copying common misconceptions |
| [HumanEval](https://github.com/openai/human-eval) | 164 hand-written Python problems | Code-generation sanity checks; the `pass@k` metric originates here |
| [simple-evals](https://github.com/openai/simple-evals) | OpenAI's minimal harness: MMLU, GPQA, HumanEval, etc. | Reference implementation to steal from — shows how little code a serious eval needs (one file per benchmark) |
| [Chatbot Arena](https://lmsys.org/blog/2023-06-22-leaderboard/) | Human pairwise preferences at scale | Understanding leaderboard reality: Elo-from-preferences, its biases, and why your users aren't its population |

## How to use public data without fooling yourself

1. **Public benchmarks calibrate the harness, not the product.** A stack that can't clear BEIR baselines is broken; a stack that clears them tells you little about your users' queries.
2. **Never train on the eval set.** Public datasets are in every model's training distribution — contamination makes them *upper* bounds on nothing. Use them for system comparisons, not absolute quality claims.
3. **Mine them for hard cases, not for scores.** The durable use: extract the multi-hop patterns from HotpotQA and the misconception patterns from TruthfulQA into your own golden set, tagged by failure category.
4. **Match the metric to the shape.** Retrieval: recall@k / nDCG. Generation: rubric-graded with a calibrated judge. For the full discipline, [`01-golden-datasets.md`](./01-golden-datasets.md) and [`06-statistical-rigor.md`](./06-statistical-rigor.md).

## Notes on this catalog

Checked 2026-12-07: all URLs above returned HTTP 200. `mteb-leaderboard.github.io` (404) and `simple-evals.hf.space` (404) were dead at verification time — use the GitHub repos instead. Some Hugging Face dataset pages (e.g. UltraChat, MMLU-Pro) answer 401 to anonymous clients (gated datasets); they are not listed here because they could not be verified without credentials.
