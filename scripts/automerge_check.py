"""May this pull request merge by itself? (docs/AI_TEAM.md → Down, T-09)

Run by .github/workflows/auto-merge.yml on pull requests labelled `manager` (the Manager's own changes). Only
what the Manager may do alone (CLAUDE.md → Your options) merges without the owner; everything else waits for
a review. Standard library only.

    allowed   control/portfolio.yaml, control/research.yaml, control/evolution.yaml, control/jobs/,
              research/, knowledge/, formations/, results/, docs/PARTNER.md, Z_Communication/tradelab/,
              `DRAFT - TL-M<n>.md` (the partner draft; the owner sends it),
              strategies/<family>/v<N>.tsf.yaml added (a new version or family; never a changed or deleted one:
              versions are immutable), strategies/<family>/CHANGELOG.md, TODO.md, IDEAS.md
    never     everything else: the owner's files (control/safety.yaml, control/agents.yaml, control/symbols.yaml,
              control/bot.yaml, .env), all code (src/, tests/, scripts/), .github/, CLAUDE.md, docs/ but PARTNER.md

    git diff --name-status origin/main...HEAD | python scripts/automerge_check.py
prints `ok=true|false` and `why=...` (the first path that needs the owner).
"""
from __future__ import annotations

import re
import sys

ALLOWED = (re.compile(r"control/(portfolio|research|evolution)\.yaml"), re.compile(r"control/jobs/.+"),
           re.compile(r"(research|knowledge|formations|results)/.+"), re.compile(r"docs/PARTNER\.md"),
           re.compile(r"Z_Communication/tradelab/.+"), re.compile(r"strategies/[a-z0-9_]+/CHANGELOG\.md"),
           re.compile(r"(TODO|IDEAS)\.md"), re.compile(r"DRAFT - TL-M\d+\.md"))
NEW_VERSION = re.compile(r"strategies/[a-z0-9_]+/v\d+\.tsf\.yaml")


def check(name_status: str) -> tuple[bool, str]:
    """(ok, why) for a `git diff --name-status` listing."""
    seen = 0
    for ln in name_status.splitlines():
        parts = ln.split("\t")
        if len(parts) < 2:
            continue
        status, paths = parts[0], parts[1:]
        for path in paths if status.startswith("R") else paths[-1:]:
            seen += 1
            if NEW_VERSION.fullmatch(path):
                if status != "A":
                    return False, f"{path}: a strategy version is never changed, moved or deleted ({status})"
                continue
            if not any(rx.fullmatch(path) for rx in ALLOWED):
                return False, f"{path}: needs the owner (CLAUDE.md → Your options)"
    if not seen:
        return False, "no changed files"
    return True, f"{seen} path(s), all the Manager's own"


def main() -> int:
    ok, why = check(sys.stdin.read())
    print(f"ok={'true' if ok else 'false'}")
    print(f"why={why}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
