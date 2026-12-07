# Exercise 01: Tokenizer Basics (BPE-Style Merge Counting)

> **Level:** BEG · **Time:** 25 min · Tests: loops, dict manipulation, and whether you understand *why* tokenization is economics, not string splitting.

## The problem

Real BPE learns merges by repeatedly finding the most frequent adjacent pair. Implement the core loop: given a list of words (as symbol sequences) and a merge budget, apply the highest-frequency adjacent-pair merge that many times.

```python
from collections import Counter

def merge_stats(corpus: list[list[str]]) -> Counter:
    """Count adjacent symbol pairs across the whole corpus."""
    pairs = Counter()
    for word in corpus:
        for a, b in zip(word, word[1:]):
            pairs[(a, b)] += 1
    return pairs

def apply_merge(corpus: list[list[str]], pair: tuple[str, str]) -> list[list[str]]:
    """Replace every adjacent occurrence of `pair` with its concatenation."""
    merged = []
    for word in corpus:
        out, i = [], 0
        while i < len(word):
            if i + 1 < len(word) and (word[i], word[i + 1]) == pair:
                out.append(word[i] + word[i + 1])
                i += 2          # consume both symbols
            else:
                out.append(word[i])
                i += 1
        merged.append(out)
    return merged

def bpe(corpus: list[list[str]], budget: int) -> list[list[str]]:
    for _ in range(budget):
        pairs = merge_stats(corpus)
        if not pairs:
            break
        corpus = apply_merge(corpus, pairs.most_common(1)[0][0])
    return corpus

# --- self-test ---
corpus = [list("low"), list("low"), list("lower"), list("newest")]
out = bpe(corpus, 3)
assert out[0] == ["low"] and out[1] == ["low"]      # merges: lo -> low -> lowe
assert out[2] == ["lowe", "r"]                        # 3rd merge caught 'low'+e
assert out[3] == list("newest")                       # no pair reaches count 2
print("all asserts passed")
```

**Complexity:** each merge pass is O(total symbols); with budget B, overall O(B · N). Real tokenizers precompute merges offline once — which is the point of the exercise's economics framing: the merge table ships with the model.

## What the interviewer is testing

1. Can you count *adjacent* things correctly (the `zip(word, word[1:])` and the skip-2 on merge — the classic off-by-one)?
2. Do you know why BPE exists (open vocabulary: rare words become compositions of frequent subwords, keeping embedding tables bounded)?

## The follow-up you'll get

"Your tokenizer's output length varies by language — why does that matter?" → Token count is cost and latency: the same sentence costs ~1.3–2× more tokens in some scripts than English, so per-user pricing and context budgets are language-sensitive. Tie it to tokenizer-driven prompt engineering (count before you send) and you've connected the exercise to production.
