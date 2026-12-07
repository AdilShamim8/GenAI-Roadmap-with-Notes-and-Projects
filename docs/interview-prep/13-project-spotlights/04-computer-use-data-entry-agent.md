# Project 04 Spotlight: Computer-Use Data Entry Agent

> How to present project 04 in interviews. Source: [`projects/04-computer-use-data-entry-agent/`](../../../projects/04-computer-use-data-entry-agent/README.md) — 7 tests, stack: Anthropic computer use, browser automation.

## The 30-second pitch

"Legacy CRM, no API — the only interface is pixels. I built a computer-use agent that reads a spreadsheet and enters contacts into the CRM: screenshot -> reason -> click -> type -> verify -> next row. The engineering that made it not-a-toy is all contract-reintroduction: fixed viewport so the model's coordinates mean something, wait-for-idle before acting, post-action screenshot diffs to verify the click landed, and a row-level checkpoint so a failure at row 40 doesn't redo rows 1-39. 7 tests."

## Why this project signals well

Computer use is the most *brittle* agent pattern, and demonstrating that you know exactly why — pixels have no contract — plus the mitigation kit, shows mature engineering judgment. It also proves you can decide *against* the sexy tool: the best answer includes when this project should have used a DOM agent or plain Playwright instead.

## The architecture you must be able to draw

Spreadsheet -> Claude Agent SDK (computer use) -> screenshot at fixed 1280×800 -> action (click/type) -> wait-for-network-idle -> post-action verification (screenshot diff) -> row checkpoint -> next row. Be ready to name the "where" problem (visual localization under theme/resolution shifts) and the "when" problem (the model can't tell loading from done from error without explicit signals).

## The three hardest follow-ups

1. **"Why not just use Selenium?"** — If the flow is deterministic, script it — no LLM in the loop, that's the right answer and you should say it first. Computer use earns its keep only when the flow *isn't* deterministic: changing layouts, unknown page states, exception paths a script can't enumerate. My spreadsheet-to-CRM case has both: known flow (script the 90%) plus unknown exceptions (agent handles the 10%). The capability ladder: API > DOM > pixels (`04-tools-and-mcp/04-computer-use.md`).
2. **"How do you stop a runaway agent from re-entering a row 500 times?"** — Iteration cap per row, duplicate-detection on the CRM state before typing (search-before-create), and a kill switch at the batch level. The design rule: in a system with side effects, *verify before act*, not act-then-check.
3. **"A UI redesign broke it. What's your detection and recovery story?"** — Detection: the post-action screenshot diff fails (page didn't reach expected state). Recovery: row checkpoint + resume-from-row means the blast radius is one row, and the diff output feeds the alert. The honest part: pixel agents *will* break on redesigns; budget for it or don't ship it.

## Numbers to know cold

7 tests. The fixed viewport dimensions and why (coordinate stability). The verify-act ratio — how many of the agent's steps are verification vs. action (a good agent is mostly verification).

## The failure story to have ready

"The CRM's save confirmation rendered below the fold — the agent's screenshot didn't include it, so it couldn't tell 'saved' from 'validation error' and re-entered rows. Fixed with a scroll-to-confirm step before the diff. The general lesson: every state the agent must distinguish needs to be *in the frame*."

## What NOT to say

- "It works like a human" — it doesn't; it works like a very fast, very literal intern with no common sense, and your design should admit that.
- Any framing where computer use is the first tool you reach for.
