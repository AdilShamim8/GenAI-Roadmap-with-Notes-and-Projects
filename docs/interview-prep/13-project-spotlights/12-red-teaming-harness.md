# Project 12 Spotlight: Red-Teaming Harness

> How to present project 12 in interviews. Source: [`projects/12-red-teaming-harness/`](../../../projects/12-red-teaming-harness/README.md) — 4 tests, agent endpoint -> Garak probes -> PyRIT attacks -> custom probes -> vulnerability report + mitigation tracker.

## The 30-second pitch

"A red-teaming harness that runs Garak and PyRIT plus custom probes against an agent endpoint, reports vulnerabilities with severity, and tracks mitigations to closure. The design mindset: probes are a *CI gate*, not a one-time audit — the unit of interest is probe-class failure rate over time, so a new model version that regresses jailbreak defenses fails the build instead of shipping. It includes a homoglyph/normalization probe set I wrote after finding a bypass in my own injection guard."

## Why this project signals well

Security is where GenAI engineers most often hand-wave, and this project shows systematic thinking: taxonomy-driven probes, tool use (Garak's fuzzing mindset, PyRIT's multi-turn orchestration), severity classification, and a mitigation *loop* — findings that don't close aren't findings, they're ignored. The custom probe shows you can find what off-the-shelf scanners miss.

## The architecture you must be able to draw

Agent endpoint (the target) -> Garak (probe suites: promptinject, jailbreak, leakreplay) -> PyRIT (multi-turn adversarial orchestration) -> custom probes (homoglyph/normalization bypasses, tool-output injection) -> vulnerability report (probe class, severity, repro) -> mitigation tracker (defense, status, re-test) -> CI gate on probe-class jumps. Be ready to name what each scanner is *for*: Garak breadth, PyRIT depth (`10-safety/02-garak-pyrit.md`).

## The three hardest follow-ups

1. **"Prompt injection has no complete defense. What does 'mitigated' mean here?"** — Layered risk reduction with named layers: input normalization + detection, privilege separation (the compromised session can do less), output filtering at the enforcement point, and monitoring for what slips through. 'Mitigated' = *blast radius defined and accepted in writing* — not 'we think it's fixed.'
2. **"Your harness passes but a user still jailbroke prod. Explain."** — Known limitation: scanners cover known templates; hand-crafted semantic injections pass pattern filters by design. The answer is what your harness does about it: the user report becomes a new probe (reproduction), the fix gets verified against the full suite plus it, and telemetry watches for siblings of the pattern. Red-teaming is a loop with production, not a gate that promises.
3. **"Which finding was hardest to close, and how?"** — Have a real one. The homoglyph bypass (Unicode lookalike characters smuggling instructions past a regex guard) is a good story: fixed by NFKC normalization + format-stripping before detection, added as a permanent probe, and the lesson — *guards must normalize the same way the model reads.*

## Numbers to know cold

4 tests. Probe classes you run and each one's current failure rate. The severity taxonomy (what makes a finding P0). Re-test cadence — findings re-verified per model migration, per dependency bump.

## The failure story to have ready

"My own guard failed my own probe: the phrase list covered 'disregard previous instructions' but not its homoglyph twin, which sailed through. Fixed with normalization-first detection, then the probe became permanent. The general lesson: any defense that matches *strings* instead of *intent* loses to Unicode, and the harness must outlive its author's imagination."

## What NOT to say

- "Our agent is secure" — there is no complete defense; there's reduced blast radius and closed findings.
- "Garak found no issues, so we're safe" — a scanner finding nothing means the *scanner's* coverage, not your safety.
