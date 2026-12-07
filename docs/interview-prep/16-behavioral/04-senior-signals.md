# Senior Signals — What Separates Mid From Senior Answers

> **Last verified:** 2026-12-07

The same question, two levels, different answers. The pattern: mid answers *name the technique*; senior answers *name the technique, the trade it made, and the number that decided it*.

## Five questions, two levels

### "Your RAG system's answers got worse. What do you do?"

- Mid: "I'd check the retrieval — chunking, embedding model, maybe add a re-ranker."
- Senior: "First: what does 'worse' mean, and since when? I'd pull the eval delta — if context recall dropped, it's retrieval (what changed in the corpus or the chunker); if recall holds but faithfulness dropped, it's generation (a prompt or model change). The eval tells me which half of the system to debug before I touch anything."

### "Should we use multi-agent?"

- Mid: "Multi-agent is powerful for complex tasks."
- Senior: "Only if a specific trigger forces it: context isolation, wall-clock parallelism, or permission separation. Otherwise a single agent with tools wins — fewer failure modes, one context to debug. Multi-agent is not an upgrade; it's a different tool with overhead."

### "How do you keep costs down?"

- Mid: "Use smaller models and cache where possible."
- Senior: "Caching first (50-90% on cached input, trivial effort), routing second (50-80% on simple queries, needs an eval gate per route), then sub-task right-sizing. Levers compose multiplicatively. And we measure cost per *resolved outcome* — a cheap model that doubles retries is the expensive one."

### "The model refuses a legitimate request."

- Mid: "Adjust the prompt or try another model."
- Senior: "I want a taxonomy first: safety refusal (the model's boundaries — prompt-level work can help), format refusal (the model couldn't satisfy a schema — structured outputs fix it), or instruction conflict (two rules fighting — rewrite the rules). Same symptom, three different fixes. Then I'd check the refusals in the golden set — a refusal *rate* is an eval metric, so it's trended, not discovered."

### "An agentic workflow the team loves costs $3/request. Fix it."

- Mid: "Try a cheaper model and see if quality holds."
- Senior: "Before touching the model: where does the $3 go? Trace-level cost attribution usually shows one step — a long-context call that could be a 20-line distilled state object, a loop that runs twice as often as designed. Fix the structure first, tier down second, and set a cost SLO so the regression is caught by CI instead of a surprise invoice."

## The meta-patterns

1. **Diagnose before prescribing** — every senior answer starts by narrowing the problem space.
2. **The trade-off is always named** — "X, at the cost of Y" appears in every answer.
3. **A number anchors it** — even an approximate one, honestly labeled.
4. **The system view** — answers connect the question to evals, CI, cost, and the on-call pager.
5. **Restraint** — "I wouldn't do that yet" is a senior answer; doing something to look busy is not.
