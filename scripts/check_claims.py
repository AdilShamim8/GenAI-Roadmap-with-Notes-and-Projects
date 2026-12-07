#!/usr/bin/env python3
"""Check every source URL in LAST_VERIFIED.md.

Part of the monthly re-verification protocol (see LAST_VERIFIED.md).
Probes each URL with a browser User-Agent. Domains that answer
403/405/429/503 are counted as alive: they block automated clients but
the host resolved and answered, which is what the audit cares about.

Usage:
    python scripts/check_claims.py [--verbose]

Exit codes: 0 = all sources alive, 1 = at least one dead source,
2 = LAST_VERIFIED.md not found or contains no claim rows.
"""
from __future__ import annotations

import argparse
import re
import ssl
import sys
import urllib.request
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
CLAIMS_FILE = REPO_ROOT / "LAST_VERIFIED.md"
USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)
# A response from these means "alive but blocking bots", not "dead".
ALIVE_DESPITE_STATUS = {403, 405, 429, 503}
REDIRECTS = {301, 302, 303, 307, 308}


def claim_urls() -> list[tuple[int, str, str]]:
    """Return (line_number, url, claim_snippet) for every table row with a URL."""
    rows: list[tuple[int, str, str]] = []
    for n, line in enumerate(CLAIMS_FILE.read_text(encoding="utf-8").splitlines(), 1):
        if not line.startswith("|"):
            continue
        match = re.search(r"https?://[^\s|]+", line)
        if match:
            rows.append((n, match.group(0).rstrip(").,;"), line[:100]))
    return rows


def probe(url: str) -> tuple[int, str]:
    """Return (status, detail) for one URL. status 0 means unreachable."""
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "*/*"}
    )
    try:
        with urllib.request.urlopen(request, timeout=20) as response:
            return response.status, response.geturl()
    except urllib.error.HTTPError as error:
        return error.code, url
    except Exception as error:  # noqa: BLE001 - report any transport failure
        return 0, str(error)[:90]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--verbose", action="store_true", help="log every URL")
    args = parser.parse_args()

    if not CLAIMS_FILE.exists():
        print(f"ERROR: {CLAIMS_FILE} not found", file=sys.stderr)
        return 2

    rows = claim_urls()
    if not rows:
        print(f"ERROR: no claim rows found in {CLAIMS_FILE}", file=sys.stderr)
        return 2

    dead: list[tuple[int, str, str]] = []
    for line_no, url, snippet in rows:
        status, detail = probe(url)
        alive = status in ALIVE_DESPITE_STATUS or status in REDIRECTS or status == 200
        if args.verbose:
            state = "alive" if alive else "DEAD"
            print(f"L{line_no:>3} {status:>3} {state:>5} {url}")
        if not alive:
            dead.append((line_no, url, detail))

    print(f"\n{len(rows)} claim URLs checked; {len(dead)} dead")
    for line_no, url, detail in dead:
        print(f"  DEAD L{line_no}: {url}")
        print(f"       transport: {detail}")
    print("Next step: re-source or drop each dead claim, then bump its date.")
    return 1 if dead else 0


if __name__ == "__main__":
    raise SystemExit(main())
