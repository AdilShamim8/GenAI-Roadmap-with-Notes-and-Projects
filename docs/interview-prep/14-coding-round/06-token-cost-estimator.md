# Exercise 06: Token Cost Estimator with Caching

> **Level:** BEG · **Time:** 20 min · Tests: arithmetic under pressure, cache economics, and whether you've internalized that prompt caching changes budgets.

## The problem

Given token counts and a price sheet, compute the cost of a request, applying a prompt-cache discount for the cached prefix and a batch discount when requested.

```python
def cost(input_toks: int, output_toks: int, in_price: float, out_price: float,
         cached_toks: int = 0, cached_price: float | None = None,
         batch: bool = False) -> float:
    """Prices are per 1M tokens. cached_toks are part of input_toks."""
    if cached_toks > input_toks:
        raise ValueError("cached exceeds input")
    if cached_price is None:
        cached_price = in_price * 0.1        # typical: cache reads ~10% of input
    uncached = input_toks - cached_toks
    c = (uncached * in_price + cached_toks * cached_price
         + output_toks * out_price) / 1_000_000
    return c * 0.5 if batch else c           # typical: batch = 50% off

# --- self-test ---
# Sheet: $2 in / $10 out per 1M (Sol-class), cached reads $0.20
base = cost(10_000, 2_000, 2.0, 10.0)
assert abs(base - 0.04) < 1e-9                    # 10k*2/1M + 2k*10/1M
cached = cost(10_000, 2_000, 2.0, 10.0, cached_toks=8_000, cached_price=0.2)
assert abs(cached - base - (8_000 * (0.2 - 2.0)) / 1_000_000) < 1e-9  # saved 90%
assert cost(10_000, 2_000, 2.0, 10.0, batch=True) == base * 0.5
try:
    cost(1_000, 0, 2.0, 10.0, cached_toks=2_000)
    assert False
except ValueError:
    pass
print("all asserts passed")
```

**Complexity:** O(1) — the exercise is correctness under unit juggling: prices per 1M, tokens raw, discounts multiplicative. The classic bug is dividing one side by 1M and not the other.

## What the interviewer is testing

1. Unit discipline (the per-1M trap) and validation of impossible inputs (cached > input).
2. Whether you know cache reads are priced ~10% of input tokens (provider-dependent, from `LAST_VERIFIED.md`'s pricing rows) — and that cache *writes* can cost more (1.25×), so caching wins on re-read frequency.

## The follow-up you'll get

"When does the cache break?" → Any change to the prefix — a timestamp in the system prompt, a per-request user name, reordered messages — invalidates everything after it. Stable prefix first, variable content last; that ordering decision is worth more than any model-tier optimization (`01-llm-calling/06-prompt-caching.md`).
