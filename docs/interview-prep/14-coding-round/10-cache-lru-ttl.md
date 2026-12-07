# Exercise 10: Prompt Cache (LRU + TTL)

> **Level:** INT · **Time:** 25 min · Tests: cache design with two eviction dimensions — recency (LRU) and time (TTL), which is what prompt/embedding caches actually need.

## The problem

Implement a cache with a max size (evict least-recently-used) and a TTL (evict expired entries), with hit/miss stats.

```python
import time

class LRUTTLCache:
    def __init__(self, maxsize: int, ttl: float) -> None:
        self.maxsize = maxsize
        self.ttl = ttl
        self._data: dict[str, tuple[float, object]] = {}  # insertion-ordered
        self.hits = self.misses = 0

    def _purge_expired(self) -> None:
        now = time.monotonic()
        expired = [k for k, (ts, _) in self._data.items() if now - ts > self.ttl]
        for k in expired:
            del self._data[k]

    def get(self, key: str):
        self._purge_expired()
        if key in self._data:
            self.hits += 1
            self._data[key] = self._data.pop(key)   # move to end = mark recent
            return self._data[key][1]
        self.misses += 1
        return None

    def put(self, key: str, value) -> None:
        self._purge_expired()
        if key in self._data:
            self._data.pop(key)
        elif len(self._data) >= self.maxsize:
            self._data.pop(next(iter(self._data)))  # oldest insertion = LRU victim
        self._data[key] = (time.monotonic(), value)

# --- self-test ---
c = LRUTTLCache(maxsize=2, ttl=10.0)
c.put("a", 1); c.put("b", 2)
assert c.get("a") == 1                    # a now most-recent
c.put("c", 3)                              # evicts b (LRU), not a
assert c.get("b") is None and c.get("a") == 1 and c.get("c") == 3
assert (c.hits, c.misses) == (3, 1)   # a hit, b miss, a hit, c hit
c2 = LRUTTLCache(maxsize=5, ttl=0.05)
c2.put("x", "val")
time.sleep(0.1)
assert c2.get("x") is None                 # TTL beats LRU
print("all asserts passed")
```

**Complexity:** O(1) get/put amortized via dict ordering (Python dicts are insertion-ordered; `pop` + reinsert = move-to-end). The purge scan is O(n) on each op — fine at interview scale; a heap or lazy expiry-on-access is the production answer at scale.

## What the interviewer is testing

1. Two eviction policies interacting: does TTL beat LRU (yes — expired is expired)?
2. Do you track stats (hit rate is the only number that says whether the cache earns its keep)?

## The follow-up you'll get

"What's the hit rate you'd need for a prompt cache to be worth it?" → Tie to the money: cache reads at ~10% of input price means break-even at ~1.1 re-uses per prefix — but real wins come from stable, shared prefixes (system prompts, few-shot blocks) with dozens of re-reads. Mention TTL vs. prompt-cache reality: provider prompt caches expire in minutes and invalidate on *any* prefix change, so your cache key must be the stable-prefix hash, not the whole prompt (`01-llm-calling/06-prompt-caching.md`).
