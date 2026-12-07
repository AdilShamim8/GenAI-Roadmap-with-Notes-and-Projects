# Project 01 Spotlight: Structured Output Extractor

> How to present project 01 in interviews. Source: [`projects/01-structured-output-extractor/`](../../../projects/01-structured-output-extractor/README.md) — 14 tests, eval metrics: `field_accuracy`, `schema_conformance`, `refusal_rate`.

## The 30-second pitch

"I built a schema-constrained extraction pipeline that turns unstructured documents — invoices, business cards, emails — into typed Pydantic objects. The interesting part isn't the happy path; it's the failure handling: validation retries, refusal classification, and an eval harness that tracks field-level accuracy so a prompt change can't silently regress extraction quality. 14 offline tests, three eval metrics, runs in CI."

## Why this project signals well

It is the cheapest project that still demonstrates the two habits interviewers screen for: **typed contracts** (Pydantic schema as the boundary) and **evals before vibes** (a golden dataset gating the pipeline). For junior/mid loops this alone differentiates; for senior loops it's the setup for the harder questions below.

## The architecture you must be able to draw

Text -> Pydantic schema -> LLM call with schema-constrained decoding -> validated object -> retry on validation failure -> output JSON, with the eval harness scoring `field_accuracy` / `schema_conformance` / `refusal_rate` over a golden set. Be ready to explain *where* validation happens (client-side Pydantic after the API returns, vs. provider-side structured outputs) and why you do both.

## The three hardest follow-ups

1. **"Why not just parse the JSON and be done?"** — Because valid JSON isn't a valid object: a missing `invoice_date` parses fine and ships wrong. Schema-constrained decoding plus client-side Pydantic validation catches different failure classes — the provider guarantees shape, your validation catches schema drift between versions.
2. **"Your field accuracy dropped 4% after a model upgrade. Walk me through the debug."** — Golden set first: which fields dropped? Field-level metrics localize it (dates vs. amounts vs. names). Then check whether it's a decoding issue (temperature, schema strictness) or a prompt/behavior issue the new model handles differently — model migrations are *prompt* migrations too.
3. **"When do you fine-tune instead of prompting harder?"** — Only when the failure is tacit knowledge the schema can't prompt out — and after the eval harness proves it: consistent failure modes across prompt variants, stable golden set, narrow task. Otherwise it's a system problem in weights' clothing (`09-fine-tuning-and-self-hosting/01-when-not-to-finetune.md`).

## Numbers to know cold

14 tests. Three eval metrics and what each catches. The cost per 1K extractions at your chosen tier — interviewers ask, and "I didn't check" is the wrong answer.

## The failure story to have ready

"The golden set was too homogeneous — first 50 invoice templates all had the date in the same place, and the eval said 98% while production said 70%. I fixed composition, not the prompt: sampled by template, added the messy scans. The eval was wrong, not the model."

## What NOT to say

- "It works great" without a number.
- "I used LangChain" as the architecture answer — the *contract* is the architecture; frameworks are plumbing.
