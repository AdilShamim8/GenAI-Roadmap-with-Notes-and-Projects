# Project 08 Spotlight: Cost-Optimized Routing Proxy

> How to present project 08 in interviews. Source: [`projects/08-cost-optimized-routing-proxy/`](../../../projects/08-cost-optimized-routing-proxy/README.md) — 3 tests, request -> classifier -> tiered models -> cost telemetry.

## The 30-second pitch

"An OpenAI-compatible proxy that routes by query complexity: a cheap classifier sends simple queries to a small model, hard ones up the ladder, and everything logs per-tier cost and quality telemetry. OpenAI-compatible matters — clients switch by changing a base URL, zero code changes. The design rule the proxy enforces: routing decisions are *measured*, not vibes — every route change is an eval-gated commit, because a router that saves 60% and drops quality 5% on the wrong slice is a slow outage."

## Why this project signals well

Cost engineering is the most production-senior topic in the repo, and this project shows it as *architecture*, not tuning: model choice is a design-time decision, and the proxy makes it measurable and reversible. The OpenAI-compatible interface shows API empathy — the router is invisible to clients.

## The architecture you must be able to draw

Incoming request -> lightweight classifier (small model, cached prompt) -> route: GPT-6 Luna (simple) / GPT-6.1 Sol (complex) / thinking tier (hard) -> response -> cost + quality telemetry per tier -> dashboards + eval gates on routing changes. Be ready to justify the classifier's own cost — it's a fixed tax on every request; a cheap cached classifier that's 85% right beats an expensive one that's 95% right once you count the tax.

## The three hardest follow-ups

1. **"How do you know the router isn't degrading quality?"** — The tiered model + golden set runs through *every* route: if the router sends a case to the cheap tier, that case's score is measured against the cheap tier's output. Route changes are eval-gated; drift shows up as per-tier quality deltas, and a fallback threshold bumps a case class up-tier on regression. "We measured the model, not the routing" is the naive answer.
2. **"A customer complains the system got dumber at 2pm. Debug."** — Clock-correlate telemetry: routing distribution shift (classifier drift), provider-side degradation (per-tier latency/error rates), or a threshold change shipped without an eval gate. The proxy's value is exactly here: the telemetry that answers this question in minutes instead of a support-ticket war.
3. **"Where does caching fit?"** — Prompt caching first, routing second: a cached prefix on the *right* tier beats routing to a cheaper tier. Order the levers: caching (trivial, 50-90% on stable prefixes), then routing (50-80% on simple queries), then batching for async workloads. They compose multiplicatively (`08-production/01-cost-engineering.md`).

## Numbers to know cold

3 tests. Actual per-tier prices from `LAST_VERIFIED.md` — interviewers ask "what does 1M tokens cost on your tiers," and knowing your own fleet's pricing cold is a strong senior signal. The classifier accuracy and its per-request cost.

## The failure story to have ready

"The classifier was right on average and wrong on a cluster: short queries with domain jargon looked 'simple' and got the cheap tier, which hallucinated terminology. Fixed by adding a domain-vocabulary signal to the classifier — and by learning that router quality is *cluster-wise*, not average-wise; the mean hid a coherent failure mode."

## What NOT to say

- "We route everything to the cheapest model that passes tests" — without per-slice measurement, that's gambling with quality.
- Any number you can't source — cost interviews check arithmetic.
