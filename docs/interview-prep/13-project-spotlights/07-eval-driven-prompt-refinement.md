# Project 07 Spotlight: Eval-Driven Prompt Refinement Harness

> How to present project 07 in interviews. Source: [`projects/07-eval-driven-prompt-refinement/`](../../../projects/07-eval-driven-prompt-refinement/README.md) — 4 tests, promptfoo + LLM judge + baseline diffing + ship/block.

## The 30-second pitch

"A harness that makes prompt changes *boring*: prompt v1 + golden dataset -> promptfoo evals with an LLM judge -> paired diff against a baseline -> ship-or-block decision with a regression report. The philosophy is that prompts are code: versioned, tested, and gated — no prompt reaches production on vibes. The design detail that does the work: mixed-granularity expectations, so deterministic cases score with `==` (cheap, exact) and only genuinely generative cases pay for judge-based grading."

## Why this project signals well

Of the 15 projects, this is the one *evals-first* interviewers care about most: it demonstrates you can build the measurement instrument other projects depend on. Bonus signal: the statistical discipline — paired comparisons, seed replication, effect size — because "85% vs 82%, ship it" is the most common evals mistake in the field.

## The architecture you must be able to draw

Prompt + golden dataset -> promptfoo matrix run (prompts × test cases) -> assertions (equals/regex/llm-rubric per case) -> judge scores for generative cases -> paired diff vs baseline (McNemar/Wilcoxon per outcome type) -> report + exit code -> CI gate. Be ready to defend the judge: calibration against human labels (Cohen's κ > 0.7) before its scores gate anything.

## The three hardest follow-ups

1. **"Your judge disagrees with your human labels 15% of the time. Is it usable?"** — Depends on *where* the disagreement lives: uniform noise raises variance (paired tests partially cancel it); systematic bias (favoring length, self-preference) corrupts decisions. Calibrate on 50-100 human-labeled cases, measure κ, decompose per dimension, and only then trust it for gating (`07-evals/02-llm-as-judge.md`).
2. **"Prompts change hourly in prod. Does this scale?"** — This harness gates *material* changes (new examples, new instructions, model swaps) through the full dataset; trivial tweaks (typo fixes) can ride a smoke subset — 50 fast-assertion cases, full set nightly. The failure mode to admit: a golden set that grows stale; online failures feed back into it weekly.
3. **"What makes a golden set good?"** — Composition over size: production-sampled, category-tagged, hard cases kept stable for regression protection while a small drift slice rotates. Fifty well-composed rows beat five hundred scraped ones — the set is the spec of "correct" (`07-evals/01-golden-datasets.md`).

## Numbers to know cold

4 tests. The κ threshold you calibrate against (0.7). Seeds per case (3+) and why (generation stochasticity is a noise term; unpaired single draws measure nothing). The CI gate's pass threshold.

## The failure story to have ready

"We gated on an average score and shipped a regression: v2 improved the easy 80% of cases and quietly broke the 20% that mattered (edge-of-format extractions). Averages hide distributions — the fix was per-category gates, so a category can veto a release even when the mean says ship."

## What NOT to say

- "LLM-as-judge is unreliable" as a dismissal — uncalibrated judges are; calibrated ones are the industry's working instrument.
- "We eyeballed the outputs and they looked better" — that's the practice this project exists to replace.
