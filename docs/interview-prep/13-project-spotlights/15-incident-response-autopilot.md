# Project 15 Spotlight: Incident Response Autopilot

> How to present project 15 in interviews. Source: [`projects/15-incident-response-autopilot/`](../../../projects/15-incident-response-autopilot/README.md) — 4 tests, alert webhook -> agent reads logs/traces -> drafts RCA -> opens remediation PR -> human review.

## The 30-second pitch

"An IR autopilot: an alert webhook wakes the agent, it pulls the relevant logs and traces, drafts an RCA with a timeline, and opens a remediation PR — with a human review gate before anything merges. The design decisions are all about *containment semantics for agents*: a kill switch that stops dispatch, quarantine by credential revocation (not by asking the agent nicely), and a recall index for delivered content — because agent incidents deliver damage that rollback can't un-deliver. 4 offline tests."

## Why this project signals well

It's the strongest senior/staff project in the portfolio: it combines production agents (observability-driven), safety engineering (the containment verbs), and the humility of a human-in-the-loop gate on side-effectful actions. It also maps directly onto the failure-mode taxonomy (`08-production/04-failure-mode-taxonomy.md`) — the interviewers' favorite cross-reference.

## The architecture you must be able to draw

Alert webhook (PagerDuty-class) -> agent: reads logs/traces (OTel span trees), correlates to the failing service, drafts RCA (timeline, blast radius, suspected root cause) -> remediation PR (proposed fix with rationale, linked RCA) -> human review gate -> merge. Safety rails around it: kill switch (dispatch), credential revocation (in-flight quarantine), recall index (delivered RCAs can be corrected), and spend caps (an agent investigating an incident can compound the incident by burning money).

## The three hardest follow-ups

1. **"The autopilot's own bug worsens the incident at 3am. Walk me through your defense in depth."** — Layered: the PR gate means no *action* lands without a human (the blast radius is drafts and reads); spend caps stop runaway investigation cost; the kill switch is one command; and the autopilot's permissions are scoped to read + propose — it cannot deploy. The answer shows you designed the *blast radius* first, the capability second.
2. **"How does it know which logs matter?"** — The alert carries service + time window; the agent walks the OTel trace tree from the failing request backward through dependencies, and pulls the deployment diff for the suspect window. The expert framing: an incident is a *causality question*, and traces are causality-shaped — log grep is the naive version.
3. **"False-positive RCAs erode trust faster than no autopilot. What keeps precision up?"** — Confidence framing in the RCA itself (evidence-linked claims, explicit uncertainty), a feedback loop (every human review verdict trains the eval set), and a threshold where it abstains ('insufficient signal, paging human with the timeline I have'). An autopilot that knows when not to conclude keeps its trust budget.

## Numbers to know cold

4 tests. The p50 time from alert to draft RCA (the metric the project lives or dies on). Review-acceptance rate of its PRs — the number that says whether it's actually useful. The spend cap per incident.

## The failure story to have ready

"First version proposed a 'fix' that reverted a config it didn't understand — the RCA read like confidence but was pattern-matching on surface symptoms (latency spike + recent deploy = blame the deploy; the real cause was an upstream provider). The fix: RCAs must link every claim to trace/log evidence, and unsupported causal claims render as hypotheses, not conclusions. The autopilot's job is evidence assembly; humans keep the judgment."

## What NOT to say

- "It fully automates incident response" — it automates *evidence assembly and first drafts*; the human gate is the feature, not a limitation.
- Any answer where the agent gets merge rights during an incident.
