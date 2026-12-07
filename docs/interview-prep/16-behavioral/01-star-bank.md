# The STAR Bank — Six Core Stories

> **Last verified:** 2026-12-07

Every behavioral loop can be covered by six stories. Each must be true, yours, specific, and end in a number or a decision.

## The six slots

1. **The production failure.** A GenAI system misbehaved in production; you diagnosed and fixed it. This is your most valuable story — rehearse it most. Structure: symptom (what users saw) → diagnosis (how you localized it — traces, evals, telemetry) → fix (the boring structural fix, not the heroic patch) → prevention (the gate that stops it recurring). A prompt changed in an unrelated deploy; a golden-set gap hid a regression; a cached prefix invalidated silently. Pick yours; own the numbers.
2. **The disagreement.** You thought the team was wrong; history judged. Technical substance, not volume: what data you brought, what you did when you lost, what happened next.
3. **The scope cut.** You shipped less to ship it right — killed a feature, narrowed an agent's blast radius, said "no RAG, structured outputs first." Restraint under deadline is the rare signal.
4. **The cross-team save.** You helped outside your lane — a shared eval harness, a debugging session on another team's pipeline. Influence without authority.
5. **The cost/quality call.** You made or defended a trade with a number attached — cost per resolved ticket vs answer quality; latency budget vs model tier.
6. **The learning arc.** A skill you acquired to unblock something real — "the tooling was wrong, so I learned evals / MCP / serving because the problem demanded it." Ends with the artifact that proves it.

## The mapping

Interviewers draw from a question pool; you draw from the bank. One question, multiple valid slots:

- "Biggest mistake?" → 1 (or 6)
- "Conflict with a teammate?" → 2
- "Ambiguity?" → 3 or 5
- "Went beyond your role?" → 4
- "Difficult trade-off?" → 5
- "Feedback that stung?" → 2 or 1

## Rules that keep stories alive

- **Two-sentence setup.** If the Situation takes longer than the Action, the story is broken.
- **"I" in the actions.** "We" through the whole story is a red flag; so is "I" for the team's work. Calibrate to your actual share.
- **The number, or the named decision.** "Improved quality" — no. "Faithfulness eval from 71% to 88% and the diff that did it" — yes.
- **No villains.** The failed intern, the clueless PM — stories that need a villain make you sound like one. The antagonist is a constraint, not a person.
