# Project 14 Spotlight: Multimodal Customer Support Agent

> How to present project 14 in interviews. Source: [`projects/14-multimodal-customer-support-agent/`](../../../projects/14-multimodal-customer-support-agent/README.md) — 5 tests, multimodal input -> triage -> RAG (docs + screenshots) -> Claude Sonnet 5.5 with vision -> human escalation.

## The 30-second pitch

"A customer support agent that handles text, screenshots, and audio: multimodal triage routes the input, RAG runs over docs *and* screenshot captions, Claude Sonnet 5.5 reads images natively — the model sees the error message, not a description of it — and a confidence-threshold gate escalates to a human instead of guessing. The interesting failure it's designed around: users send screenshots whose *answer* lives in the pixels (error codes, broken UI states) — any text-only pipeline is silently missing recall."

## Why this project signals well

Support agents are the most commercially real GenAI deployment, and this one shows the full production shape: multimodal routing, RAG with citations, and a well-designed escalation policy. The strongest signal is treating escalation as a *designed* behavior — "I don't know, routing to a human" is a feature — plus knowing the cost mechanics of image inputs.

## The architecture you must be able to draw

Input (text | image | audio) -> triage classifier -> RAG: docs chunked and embedded + screenshots OCRed and captioned (three retrieval routes into one parent asset) -> Claude Sonnet 5.5 (vision: reads the screenshot directly) -> confidence gate: below threshold -> human escalation with full context (the user's screenshot, retrieved docs, draft reply). Be ready to explain the escalation threshold tuning: it's a precision/recall dial on automation rate.

## The three hardest follow-ups

1. **"Your automation rate is 70% and CSAT dropped. Fix what?"** — First: are the *escalated* 30% the right 30%? An automation rate is only good if the automated answers are right — measure answer quality by route, not overall. If wrong answers shipped, the confidence threshold is miscalibrated (raise it, lose automation rate, keep CSAT); if answers are right and CSAT still dropped, look at tone/resolution-completeness — different problem entirely.
2. **"Screenshot arrives with a payment card visible. Now?"** — PII handling at ingest, not later: the pipeline detects card patterns in images/text, redacts or masks before anything enters RAG (storage) or the model (prompt), and logs the redaction. Images are PII vectors text pipelines never consider — mentioning ingest-time handling unprompted is the senior signal.
3. **"Why Sonnet 5.5 and not a cheaper vision model?"** — The routing answer: triage classifies complexity; simple screenshot lookups (known error code) go cheap-tier, ambiguous UI debugging needs frontier vision. One model for everything is a cost bug; the threshold between tiers is an eval-gated dial. Know Sonnet 5.5's pricing (from `LAST_VERIFIED.md`) when you say it.

## Numbers to know cold

5 tests. The escalation threshold and its measured trade (automation rate vs. answer accuracy). Image token costs per input type (a screenshot ≈ 1,100-1,600 tokens at high detail — `01-llm-calling/07-multimodal-inputs.md`). Resolution rate, CSAT delta, cost per resolved ticket.

## The failure story to have ready

"Audio was a trap: transcripts from a cheap ASR pass lost the customer's tone and the agent responded to frustration with a troubleshooting checklist — users hated it. Fix: tone detection on the transcript routes angry or confused users straight to humans. Multimodal means every modality needs its own failure analysis, not just its own pipeline."

## What NOT to say

- "We pass images to the model, so it's multimodal" — the pipeline design (OCR, captions, retrieval routes, cost routing) is the project; the API call is a line.
- "Escalation is a fallback" — it's a designed outcome with its own UX; treating it as failure makes agents hide uncertainty.
