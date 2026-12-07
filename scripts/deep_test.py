#!/usr/bin/env python3
"""Deep repo tester: internal links, JSONL data, TOML, mermaid, structure.

Checks (all offline, no network):
1. Every relative markdown link resolves to an existing file.
2. Every #anchor link points at a real heading in the target file.
3. Every .jsonl file parses line-by-line as JSON.
4. Every pyproject.toml parses and has name/version/python deps table.
5. Every .mmd file looks like a valid mermaid flowchart (header + edges).
6. Every src/ python file compiles (py_compile), tests excluded from md checks.

Prints FAIL lines; exit 1 if anything fails. Run from the repo root.
"""
from __future__ import annotations

import json
import re
import sys
import tomllib
from pathlib import Path

REPO = Path.cwd()
failures: list[str] = []


def fail(check: str, detail: str) -> None:
    failures.append(f"{check}: {detail}")


def slugify(heading: str) -> str:
    """GitHub-style anchor slug."""
    text = heading.strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)  # drop punctuation (unicode word chars kept)
    return re.sub(r"\s+", "-", text)


def headings_of(md: Path) -> set[str]:
    found = set()
    in_fence = False
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if line.startswith("#"):
            found.add(slugify(line.lstrip("#")))
    return found


def check_markdown_links() -> None:
    for md in REPO.rglob("*.md"):
        if ".git" in md.parts or "node_modules" in md.parts:
            continue
        text = md.read_text(encoding="utf-8")
        # inline + reference links: [label](target) with target not starting http
        for m in re.finditer(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", text):
            target = m.group(1)
            if target == "url":
                continue  # template placeholder in CONTRIBUTING's reference example
            if target.startswith(("http://", "https://", "mailto:", "#")):
                if target.startswith("#"):
                    anchor = slugify(target[1:])
                    if anchor not in headings_of(md):
                        fail("anchor", f"{md.relative_to(REPO)} -> missing '#{target[1:]}'")
                continue
            target = target.split("#", 1)
            rel = target[0]
            anchor = target[1] if len(target) == 2 else None
            if not rel:
                continue  # pure anchor handled above
            dest = (md.parent / rel).resolve()
            if not dest.exists():
                fail("link", f"{md.relative_to(REPO)} -> {rel} (file missing)")
                continue
            if anchor:
                if dest.suffix != ".md":
                    continue
                if slugify(anchor) not in headings_of(dest):
                    fail("anchor", f"{md.relative_to(REPO)} -> {rel}#{anchor} (heading missing)")


def check_jsonl() -> None:
    for f in REPO.rglob("*.jsonl"):
        if ".git" in f.parts:
            continue
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                json.loads(line)
            except json.JSONDecodeError as e:
                fail("jsonl", f"{f.relative_to(REPO)}:{n} {e}")


def check_toml() -> None:
    for f in REPO.rglob("*.toml"):
        if ".git" in f.parts:
            continue
        try:
            data = tomllib.loads(f.read_text(encoding="utf-8"))
        except tomllib.TOMLDecodeError as e:
            fail("toml", f"{f.relative_to(REPO)}: {e}")
            continue
        if f.name == "pyproject.toml":
            project = data.get("project", {})
            for key in ("name", "version", "requires-python"):
                if key not in project:
                    fail("toml", f"{f.relative_to(REPO)}: missing project.{key}")


def check_mermaid() -> None:
    for f in REPO.rglob("*.mmd"):
        if ".git" in f.parts:
            continue
        lines = [l.strip() for l in f.read_text(encoding="utf-8").splitlines()]
        # skip %% directives (init/theme) and blank lines, then require a diagram header
        body = [l for l in lines if l and not l.startswith("%%")]
        if not body:
            fail("mmd", f"{f.relative_to(REPO)}: empty diagram")
            continue
        first = body[0]
        if not re.match(r"^(flowchart|graph)\s+(TB|LR|TD|BT|RL)", first):
            fail("mmd", f"{f.relative_to(REPO)}: missing 'flowchart/graph <dir>' header")
        text = "\n".join(lines)
        if "-->" not in text and "---" not in text and "-" not in text:
            fail("mmd", f"{f.relative_to(REPO)}: no edges")


def check_python_compiles() -> None:
    for f in REPO.rglob("*.py"):
        if ".git" in f.parts or ".pytest_cache" in f.parts or "__pycache__" in f.parts:
            continue
        code = f.read_text(encoding="utf-8")
        try:
            compile(code, str(f), "exec")
        except SyntaxError as e:
            fail("py", f"{f.relative_to(REPO)}: syntax {e}")


def main() -> int:
    check_markdown_links()
    check_jsonl()
    check_toml()
    check_mermaid()
    check_python_compiles()
    if failures:
        print(f"{len(failures)} FAILURES:")
        for f in failures[:80]:
            print("  FAIL", f)
        if len(failures) > 80:
            print(f"  ... and {len(failures) - 80} more")
        return 1
    print("all deep checks passed: links, anchors, jsonl, toml, mmd, python")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
