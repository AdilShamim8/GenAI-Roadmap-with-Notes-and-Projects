# Influence Without Authority — Driving Change When Nobody Reports to You

> **Last verified:** 2026-12-07

AI engineers sit at the intersection of product, data, legal, and platform — almost everything you build crosses someone else's territory. The GenAI-flavored influence story is a hiring-manager favorite because the field is new enough that *nobody* has the authority; the org chart hasn't caught up.

## The change-types GenAI engineers actually drive

1. **The eval-gate adoption.** You built the harness; now other teams should gate on it. The influence move: make their *own* numbers visible — port their golden sets into the harness and show them their before/after. Adoption follows the first regression you catch for them.
2. **The guardrail standard.** Injection defense, PII handling, tool-output validation — you wrote it for your agent; the fleet should follow. The leverage: incident math ("here's what this class of failure costs; here's the standard") plus a *reusable* implementation, not a policy doc.
3. **The de-scope save.** Killing an over-ambitious agent plan in favor of a pipeline that actually ships. The hardest influence move — you're taking away a demo someone senior loved. The winning math: blast radius × irreversibility × eval cost; offer the agent as the *roadmap*, not the launch.
4. **The model-migration discipline.** Getting the org to treat model IDs as versioned dependencies. The move: make the migration painless (config pattern, eval-gated canary) so the discipline is easier to adopt than skip.

## The mechanics that work

- **Artifacts over arguments.** A one-page doc with the incident math and the proposed gate beats any meeting performance. Write the doc, circulate it, *then* meet.
- **1:1 before the meeting.** The surprise defender is your failure mode; a two-minute heads-up converts a stakeholder from opponent to co-sponsor. Interviewers probe for this specifically.
- **Their metrics, your proposal.** Frame everything in what the other team is measured on. The eval gate is "your regression catch rate" to the PM, "your debug time" to the on-call, "your liability surface" to legal.
- **Concede real points.** Shipping *behind a flag* instead of *not shipping*; adopting their tool where it's adequate instead of building yours. Influence stories with zero concessions read as steamrolling.

## The interview version

Have one story with a name and a number: "I wrote the injection-guard standard after our own harness found the homoglyph bypass — two other teams adopted it the same quarter because it shipped as a reusable library plus a CI check, not a policy doc. The follow-up audit found zero recurrence." The sentence proves you can drive change; no adjectives needed.

## What loses the room

- Escalating first ("I told his manager") — the nuclear option before diplomacy reads as exactly that.
- The policy doc with no implementation. Nobody follows standards; everybody merges working code.
- Winning the meeting and losing the rollout — implementation follow-through is where influence stories are *actually* graded.
