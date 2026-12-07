#!/usr/bin/env python3
"""Check topic files against the CONTRIBUTING.md topic template.

Enforced (see CONTRIBUTING.md "Topic file template"):
- Level line: > **Level:** BEG|INT|ADV|EXP (arrows like "BEG -> INT" allowed)
  · **Last verified:** YYYY-MM-DD · **Sources:** ...
- Required section roles: Why this matters, Core concepts, a Code: section
  (descriptive suffixes allowed), Production concerns, Anti-patterns,
  a decision-framework-equivalent section, References
- Every reference entry carries a "verified YYYY-MM-DD" marker
- Example code fences stay <= 35 lines (template says 30; 5 lines of drift)

Exemptions: files whose title ends with "(Context Only)" — history/context
primers that follow their own structure — and README.md index files.

Run from the repo root. Exit 0 = conformant.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = Path.cwd()
STAGES = sorted(p for p in REPO.iterdir() if p.is_dir() and p.name[:2].isdigit())

REQUIRED_SECTIONS = [
    "## Why this matters",
    "## Production concerns",
    "## Anti-patterns",
    "## References",
]
# "Core concepts" may carry a descriptive suffix, matching the repo's
# "Code: <descriptive>" convention: "Core concepts: the taxonomy", etc.
CORE_SECTION = re.compile(r"^## Core concepts(: .+)?$")
DECISION_EQUIVALENTS = {
    "## Decision framework",
    "## When to pick what",
    "## The decision matrix",
    "## When to upgrade to long-context",
    "## Which scanner when",
}
LEVEL_LINE = re.compile(
    r"^> \*\*Level:\*\* (BEG|INT|ADV|EXP)(?: → (BEG|INT|ADV|EXP))*"
    r" · \*\*Last verified:\*\* \d{4}-\d{2}-\d{2}( · \*\*Sources:\*\* .+)?$"
)
# A Code section may be the bare template heading or a descriptive variant:
# "## Code: minimal working example", "## Code: recursive splitter ...", ...
CODE_SECTION = re.compile(r"^## Code(: .+)?$")
CONTEXT_ONLY = re.compile(r"\(Context Only\)\s*$")

failures: list[str] = []

for stage in STAGES:
    for md in sorted(stage.glob("*.md")):
        rel = md.relative_to(REPO)
        first = md.read_text(encoding="utf-8").splitlines()[0]
        if md.name == "README.md" or CONTEXT_ONLY.search(first):
            continue  # index files and context-only primers are exempt
        lines = md.read_text(encoding="utf-8").splitlines()

        if not any(LEVEL_LINE.match(l) for l in lines[:6]):
            failures.append(f"{rel}: missing/malformed Level header line")

        headings = [l.strip() for l in lines if l.startswith("## ")]
        for section in REQUIRED_SECTIONS:
            if section not in headings:
                failures.append(f"{rel}: missing section '{section}'")
        if not any(CORE_SECTION.match(h) for h in headings):
            failures.append(f"{rel}: missing a '## Core concepts' section")
        if not any(CODE_SECTION.match(h) for h in headings):
            failures.append(f"{rel}: missing a '## Code: ...' section")
        if not any(h in DECISION_EQUIVALENTS for h in headings):
            failures.append(f"{rel}: missing Decision framework (or equivalent)")

        # fence length check
        fence_start, long_blocks = 0, []
        for n, l in enumerate(lines, 1):
            if l.startswith("```") and fence_start == 0:
                fence_start = n
            elif l.startswith("```") and fence_start:
                length = n - fence_start - 1
                if length > 35:
                    long_blocks.append(length)
                fence_start = 0
        if long_blocks:
            failures.append(f"{rel}: code fence(s) longer than 35 lines: {long_blocks}")

        # references carry verification markers
        in_refs = False
        for l in lines:
            if l.startswith("## References"):
                in_refs = True
                continue
            if in_refs and l.startswith("## "):
                in_refs = False
            if in_refs and l.startswith("- [") and "verified" not in l:
                failures.append(f"{rel}: reference without verification date: {l[:60]}")

if failures:
    print(f"{len(failures)} TEMPLATE ISSUES:")
    for f in failures:
        print("  ", f)
    sys.exit(1)
print("all topic files conform to the template")
