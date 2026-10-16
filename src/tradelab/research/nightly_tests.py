"""The nightly test run (T-156, owner-approved I-026): the whole suite on the Lab's checkout of `main`, once a day.

There is no CI since 2026-10-14, so a red test on `main` is found by whoever trips over it. Once a day at about 03:00 UTC
(the cores' quietest hour, after the Developer's push) the `research` service runs `pytest -q -n 2` in its own container
(the same runner as the ops kind `pytest`), in a thread, at most 30 minutes, and only while research is awake, then writes
`results/TESTS.md`: the commit, the time, passed / failed / skipped, and every red test with the last commit that touched
its file and that commit's author (`git log -1 --format='%h %an %s' -- <file>`). `tradelab doctor` fails on a red test or a
report older than 36 hours (doctor.py `nightly_tests`). Only the VPS runs it (ops.enabled()).

`run(..., runner=)` takes the pytest run as a function, so the tests feed a fake result and never nest a real run.
"""
from __future__ import annotations

import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable

UTC = timezone.utc
MD = "results/TESTS.md"
HOUR_UTC = 3                      # the run starts at the first check after this hour
TIMEOUT_S = 1800
COMMAND = ["-m", "pytest", "-q", "-n", "2", "-p", "no:cacheprovider", "-rfE", "tests"]
RED_RE = re.compile(r"^(FAILED|ERROR) (\S+?)(?: - (.*))?$")
COUNT_RE = re.compile(r"(\d+) (passed|failed|skipped|errors?|xfailed|xpassed|deselected)")


def written(root: Path) -> datetime | None:
    """When results/TESTS.md was written (its `Written` line), None when missing."""
    try:
        text = (Path(root) / MD).read_text(encoding="utf-8")
    except OSError:
        return None
    m = re.search(r"Written (\d{4}-\d\d-\d\d \d\d:\d\d) UTC", text)
    return datetime.strptime(m.group(1), "%Y-%m-%d %H:%M").replace(tzinfo=UTC) if m else None


def due(root: Path, now: datetime) -> bool:
    """After 03:00 UTC and no report written today yet."""
    at = written(root)
    return now.hour >= HOUR_UTC and (at is None or at.date() < now.date())


def pytest_run(root: Path, timeout: int = TIMEOUT_S) -> tuple[int | None, str]:
    """The real run: (exit code, output); (None, partial output) when it ran out of time."""
    try:
        p = subprocess.run([sys.executable, *COMMAND], cwd=str(root), capture_output=True, text=True, encoding="utf-8",
                           errors="replace", timeout=timeout)
        return p.returncode, p.stdout
    except subprocess.TimeoutExpired as e:
        out = e.stdout.decode("utf-8", "replace") if isinstance(e.stdout, bytes) else (e.stdout or "")
        return None, out


def parse(output: str) -> tuple[dict[str, int], list[tuple[str, str]]]:
    """(counts by word, [(test id, message)]) from a `-q -rfE` output."""
    counts: dict[str, int] = {}
    red: list[tuple[str, str]] = []
    for ln in output.splitlines():
        if m := RED_RE.match(ln.strip()):
            red.append((m.group(2), (m.group(3) or "").strip()))
    last = next((ln for ln in reversed(output.splitlines()) if COUNT_RE.search(ln) and " in " in ln), "")
    for n, word in COUNT_RE.findall(last):
        counts["errors" if word.startswith("error") else word] = int(n)
    return counts, red


def _git(root: Path, *args: str) -> str:
    try:
        p = subprocess.run(["git", "-c", "safe.directory=*", "-C", str(root), *args], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=60)
    except (OSError, subprocess.TimeoutExpired):
        return ""
    return p.stdout.strip()


def last_touch(root: Path, test_id: str) -> str:
    """`abc1234 Author subject` of the last commit touching the test's file."""
    return _git(root, "log", "-1", "--format=%h %an %s", "--", test_id.split("::")[0]) or "unknown"


def report(commit: str, now: datetime, code: int | None, counts: dict[str, int], red: list[tuple[str, str]],
           touches: dict[str, str], minutes: float) -> str:
    bad = counts.get("failed", 0) + counts.get("errors", 0)
    if code is None:
        status = "incomplete"
    elif code == 0 and not bad:
        status = "green"
    elif bad or red:
        status = "red"
    else:
        status = "incomplete"                 # a nonzero exit with no test named (a collection crash, no summary)
    word = {"green": "all tests pass", "red": f"{bad or len(red)} red", "incomplete": "the run did not finish cleanly"}[status]
    lines = ["# TESTS · the nightly full test run", "",
             f"Written {now:%Y-%m-%d %H:%M} UTC · commit `{commit}` · ran {minutes:.0f} min · `pytest -q -n 2` on the Lab's checkout of main", "",
             f"**Status:** {status} ({word})",
             f"**Counts:** {counts.get('passed', 0)} passed, {counts.get('failed', 0)} failed, "
             f"{counts.get('errors', 0)} errors, {counts.get('skipped', 0)} skipped", ""]
    if code is None:
        lines += [f"The run was cut at {TIMEOUT_S // 60} minutes: ask `tradelab ops ask pytest path=tests --wait`.", ""]
    elif status == "incomplete":
        lines += [f"pytest exited with {code} and named no red test: ask `tradelab ops ask pytest path=tests --wait`.", ""]
    if red:
        lines += ["## Red tests", "", "| test | message | last commit on its file |", "|---|---|---|"]
        for tid, msg in red[:60]:
            lines.append(f"| `{tid}` | {msg[:120].replace('|', '/')} | {touches.get(tid, 'unknown').replace('|', '/')} |")
        if len(red) > 60:
            lines.append(f"| … {len(red) - 60} more | | |")
        lines.append("")
    return "\n".join(lines)


def run(root: Path, now: datetime | None = None, runner: Callable[[Path], tuple[int | None, str]] | None = None) -> str:
    """Run the suite (or the fake `runner`), write results/TESTS.md, return its status."""
    root = Path(root)
    now = now or datetime.now(UTC)
    start = datetime.now(UTC)
    code, out = (runner or pytest_run)(root)
    counts, red = parse(out)
    touches = {tid: last_touch(root, tid) for tid, _ in red[:60]}
    commit = _git(root, "rev-parse", "--short=8", "HEAD") or "unknown"
    md = report(commit, now, code, counts, red, touches, (datetime.now(UTC) - start).total_seconds() / 60)
    p = root / MD
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(md, encoding="utf-8", newline="\n")
    return re.search(r"\*\*Status:\*\* (\w+)", md).group(1)
