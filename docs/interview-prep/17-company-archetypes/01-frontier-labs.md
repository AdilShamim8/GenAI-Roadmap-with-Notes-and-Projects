# Frontier Labs — Research-Adjacent Depth

> **Last verified:** 2026-12-07

Frontier labs (OpenAI, Anthropic, Google DeepMind, and the serious research startups) interview AI engineers differently: they assume you can build; they probe whether you understand *why systems fail in novel ways* and whether your depth is real.

## What the loop optimizes for

- **Research-adjacent fluency.** You don't need to train models, but you should read a paper in the family of your work (attention variants, post-training methods, inference optimizations) and reason about its trade-offs. The coding round may include "implement X from the paper's equation" — the transformer-internals and LoRA-math files in [`15-ml-fundamentals/`](../15-ml-fundamentals/README.md) are the prep.
- **Novel failure analysis.** "What happens when this runs 100× longer than your test?" "The model follows the injected instructions — why?" They grade the *first three sentences* of your answer: do you decompose the problem (mechanical vs. semantic failure? capability vs. alignment failure?) or leap to a fix?
- **Evaluation taste.** Labs live on evals that predict things. The strongest signal you can send: an eval you built that caught something the defaults missed — and the honest accounting of what it *didn't* catch.
- **Safety reasoning as engineering.** Blast-radius analysis, privilege separation, containment verbs — treated as systems design, not compliance. Candidates who treat safety questions as checkbox exercises read as junior here, regardless of skill.

## The round that decides

The open-ended systems discussion ("design an agent that does X; now the model misbehaves; now scale it"). It's not testing the design — it's testing your response to constraint changes. The senior pattern: pause, re-scope ("the constraint changed from latency to containment, which flips two earlier decisions"), redesign incrementally.

## What sinks candidates here

- **Depth theater.** Citing papers you can't defend two questions deep — labs specifically probe this. One paper, deeply (its method, its trade-offs, when it's the wrong tool) beats five name-dropped.
- **Treating the interviewer as a gate.** Lab panels are collaborative — they're imagining working with you on the hard problem in front of you. Defend your view when you believe it, with "here's what would change my mind."
- **Not knowing their actual work.** You should be able to discuss the lab's published artifacts (models, systems papers, safety work) with specifics. The interview assumes you chose *them* — act like it.

## Prepare

- Your one paper, deeply.
- Your one novel failure story (found a bypass, discovered a drift mode, caught a subtle eval gap).
- Their model line's specifics — capabilities and limits — from the primary sources (all in [`LAST_VERIFIED.md`](../../../LAST_VERIFIED.md)).
