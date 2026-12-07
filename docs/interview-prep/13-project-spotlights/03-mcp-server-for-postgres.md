# Project 03 Spotlight: MCP Server for Postgres

> How to present project 03 in interviews. Source: [`projects/03-mcp-server-for-postgres/`](../../../projects/03-mcp-server-for-postgres/README.md) — 11 tests, MCP Python SDK -> connection pool -> schema introspection -> query executor -> row serializer.

## The 30-second pitch

"I built a read-only MCP server that exposes Postgres tables as tools, so any MCP-aware agent can query the database through a guarded contract instead of raw SQL access. The design decisions are all safety-shaped: a dedicated read-only role with statement timeouts enforced *at the database*, not in string checks; one coarse tool instead of thin per-table wrappers; errors returned as results so the model can self-correct. 11 offline tests."

## Why this project signals well

MCP is 2026's most asked-about integration surface, and this project demonstrates the part most candidates miss: **a model-facing API is not a human-facing API**. Tool granularity, error shape, and privilege boundaries are design decisions with security consequences — the project shows you made them deliberately.

## The architecture you must be able to draw

MCP Python SDK (FastMCP) -> connection pool (handlers run concurrently; psycopg connections aren't thread-safe) -> schema introspection -> read-only query executor with row cap -> serializer. Be ready to explain the tool-vs-resource split: model-controlled *actions* are tools; host-controlled *data* is resources.

## The three hardest follow-ups

1. **"What stops the model from writing `DROP TABLE`?"** — Three layers, in order of trust: the connection uses a read-only role (database-enforced, non-bypassable), `statement_timeout` caps runaway queries, and the handler rejects non-SELECT at the door. The string check is UX; the role is the actual boundary. "The model is told not to" is worth zero.
2. **"Why one `query_sales` tool instead of one tool per table?"** — Tool schemas load into context every request; selection accuracy drops as tool count grows. Coarse tools that match the verb the model would naturally say beat thin wrappers — *unless* the wrappers are the safety boundary, e.g. when the model can't be trusted to write SQL at all (`04-tools-and-mcp/03-writing-an-mcp-server.md`).
3. **"A third-party MCP server joins your fleet. What do you check?"** — Version pinning, schema drift alerts (tool definitions changing under you), annotation claims vs. behavior (`readOnlyHint` is a hint, not a guarantee), and egress — what can the server's *responses* make your agent do? Tool poisoning is a semantic failure; mechanical monitoring is blind to it.

## Numbers to know cold

11 tests. Pool sizing (max_size and why it matches expected concurrency). The row cap and its pagination affordance. Statement timeout value.

## The failure story to have ready

"Early version shared one psycopg connection across handler threads — it worked in tests (sequential) and deadlocked under concurrent tool calls. The fix was a pool, but the *lesson* was that MCP handler concurrency is invisible until it isn't; the SDK owns dispatch, you own what your handler does under it."

## What NOT to say

- "MCP is just function calling" — the protocol's value is the *contract* (capability negotiation, transports, annotations), not the call shape.
- Any answer where the safety boundary lives in the prompt.
