# Failure Stories — Failures With Real Cost and Real Fixes

> **Last verified:** 2026-12-07

GenAI failure stories are the highest-signal behavioral content you own — this field gives everyone failures, and the difference between candidates is what the failure *taught and changed*. The formula: real cost → root cause → the structural fix → the gate that now prevents it.

## The GenAI failure catalog (pick yours, be specific)

1. **The eval-gap failure.** Shipped a prompt change that passed the sample prompts and broke a category nobody had written cases for. Fix: category-tagged golden set, per-category CI gates. "The eval was wrong, not the model" is the honest core.
2. **The unbounded agent failure.** An agent looped on an unreachable goal — cost, latency, and confidently-wrong partial outputs. Fix: iteration caps, spend caps, an escape hatch that says "insufficient evidence" instead of guessing.
3. **The silent-cache failure.** A prompt tweak in the system message invalidated the cached prefix; TTFT and cost spiked overnight and nothing errored. Fix: stable-prefix discipline, cache-hit-rate telemetry, alert on hit-rate deltas.
4. **The poisoned-context failure.** Retrieved content (a doc page, a tool output) carried instructions and the agent obeyed them. Fix: privilege separation, untrusted-data framing, tool-output validation. The story that gets you remembered in 2026 loops.
5. **The migration failure.** A model upgrade passed the evals but the new model answered *differently* — tone, verbosity, refusal rate — and users revolted. Fix: migration evals include tone/rubric dimensions and a canary, not just accuracy.
6. **The data-mix failure.** Fine-tuning data was LLM-generated with train/test leakage; evals looked great; production didn't. Fix: provenance-separated train/eval data, human-verified eval slice.

## The anatomy that works

- **Cost in the first two sentences.** Users, dollars, hours — quantified early so the story has stakes.
- **Root cause past the surface.** "The prompt was bad" is not a cause; "we had no gate, so bad prompts shipped" is. Push to the *process* cause.
- **The fix is boring and structural.** Caps, gates, telemetry, separation of privileges — the anti-heroic ending is the trustworthy one.
- **The recurrence-proof.** The specific check that now fails CI. A failure without a gate will be repeated by the next person; the interviewer is checking whether you built the gate or just apologized.

## What kills failure stories

- No cost. "It was broken and I fixed it" — stakes make it a story; without them it's a chore list.
- The blameless-villain pattern. "Due to factors outside my control..." — the failure is *yours* (even if the trigger was external, the exposure was a design choice you participated in). Own the exposure.
- The fix that's a promise. "We learned to be more careful" fails every panel; "we added a per-category gate" passes every panel.
- Picking your most dramatic un-processed failure. If it still has unresolved shame, it'll read wrong — pick one you've fully metabolized. (Interviewers can tell; they have their own.)
