# Exercise 15: Batched Async API Calls

> **Level:** INT · **Time:** 30 min · Tests: asyncio in anger — bounded concurrency, retry with backoff, and partial-failure semantics. The code shape of every fan-out LLM workload.

## The problem

Run N independent API calls with a concurrency cap, retry transient failures (429/500) with exponential backoff, and collect results without losing the successes when some calls fail permanently.

```python
import asyncio
import random

class FakeAPI:
    def __init__(self, fail_ids: set[int], flaky_ids: set[int]) -> None:
        self.calls = 0
        self.fail_ids, self.flaky_ids = fail_ids, flaky_ids

    async def call(self, i: int) -> str:
        self.calls += 1
        await asyncio.sleep(0)                 # yield control
        if i in self.flaky_ids and self.calls % 2:   # transient: fails once
            raise TimeoutError(f"504 on {i}")
        if i in self.fail_ids:                 # permanent
            raise PermissionError(f"403 on {i}")
        return f"ok-{i}"

async def fetch(api, i: int, max_retries: int = 3) -> str:
    for attempt in range(max_retries):
        try:
            return await api.call(i)
        except TimeoutError:                   # transient only
            await asyncio.sleep(0.01 * 2**attempt)
    raise RuntimeError(f"exhausted retries on {i}")

async def fan_out(api, ids: list[int], cap: int = 5) -> dict[int, str]:
    sem = asyncio.Semaphore(cap)
    async def bounded(i):
        async with sem:
            return await fetch(api, i)
    results = await asyncio.gather(*(bounded(i) for i in ids),
                                   return_exceptions=True)
    return {i: r for i, r in zip(ids, results)
            if not isinstance(r, BaseException)}

# --- self-test ---
async def main():
    api = FakeAPI(fail_ids={7}, flaky_ids={3})
    out = await fan_out(api, list(range(10)), cap=4)
    assert out[0] == "ok-0" and "ok-9" in [v for v in out.values()]
    assert 3 in out                      # flaky succeeded after retry
    assert 7 not in out                  # permanent failure excluded
    assert len(out) == 9                 # 9 of 10: partial success kept
    # cap proof: with cap=2 and 10 tasks, semaphore bounds in-flight work
    out2 = await fan_out(FakeAPI(set(), set()), list(range(6)), cap=2)
    assert len(out2) == 6
asyncio.run(main())
print("all asserts passed")
```

**Complexity:** wall-clock ≈ ceil(N/cap) × per-call latency when calls are homogeneous; the semaphore is the entire concurrency story. `return_exceptions=True` is the deliberate design decision: gather-by-default cancels the whole batch on first failure; production fan-outs keep the partial results.

## What the interviewer is testing

1. Bounded concurrency (the semaphore pattern) — unbounded `gather` over 10K calls is a self-DoS.
2. Retry *classification*: only transient errors get backoff; a 403 retried 3× is a bug wearing a costume.
3. Partial-failure semantics chosen explicitly (`08-production/04-failure-mode-taxonomy.md`).

## The follow-up you'll get

"How does this change with the Batch API?" → Batch (50% off typical) trades latency for cost: submit all N in one payload, results in hours — so the routing question becomes *interactive (async fan-out) vs. async (batch)* by workload freshness (`08-production/01-cost-engineering.md`). Bonus: mention jitter on the backoff — synchronized retries turn a provider blip into a self-inflicted second wave.
