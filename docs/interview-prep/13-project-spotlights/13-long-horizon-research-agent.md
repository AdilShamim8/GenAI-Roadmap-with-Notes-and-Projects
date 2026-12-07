# Project 13 Spotlight: Long-Horizon Research Agent

> How to present project 13 in interviews. Source: [`projects/13-long-horizon-research-agent/`](../../../projects/13-long-horizon-research-agent/README.md) — 5 tests, planner -> task queue -> workers -> Postgres checkpoints -> critic -> human escalation.

## The 30-second pitch

"An agent that runs for hours, not minutes: a planner decomposes the deliverable into queued subtasks, workers execute with per-step checkpoints in Postgres, a critic gates milestones, and a budget circuit breaker escalates to a human before cost compounds. The design insight everything hangs on: long-horizon failures are mostly *soft* — a worker confidently takes the wrong branch at hour 2 and raises nothing — so the architecture spends its effort on drift detection, not just crash recovery. 5 offline tests."

## Why this project signals well

Long-horizon agents are the 2026 frontier interview topic, and the strongest signal is knowing it's *classical engineering* (queues, WAL-style checkpoints, budgets) plus exactly two new hard parts: soft failures and paid resume (re-priming context the crashed process already paid for). Candidates who talk about "smarter models" instead of checkpoint discipline reveal they haven't run one.

## The architecture you must be able to draw

Planner (decompose) -> task queue -> workers (parallel, per-step checkpoints) -> checkpoint store (Postgres: state, artifacts, cost ledger) -> critic (milestone gates) -> human escalation trigger; budget circuit breaker spans the whole graph. Be ready to explain the checkpoint granularity: after every *paid* step — coarser loses money on crash, finer pays ledger overhead.

## The three hardest follow-ups

1. **"Worker dies at hour 3 of 5. Resume?"** — Checkpoint restore + context re-priming: the worker reloads its milestone state and re-primes only *its* subtask context (the parent's distillate, the artifact IDs). The cost note that separates senior answers: resuming is not free — re-priming pays token cost the crashed process already paid, so budgets track cost-per-milestone, not cost-per-attempt.
2. **"It finished, but the deliverable is subtly wrong. Where's the bug?"** — Soft-failure drift: somewhere a wrong branch compounded silently. The recovery: milestone critics with eval-shaped checks (not vibes), artifact provenance (which subtask produced which claim), and a debug path that replays checkpoints to bisect where the wrongness entered. This is why critics gate *milestones*, not just the end — drift caught at hour 2 costs one cycle, caught at hour 5 costs the run.
3. **"What's your kill switch, and what does it NOT stop?"** — The switch stops dispatch; it does not stop in-flight async work or un-deliver delivered artifacts. Quarantine is credential revocation (in-flight tool calls fail at auth), and recall is the missing SRE verb — wrong content already delivered needs correction, not rollback (`08-production/05-incident-response.md`).

## Numbers to know cold

5 tests. The budget cap and what happens at 80% (alert) vs 100% (halt+escalate). Checkpoint overhead per step. Milestone cadence (per N subtasks or per deliverable section).

## The failure story to have ready

"The first version checkpointed per-milestone only — a crash at hour 2.9 lost everything since the milestone and re-priming tripled the run's cost. Per-paid-step checkpointing fixed the loss, and the ledger made cost visible per milestone, which turned a runaway run into an alert before it turned into a surprise invoice."

## What NOT to say

- "GPT-6 is smart enough to stay on track for hours" — drift is architectural, not a model-capability gap.
- "We'd just retry" — without checkpoints, retrying means re-paying the whole run; without critics, retrying reproduces the drift.
