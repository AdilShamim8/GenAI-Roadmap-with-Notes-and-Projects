# Big Tech AI Orgs — Reliability at Scale

> **Last verified:** 2026-12-07

Big Tech AI orgs (Google, Microsoft, Meta, Amazon, and large enterprises building agent fleets) optimize for a different question: *can this person run AI systems where an outage costs millions and legal is watching?* The engineering bar is mature-systems engineering with an AI layer.

## What the loop optimizes for

- **Production discipline.** SLOs, error budgets, canaries, rollback plans, on-call maturity. Your answers should smell like runbooks: "p95 TTFT budget, eval-gated canary, kill switch, per-route rollback." The failure-mode taxonomy and incident-response notes (`08-production/`) are the prep — they map directly to the questions.
- **Cross-org execution.** Anything real ships through 4 teams. Behavioral rounds probe: how do you get the eval standard adopted when three orgs have three harnesses? Influence stories with names and artifacts win here.
- **System design at scale.** Multi-tenant isolation, cost attribution per tenant, quota abuse, regional failover — design the same system as a startup loop, but the interviewer keeps adding "and it's 10,000 tenants" until the boring architecture (queues, caches, gates) is the only one that survives.
- **Compliance fluency.** PII handling, audit logging, model cards, EU AI Act obligations — as *engineering controls*, not legal checkboxes (`10-safety/05-responsible-ai-patterns.md`). Mentioning the audit doc unprompted is a strong signal at enterprises.

## The round that decides

The system-design round with a senior-plus interviewer who has operated at scale. The winning pattern: boring, gated, measurable. Novel architecture loses to "queue + worker + eval gate + canary + rollback, and here's the metric that says when to pull the lever." Say out loud: "the interesting part is the failure handling, not the happy path."

## What sinks candidates here

- Startup energy misapplied: "ship it and iterate" to a payments-integrated agent fleet reads as dangerous, not scrappy. Reframe: velocity *through* gates — "two weeks to ship behind a flag with an eval-gated rollout."
- No on-call story. They're hiring someone into a rotation; a candidate who has never been paged (or can't describe one) is a risk they may not take at senior level.
- Dismissing process. Their process exists because of an incident you've never heard of. Respect it, then tell the story of improving it — not bypassing it.

## Prepare

- The incident story with the runbook you wrote afterward.
- The cross-team adoption story (influence file in [`16-behavioral/07-influence-without-authority.md`](../16-behavioral/07-influence-without-authority.md)).
- The multi-tenant design: cost attribution, noisy-neighbor controls, per-tenant evals.
