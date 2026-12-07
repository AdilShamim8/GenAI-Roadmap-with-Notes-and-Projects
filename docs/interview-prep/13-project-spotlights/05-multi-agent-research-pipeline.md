# Project 05 Spotlight: Multi-Agent Research Pipeline

> How to present project 05 in interviews. Source: [`projects/05-multi-agent-research-pipeline/`](../../../projects/05-multi-agent-research-pipeline/README.md) — 4 tests, Planner -> Researcher -> Writer -> Critic loop.

## The 30-second pitch

"A multi-agent research pipeline: planner decomposes the question, researchers gather sources, a writer synthesizes, and a critic gates the loop against a quality bar before the cited report ships. The design that matters: typed state objects at every handoff, a hard loop cap, and the critic checking *the original question* each cycle — because the failure modes of multi-agent aren't crashes, they're drift, duplication, and confident garbage passing the vibe check. 4 offline tests."

## Why this project signals well

Everyone says "multi-agent." This project shows you know the **triggers** (context isolation, parallelism, specialization) and the **cost** (N× context re-priming, handoff latency, emergent coordination failures). The critic gate demonstrates you understand soft failures — a confident wrong branch raises no exception; only an eval-shaped component catches it.

## The architecture you must be able to draw

Question -> Planner (decompose into sub-questions) -> Researcher(s) (retrieve per sub-question) -> Writer (synthesize with citations) -> Critic (quality bar: coverage, grounding, original-question fidelity) -> loop until pass or cap -> final cited report. Be ready to justify why a *pipeline* and not a *swarm*: stable decomposition = supervisor topology, and each handoff is a typed contract, not a message.

## The three hardest follow-ups

1. **"Why multiple agents instead of one with tools?"** — Context isolation: the researcher burns its window on 50 documents' noise and hands back a distillate; the writer's context stays clean. If that isolation isn't buying anything, one agent with tools wins — say that unprompted and you're ahead of most candidates (`06-multi-agent/05-sub-agent-design.md`).
2. **"The writer and critic disagree forever. What breaks the loop?"** — Hard cap is the outer boundary; inside it, the critic's feedback must be *actionable* (missing coverage: name the sub-question; weak grounding: name the claim) or the loop burns cycles re-synthesizing the same draft. Loop economics: every cycle is real money — measure cost-per-accepted-report.
3. **"How do you know the citations are real?"** — The writer only cites from the researcher's source IDs (closed universe), the critic verifies claim->source mapping, and unverifiable claims get cut, not footnoted. Faithfulness is a structural property of the pipeline, not a model virtue.

## Numbers to know cold

4 tests. The loop cap (3) and typical cycles-to-accept. Cost per accepted report — the number that decides whether this architecture survives contact with production.

## The failure story to have ready

"Query drift: by cycle 3 the researcher was retrieving for a subtly different question than the user asked — every individual step looked healthy, the loop passed its quality bar, and the report answered the wrong question. The fix was structural: the critic re-reads the *original* question every cycle, not the evolved thread. Drift is invisible from inside the loop."

## What NOT to say

- "Agents collaborate like a team" — anthropomorphism hides the actual mechanics (handoffs, contracts, caps). Describe the plumbing.
- "More agents would improve it" — more agents multiply coordination failures; the burden of proof is on each addition.
