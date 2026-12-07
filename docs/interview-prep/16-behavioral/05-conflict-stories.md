# Conflict Stories — Disagreements About Architecture, Quality, and Shipping

> **Last verified:** 2026-12-07

GenAI teams generate predictable conflicts: build-it-ourselves vs. platform, ship-now vs. eval-gate-it, agent-everything vs. boring-pipeline. Your conflict story is graded on process, not on who won.

## The three conflicts worth preparing

1. **The eval-gate conflict.** "The PM wants to ship Tuesday; I want the golden set first." The strong resolution isn't winning — it's negotiating the *risk boundary*: ship Tuesday *behind* a flag with the eval running on production traffic and a rollback threshold. You got velocity, they got safety, and the disagreement became a gate. This is the GenAI conflict — prepare it with real numbers.
2. **The framework conflict.** "The team lead wants the big framework; I think composable primitives fit our failure modes." Senior version: prototype both against the *same* eval for a week — decide on evidence, and the loser's ideas get absorbed into the winner. What loses the signal: "I was right" — even when you were.
3. **The scope conflict.** "Sales promised a feature that requires the agent to take payments." The answer that lands: escalate the *blast radius*, not the people — "we can demo that in a week; we can make it safe in a quarter" with the incident-cost math. Restraint fights are won with numbers, not adjectives.

## The structure that reads well

- **The stake, not the antagonist.** "We were shipping an agent with write access to billing, and I thought the guardrails were too thin" — never "my PM kept pushing garbage."
- **Your actual moves.** What you wrote (the doc, the eval, the demo), who you talked to (1:1 before the meeting), what you conceded — *especially* what you conceded.
- **The resolution mechanism.** Data, prototype, or escalation — some *process* decided, not seniority or volume.
- **The aftermath.** Did the relationship survive? The best stories end with the other person either vindicated ("they were right, and here's what I changed in my process") or converted ("the eval numbers convinced them, and they now own the gate").

## What kills conflict stories

- Winning too completely. Zero concessions reads as bulldozing; panels infer the narrator is the problem.
- The strawman. "They just didn't understand" — the interviewer wonders what you didn't understand about them.
- Fiction. Conflict stories get probed two layers deeper than you prepared ("what did *they* think the risk was?"). Fabrication collapses at that depth — use a real, smaller story over an invented, dramatic one.
- GenAI-specific tell: blaming "the model" as an antagonist. The model is weather; the story is about how you built for it.
