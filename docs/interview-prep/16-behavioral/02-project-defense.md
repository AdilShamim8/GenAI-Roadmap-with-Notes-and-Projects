# Project Defense — Defending Portfolio Choices Under Pressure

> **Last verified:** 2026-12-07

The project deep-dive is where AI-engineer loops are won: the interviewer picks a project and pushes until they find the edge of your knowledge. The edge will be found — the signal is whether *you* know where it is.

## The five defenses, prepared

1. **"Why this architecture?"** Every component has an alternative you rejected; name it and the reason. "Hybrid search because product codes need exact match" beats "hybrid search is best practice." The rejections are the story: BM25 *and* dense because their failure sets are orthogonal; RRF over score fusion because rank-based fusion is robust to scale differences.
2. **"What does it cost to run?"** The number, and the levers. If your answer is a shrug, the project reads as a tutorial. Even a back-of-envelope per-1M-request figure with the pricing table you used.
3. **"How do you know it works?"** The eval story: the metric set, the golden set's composition, what regressed once and what gate now catches it. For portfolio projects this is *the* differentiator — most candidates ship features; you shipped the measurement instrument.
4. **"What breaks at 10× scale?"** Name the first wall honestly. Flat index → recall fine, latency wall; single-tenant rate limiter → the state store; evals run manually → CI gate. Knowing the next wall is the senior signal; pretending there isn't one is the junior one.
5. **"What would you do differently?"** A real answer, not "nothing." The honest one usually names a process fix: "I'd write the golden set before the pipeline, not after — I lost two weeks tuning retrieval against vibes."

## The push-back drill

Interviewers *push back on correct answers* to test composure. When challenged:

- Pause, then evaluate: "that's a real option — the trade is X vs Y" or "that works at scale Z; here's where it breaks." Treating every challenge as a fight (defensive) or as a correction (caving) both lose.
- The killer move: "You're right, that's a better choice if [condition]. I chose this because [measured reason]." Confidence with calibration.
- If you don't know: "I don't know — I'd start by [first diagnostic step]." The first-diagnostic answer converts ignorance into a process signal.

## What sinks project deep-dives

- Reciting the README. The interviewer has read it; the deep-dive is about what the README *doesn't* say.
- Blaming the stack ("LangChain was buggy"). You chose it; the senior version is "I'd re-evaluate that choice for this constraint now — here's what I learned."
- No failure story. A project with no failures means no depth, no probing, and no signal.
- Freshness gaps. If your project uses a 2024 stack and the interview is 2026, know what changed (see [`LAST_VERIFIED.md`](../../../LAST_VERIFIED.md) — provider lines moved; "I built with what was current then, and today I'd use X" is a perfectly strong answer).
