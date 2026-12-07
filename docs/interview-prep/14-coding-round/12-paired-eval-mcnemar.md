# Exercise 12: Paired Eval Test (McNemar)

> **Level:** ADV · **Time:** 30 min · Tests: statistics you can actually run — the code behind "is prompt B *really* better?"

## The problem

Two prompts ran on the same N golden cases, each with pass/fail. Implement McNemar's test on the paired outcomes and report whether the difference is significant.

```python
from math import comb

def mcnemar(a: list[bool], b: list[bool]) -> dict:
    """Exact McNemar on paired binary outcomes (same cases, same order)."""
    if len(a) != len(b):
        raise ValueError("paired outcomes must align case-by-case")
    n00 = sum(1 for x, y in zip(a, b) if not x and not y)  # both fail
    n01 = sum(1 for x, y in zip(a, b) if not x and y)      # B fixes A's miss
    n10 = sum(1 for x, y in zip(a, b) if x and not y)      # B breaks A's pass
    n11 = sum(1 for x, y in zip(a, b) if x and y)          # both pass
    n = n01 + n10                       # only DISCORDANT pairs carry signal
    p = sum(comb(n, i) for i in range(0, min(n01, n10) + 1)) / 2**n \
        if n else 1.0
    p = min(1.0, 2 * p)                 # two-sided
    return {"n01_b_wins": n01, "n10_a_wins": n10, "p_value": p,
            "significant_at_0.05": p < 0.05}

# --- self-test ---
a = [True] * 30 + [False] * 20      # 50 cases
b = a[:]                            # copy, then B fixes 8 of A's failures
fixed = [i for i, x in enumerate(a) if not x][:8]
for i in fixed:
    b[i] = True
res = mcnemar(a, b)
assert res["n01_b_wins"] == 8 and res["n10_a_wins"] == 0
assert res["p_value"] < 0.01                        # 8:0 discordance is decisive
res2 = mcnemar(a, a)
assert res2["p_value"] == 1.0 and res2["significant_at_0.05"] is False
try:
    mcnemar([True], [True, False])
    assert False
except ValueError:
    pass
print("all asserts passed")
```

**Complexity:** O(n) counts; the exact binomial two-sided p is O(min(n01, n10) · n) — trivial at interview scale; chi-square with continuity correction is the large-n approximation. Why discordant-only: pairs where both pass or both fail carry no information about a difference — the test's entire power comes from the off-diagonal.

## What the interviewer is testing

1. Do you know "85% vs 82%" needs a paired test on the *same* cases — and that seed replication addresses generation noise on top of it (`07-evals/06-statistical-rigor.md`)?
2. Can you code the contingency table without off-by-ones?

## The follow-up you'll get

"Scores aren't binary — they're 1-5 rubric scores." → Wilcoxon signed-rank on the paired differences; and if the judge adds noise, calibrate the judge first (κ) or its variance pollutes the comparison — the full stack is: same dataset, multiple seeds, paired test, effect size.
