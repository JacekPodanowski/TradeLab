"""`tradelab ops ask | show | clean`: the asking side of the ops files (ops.py; docs/VPS.md → Checks from the cloud).

A routine or a session with no ssh and no Docker (the Executor, the Inventor, the Developer, a cloud session) looks
after the VPS Lab through git alone:

    tradelab ops ask stats --wait                       # CPU / memory per container
    tradelab ops ask logs service=research lines=80 --wait
    tradelab ops ask restart service=analyzer --wait    # at most once an hour; never the Trader with positions
    tradelab ops ask research_sleep for=2h reason="disk almost full" --wait
    tradelab ops ask deployed commit=1a2b3c4 --wait    # does every Lab service (and the Trader) run my push yet?

`ask` validates the request here (the same rules the VPS applies), writes `control/ops/<id>.yaml`, commits only
that file and pushes it to `main` (rebasing on a moved `main`, a few tries); with `--wait` it fetches `main` every
POLL_S until `results/ops/<id>.md` answers this very content (its `@ <sha>`), at most 25 minutes, and prints it
(read with `git show`: the working tree is not touched while waiting). Exit: 0 answered OK, 2 answered with a problem
or a refusal, 3 no answer in time (`tradelab ops show <id>` later). `clean` deletes the ops files that were answered
(the request and its answer) in one commit.
"""
from __future__ import annotations

import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from . import ops

UTC = timezone.utc
POLL_S = 20                      # the VPS answers within 2-3 minutes (gitsync.fast, T-109)
WAIT_MAX_S = 25 * 60
PUSH_TRIES = 4


class AskError(RuntimeError):
    pass


def git(root: Path, *args: str, check: bool = True) -> str:
    p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, encoding="utf-8",
                       errors="replace", timeout=180)
    if check and p.returncode != 0:
        raise AskError(f"git {' '.join(args[:2])} failed: {(p.stderr or p.stdout).strip()[:400]}")
    return p.stdout


def spec_of(kind: str, pairs: list[str], note: str | None = None) -> dict[str, str]:
    """{kind, key: value ...} from `key=value` words."""
    spec = {"kind": kind}
    for w in pairs:
        k, sep, v = w.partition("=")
        if not sep or not k:
            raise AskError(f"{w!r}: arguments are key=value (e.g. service=research)")
        spec[k.strip()] = v.strip()
    if note:
        spec["note"] = note
    return spec


def text_of(spec: dict[str, str]) -> str:
    def q(v: str) -> str:
        return f'"{v}"' if (": " in v or v[:1] in "#'\"" or v != v.strip()) and '"' not in v else v
    return "".join(f"{k}: {q(v)}\n" for k, v in spec.items())


def new_id(kind: str, now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    return f"{kind.replace('_', '-')}-{now:%Y%m%d-%H%M%S}"


def push(root: Path, rel: list[str], message: str, remove: bool = False) -> str:
    """Commit only `rel` and push it to main, rebasing on a moved main (other files' edits are stashed meanwhile)."""
    if remove:
        git(root, "rm", "-q", "--ignore-unmatch", "--", *rel)
    else:
        git(root, "add", "--", *rel)
    git(root, "commit", "-q", "-m", message, "--", *rel)
    for n in range(PUSH_TRIES):
        p = subprocess.run(["git", "-C", str(root), "push", "-q", "origin", "HEAD:main"], capture_output=True, text=True,
                           timeout=180)
        if p.returncode == 0:
            return git(root, "rev-parse", "--short", "HEAD").strip()
        git(root, "pull", "-q", "--rebase", "--autostash", "origin", "main", check=n < PUSH_TRIES - 1)
    raise AskError("push to main failed after rebasing; push it by hand")


def answer(root: Path, oid: str, digest: str, fetch: bool = True) -> str | None:
    """results/ops/<id>.md on origin/main if it answers this content, else None."""
    if fetch:
        git(root, "fetch", "-q", "origin", "main", check=False)
    p = subprocess.run(["git", "-C", str(root), "show", f"origin/main:{ops.RESULTS_DIR}/{oid}.md"], capture_output=True,
                       text=True, encoding="utf-8", errors="replace")
    if p.returncode != 0 or f"@ {digest}" not in p.stdout:
        return None
    return p.stdout


def ok_of(text: str) -> bool:
    lines = text.splitlines()
    return len(lines) > 1 and lines[1].startswith("OK")


def ask(root: Path, kind: str, pairs: list[str], note: str | None = None, wait: bool = False,
        wait_max_s: float = WAIT_MAX_S, poll_s: float = POLL_S, sleep=time.sleep, clock=time.monotonic,
        out=print, oid: str | None = None) -> int:
    root = Path(root)
    spec = spec_of(kind, pairs, note)
    try:
        ops.validate(spec, root)                       # refused here, not 15 minutes later
    except ops.OpsError as e:
        out(f"refused: {e}")
        return 2
    oid = oid or new_id(kind)
    text = text_of(spec)
    assert ops.parse(text) == spec
    rel = f"{ops.OPS_DIR}/{oid}.yaml"
    path = root / rel
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")
    digest = ops.sha(text)
    commit = push(root, [rel], f"ops: ask {kind} {' '.join(pairs)}".strip())
    out(f"asked {rel} @ {digest} (commit {commit}); the VPS answers in {ops.RESULTS_DIR}/{oid}.md "
        f"({'the research service' if ops.WHERE[kind] == 'container' else 'cron, every minute'}, published within ~3 min)")
    if not wait:
        out(f"later: tradelab ops show {oid}")
        return 0
    end = clock() + wait_max_s
    while True:
        got = answer(root, oid, digest)
        if got is not None:
            out(got.rstrip())
            return 0 if ok_of(got) else 2
        if clock() >= end:
            out(f"no answer after {wait_max_s / 60:.0f} min; later: tradelab ops show {oid} "
                "(results/HEALTH.md says whether the Lab publishes)")
            return 3
        sleep(poll_s)


def show(root: Path, oid: str, out=print) -> int:
    root = Path(root)
    p = root / ops.OPS_DIR / f"{oid}.yaml"
    digest = ops.sha(p.read_text(encoding="utf-8")) if p.exists() else ""
    got = answer(root, oid, digest)
    if got is None:
        out(f"no answer to {oid} yet" + ("" if p.exists() else " (and no control/ops file by that name)"))
        return 3
    out(got.rstrip())
    return 0 if ok_of(got) else 2


def clean(root: Path, out=print) -> int:
    """Delete every answered request and its answer, and answers whose request is gone; one commit."""
    root = Path(root)
    git(root, "pull", "-q", "--rebase", "--autostash", "origin", "main", check=False)
    rel = []
    for oid, text in ops.files(root):
        res = root / ops.RESULTS_DIR / f"{oid}.md"
        if res.exists() and f"@ {ops.sha(text)}" in res.read_text(encoding="utf-8", errors="replace"):
            rel += [f"{ops.OPS_DIR}/{oid}.yaml", f"{ops.RESULTS_DIR}/{oid}.md"]
    asked = {oid for oid, _ in ops.files(root)}
    d = root / ops.RESULTS_DIR
    rel += [f"{ops.RESULTS_DIR}/{p.name}" for p in sorted(d.glob("*.md")) if d.is_dir() and p.stem not in asked]
    if not rel:
        out("nothing answered to clean")
        return 0
    push(root, rel, f"ops: clean {len(rel)} answered file(s)", remove=True)
    out("removed " + ", ".join(rel))
    return 0
