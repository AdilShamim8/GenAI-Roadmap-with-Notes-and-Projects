# Startups & AI-Native Scaleups — Velocity With Judgment

> **Last verified:** 2026-12-07

Startups and AI-native scaleups optimize for: *can this one person take an idea to a working, measured system in days, without creating an unfixable mess?* The interview is a compressed version of the job.

## What the loop optimizes for

- **End-to-end ownership.** One person: prompt, retrieval, eval, deploy, cost, on-call. The portfolio walkthrough is the deciding round — a candidate who shipped 3 projects with evals and cost numbers beats a candidate who lists 10 technologies. The spotlights in [`13-project-spotlights/`](../13-project-spotlights/README.md) are calibrated for exactly this loop.
- **Velocity with a safety floor.** "How fast could you ship v1?" has a wrong answer (a quarter) and a dangerous answer (tomorrow, ungated). The winning shape: "48 hours to a demo behind a flag, golden set within the week, eval gate before it sees real users."
- **Pragmatic tooling.** Managed services over self-hosted, boring choices over clever ones, and the ability to say *when* self-hosting flips the math (`09-fine-tuning-and-self-hosting/05-breakeven-math.md`). Startup interviewers are ex-victims of premature optimization — restraint is the signal.
- **Cost consciousness.** Seed-stage AI startups die of inference bills. Expect "our CAC is X, our per-user token cost must be < Y — how?" Know the pricing table cold and the routing/caching levers (`08-production/01-cost-engineering.md`).

## The round that decides

The founder/CTO conversation at the end: they're deciding whether to trust you with the whole surface. Bring one opinionated take ("your support flow should be a pipeline with an eval gate, not an agent, until the evals say otherwise") and one honest boundary ("I haven't run production voice yet — my project 06 covers the patterns and I'd pair with someone who has shipped it"). Confidence plus calibration.

## What sinks candidates here

- Enterprise cadence: "I'd write a design doc and socialize it across stakeholders" to a five-person startup reads as slow-motion. Reframe: doc *after* the prototype proves the point.
- Over-claiming. Startups verify claims in a working session more often than Big Tech does. Ship what you say you shipped.
- Dismissing process entirely. Even seed startups need the eval gate and the rollback — the ones that don't have one are cautionary tales, not a target culture.

## Prepare

- Your fastest ship: idea → measured system, with dates.
- Your cost story: a number you moved (routing, caching, batching) — per-user economics is their favorite chart.
- One scope cut you made and what it saved.
