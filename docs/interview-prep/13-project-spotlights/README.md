# Project Spotlights — Presenting the Portfolio

> **Last verified:** 2026-12-07

How to present each of the 15 portfolio projects in interviews. Each spotlight assumes you've built (or can walk) the project: it covers the 30-second pitch, the signal the project sends, the architecture to draw from memory, the three hardest follow-ups with strong answers, the numbers to know cold, a failure story, and what *not* to say.

## How to use these files

1. **Pick 3, not 15.** A resume carries three projects with depth, not fifteen with slogans. Choose by target role: RAG-heavy roles lead with 02 + 11; agent roles with 05 + 13; production roles with 08 + 09 + 15.
2. **Rehearse the pitch out loud.** The 30-second pitch is a spoken artifact; reading it silently is not rehearsal.
3. **Prepare the failure story before the success story.** Interviewers probe failure; candidates with a real, specific, fixed failure story pass the probe.

## The files

| Project | Spotlight | Signals for |
|---------|-----------|-------------|
| 01 Structured output extractor | [01](./01-structured-output-extractor.md) | Junior/mid: typed contracts, evals-first habits |
| 02 Hybrid RAG over Notion | [02](./02-hybrid-rag-over-notion.md) | RAG roles: retrieval diagnosis, fusion, ragas |
| 03 MCP server for Postgres | [03](./03-mcp-server-for-postgres.md) | Integration roles: tool design, safety boundaries |
| 04 Computer-use data entry | [04](./04-computer-use-data-entry-agent.md) | Judgment: when pixels are the wrong tool |
| 05 Multi-agent research pipeline | [05](./05-multi-agent-research-pipeline.md) | Agent roles: orchestration, drift, soft failures |
| 06 Realtime voice assistant | [06](./06-realtime-voice-assistant.md) | Voice roles: latency budget, barge-in |
| 07 Eval-driven prompt refinement | [07](./07-eval-driven-prompt-refinement.md) | Evals-heavy roles: measurement discipline |
| 08 Cost-optimized routing proxy | [08](./08-cost-optimized-routing-proxy.md) | Production: cost as architecture |
| 09 Self-hosted Llama deployment | [09](./09-self-hosted-llama-deployment.md) | Infra roles: serving, quantization, breakeven |
| 10 Agent with episodic memory | [10](./10-agent-with-episodic-memory.md) | Agent roles: memory mechanics, poisoning |
| 11 GraphRAG over a codebase | [11](./11-graphrag-over-codebase.md) | Advanced RAG: query fit, index cost |
| 12 Red-teaming harness | [12](./12-red-teaming-harness.md) | Safety roles: probes, blast radius |
| 13 Long-horizon research agent | [13](./13-long-horizon-research-agent.md) | Staff-level: checkpoints, budgets, drift |
| 14 Multimodal support agent | [14](./14-multimodal-customer-support-agent.md) | Product roles: escalation design, PII |
| 15 Incident response autopilot | [15](./15-incident-response-autopilot.md) | Staff-level: containment, human gates |

## The pattern across all 15

Every strong project presentation shares five moves: a number in the first sentence (tests, metrics, cost); the *hard* design decision, not the feature list; the failure story with its fix; the trade-off you consciously made; and the honest boundary ("here's where this design stops working"). Interviewers hire the reasoning, not the stack.
