"""A one-time support agent: the reports waiting in research/inbox/free/ rewritten into draft files (owner, 2026-10-09).

The free agents' older results carry their STRATEGY and FORMATION items as text (or as draft blocks); since T-64 a
draft file is imported and tested by the Lab by itself. This converts the backlog once, so nobody does it by hand:

1. `prepare(root, work)` (the Lab's side, `tradelab research harvester convert`): every inbox report with a STRATEGY
   or FORMATION item gets a job `WebHarvester/convert/<id>.md`: the instructions and the report (its TradeLab
   sections cut off). Reports without such items (brokers, costs, tools) get none. A report converted before is
   skipped.
2. `run(work)` (the agents' side, a one-shot container: `docker compose run --rm harvester python -m
   tradelab.research.convert /work`): one OpenCode agent per job, one at a time (Big Pickle, at most
   JOB_LIMIT_S, one retry), told to write each item's draft file, check it with tools/check_draft.py, and list the
   files in `results/convert-<id>.md`. It exits when no job is left; the `paused` flag stops it like the harvester.
3. The Lab's sync (research/harvester.py) imports `convert-<id>`'s drafts like any (research/intake.py, the source
   `<id>#<item>`) and appends the `## TradeLab import` section to the original inbox file, which is kept whole.
"""
from __future__ import annotations

import json
import logging
import re
import subprocess
import sys
import time
from pathlib import Path

from . import harvester as hv

log = logging.getLogger("tradelab.convert")
DIR = "convert"
PREFIX = "convert-"
JOB_LIMIT_S = 45 * 60
MAX_TRIES = 2
KINDS = re.compile(r"^##\s*\d+\s*·\s*(STRATEGY|FORMATION)\b", re.M)
CUT = re.compile(r"^## TradeLab (draft check|import)\s*$", re.M)

PROMPT = ("Read convert/{id}.md in this folder and do exactly what it says: write a draft file for each STRATEGY "
          "or FORMATION item of the old report in it (brief/how.md shows the shape), check them with "
          "tools/check_draft.py, then write results/convert-{id}.md listing the files. Do not search the web. Then stop.")


def _job(tid: str, report: str) -> str:
    return "\n".join([
        f"# Convert the earlier result `{tid}` into draft files", "",
        "TradeLab now imports and backtests every draft file by itself (brief/how.md). This report was written before "
        "that, so its STRATEGY and FORMATION items have no files yet. **Do not search the web**: work only from the "
        "report below and brief/how.md.", "",
        "1. For every STRATEGY and FORMATION item whose **Rules** are exact enough to code with the vocabulary in "
        "brief/how.md, write its draft file: `strategies/<family>/v1.tsf.yaml` or `formations/<id>.yaml`. Code the "
        "Rules **as written** (side, level, session, timeframe, symbols); every number worth testing a param, the stop "
        "and target always, with an `evolution.tune` block. An item that already has a draft block below: write that "
        "block to its file and fix what its draft check says. An item too vague to code: no file.",
        "2. Check them: `python tools/check_draft.py <your files>` must print OK for each; fix what it names.",
        f"3. Write `results/{PREFIX}{tid}.md` (that exact name), at least a few lines, in this form:", "",
        "```markdown",
        f"# {PREFIX}{tid}",
        "## 1 · STRATEGY · <the item's title, as in the report>",
        "**File:** strategies/<family>/v1.tsf.yaml",
        "## 3 · FORMATION · <title>",
        "**File:** formations/<id>.yaml",
        "## 4 · FORMATION · <title>",
        "No file: <why, in a few words>",
        "```", "",
        "Keep each item's number from the report. Then stop.", "",
        "---", "", "# The earlier report", "", report.strip(), ""])


def convertible(text: str) -> bool:
    return bool(KINDS.search(text))


def prepare(root: Path, work: Path, data: Path | None = None) -> dict:
    """A job per waiting inbox report with a STRATEGY or FORMATION item. Returns {queued, skipped}."""
    root, work = Path(root), Path(work)
    inbox = root / "research" / "inbox" / "free"
    (work / DIR).mkdir(exist_ok=True)
    done = _done(root, data)
    queued, skipped = [], []
    for p in sorted(inbox.glob("*.md")) if inbox.is_dir() else []:
        tid = p.stem
        if tid.startswith(PREFIX) or tid in done or (work / DIR / f"{tid}.md").exists():
            skipped.append(tid)
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        m = CUT.search(text)
        report = text[:m.start()] if m else text
        if not convertible(report):
            skipped.append(tid)
            continue
        (work / DIR / f"{tid}.md").write_text(_job(tid, report), encoding="utf-8")
        queued.append(tid)
    return {"queued": queued, "skipped": skipped}


def _done(root: Path, data: Path | None) -> set[str]:
    p = Path(data or Path(root) / "data") / "research" / "harvester.json"
    try:
        ledger = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    return {k[len(PREFIX):] for k in ledger if k.startswith(PREFIX)}


# ---------------- the agent's side (a one-shot container) ----------------
def _state(work: Path) -> dict:
    try:
        return json.loads((work / DIR / "state.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def run(work: Path, opencode: str = "opencode", limit_s: int = JOB_LIMIT_S) -> dict:
    """Every job in convert/, one agent at a time; returns {done, failed}. Exits when none is left."""
    work = Path(work)
    st = _state(work)
    out = {"done": [], "failed": []}
    while True:
        if hv.paused(work):
            log.info("convert: research is asleep; stopping (the jobs wait)")
            break
        jobs = sorted(p for p in (work / DIR).glob("*.md"))
        if not jobs:
            break
        job = jobs[0]
        tid = job.stem
        res = work / "results" / f"{PREFIX}{tid}.md"
        (work / "results").mkdir(exist_ok=True)
        try:
            hv._agent([opencode, "run", "-m", hv.MODEL, PROMPT.format(id=tid)], work, limit_s)
        except subprocess.TimeoutExpired:
            log.info("convert: %s took longer than %d min", tid, limit_s // 60)
        except hv.Paused:
            break
        except OSError as e:
            log.warning("convert: %s: %s", tid, e)
        t = st.setdefault(tid, {"tries": 0})
        t["tries"] += 1
        if res.exists() and res.stat().st_size >= 40:
            job.unlink()
            t["status"] = "done"
            out["done"].append(tid)
        elif t["tries"] >= MAX_TRIES:
            (work / DIR / "failed").mkdir(exist_ok=True)
            job.replace(work / DIR / "failed" / job.name)
            t["status"] = "failed"
            out["failed"].append(tid)
        (work / DIR / "state.json").write_text(json.dumps(st, indent=1), encoding="utf-8")
        hv._git_commit(work, f"{PREFIX}{tid}: {t.get('status', 'retry')}")
        log.info("convert: %s %s (%d left)", tid, t.get("status", "retry"), len(list((work / DIR).glob("*.md"))))
        time.sleep(2)
    return out


if __name__ == "__main__":                              # docker compose run --rm harvester python -m tradelab.research.convert /work
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    print(json.dumps(run(Path(sys.argv[1] if len(sys.argv) > 1 else "/work")), indent=1))
