# Exercise 09: Rate Limiter (Token Bucket)

> **Level:** INT · **Time:** 25 min · Tests: concurrency fundamentals via the token bucket — the actual algorithm behind provider 429 behavior.

## The problem

Implement a token-bucket rate limiter: capacity C, refilled at rate R tokens/second. `allow()` returns whether a request fits and consumes a token.

```python
import time

class TokenBucket:
    def __init__(self, capacity: int, refill_per_sec: float) -> None:
        self.capacity = capacity
        self.tokens = float(capacity)
        self.rate = refill_per_sec
        self._last = time.monotonic()

    def _refill(self) -> None:
        now = time.monotonic()
        self.tokens = min(self.capacity,
                          self.tokens + (now - self._last) * self.rate)
        self._last = now

    def allow(self, n: int = 1) -> bool:
        self._refill()
        if self.tokens >= n:
            self.tokens -= n
            return True
        return False                      # no blocking: caller decides (retry?)

    def retry_after(self, n: int = 1) -> float:
        """Seconds until n tokens are available (for Retry-After headers)."""
        self._refill()
        if self.tokens >= n:
            return 0.0
        return (n - self.tokens) / self.rate

# --- self-test ---
b = TokenBucket(capacity=5, refill_per_sec=10.0)
assert [b.allow() for _ in range(5)] == [True] * 5   # burst drains bucket
assert b.allow() is False                             # exhausted
assert b.retry_after() <= 0.11                        # ~0.1s at 10/s
time.sleep(0.25)                                      # refill window
assert b.allow() is True
# burst-then-sustain: capacity is the burst, rate is the sustained pace
b2 = TokenBucket(capacity=2, refill_per_sec=1.0)
assert [b2.allow() for _ in range(2)] == [True, True]
assert b2.allow() is False
print("all asserts passed")
```

**Complexity:** O(1) per call — lazy refill (no timer thread): compute elapsed × rate on each check. The design choice interviewers want to hear: **allow is non-blocking**; the caller decides to retry, return 429, or degrade.

## What the interviewer is testing

1. Lazy vs. scheduled refill (lazy: no background thread, no clock drift bugs).
2. Burst vs. sustained semantics: capacity is the burst size, rate the long-run pace — that's why provider limits feel different under bursts.

## The follow-up you'll get

"How does this map to provider 429s?" → Client side: exponential backoff with jitter (thundering-herd avoidance), respect `Retry-After`; server side: per-key buckets. The failure story to have: synchronized retries after a provider blip — everyone retries at the same moment and the second wave of 429s is *self-inflicted* (`08-production/04-failure-mode-taxonomy.md`, rate-limit row).
