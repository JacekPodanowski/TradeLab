"""The Lab's link to GitHub (docs/GITHUB.md, docs/AI_TEAM.md): push the Lab's work up, pull main's changes down.

Both are OFF until you switch them on in control/bot.yaml (`git.publish`, `git.pull`). The token
(GIT_TOKEN in .env) is handed to git through environment variables for one command at a time: it is
never written to .git/config, a remote URL, a log line or the command line. Without a token, git's own
credentials are used (they exist on the PC; the Lab's container has none).

- publish: commit only the `publish_paths` (what the Lab writes: results/, Z_Communication/, formations/,
  strategies/ without _inbox/, control/portfolio.yaml, knowledge/: the tests' result lines, control/jobs/: the
  candidates' auto jobs, research/archive_watch.json and intake.jsonl: the
  auto-archive's records, research/news/: the daily news) when they changed,
  bring main in, then push
- pull:    fetch main; fast-forward, or replay the Lab's unpushed commits on top of it (a rebase). Local
  changes to files the incoming commits touch are committed first when they are the Lab's own, else refused.
  A conflict aborts the rebase (nothing changes) and is an alert to fix by hand.
- blocked: someone's uncommitted edits touch files main changed (an agent session at work in this checkout), so
  the rebase can't run (2026-10-06: the Lab's results stayed on the PC for hours). publish then pushes aside: the
  Lab's own commits (only files under its paths) are replayed onto main in a temporary worktree inside .git and
  pushed from there; nobody's working files are touched. The local branch catches up once the edits are
  committed: its rebase drops the commits main already has.
- stale lock: a crashed or killed git command leaves `.git/index.lock` behind and every later git command (the
  Lab's, every session's) fails (2026-10-09: the Lab could not commit for 3 hours). `clear_stale_lock` removes a
  lock older than LOCK_STALE_S (no git command of ours runs that long) before each git call, and logs it.
- fast (T-109): every `fast_every_s` (a minute) the VPS fetches main; when everything new there is under FAST_PULL
  (control/: an ops file, a job, a setting; results/: `ops clean`) it brings it in at once, and an answer in FAST_PUBLISH (results/ops/,
  results/ROLLBACK.md) is committed (`lab: ops <ids>`) and pushed at once, so `tradelab ops ask --wait` answers in
  2-3 minutes. New code still waits for the normal pull (pull_every_min); while it waits, the answer goes up aside.
- LAB_MODE=local (the PC, since the Lab moved to the VPS on 2026-10-10): the VPS's Lab is the one that publishes,
  so the PC's never commits or pushes, whatever control/bot.yaml says (the file is shared through git). Its pull
  becomes `follow`: fetch main, and fast-forward only when nothing local is in the way (no local commits, no
  uncommitted edits to the files main changed); otherwise it has only fetched and tries again next time.
"""
from __future__ import annotations

import base64
import logging
import os
import subprocess
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping


log = logging.getLogger("tradelab.git")
UTC = timezone.utc
DEFAULTS = {"publish": False, "pull": False, "reload_code": True, "publish_every_min": 60, "pull_every_min": 5,
            "fast_every_s": 60,
            "publish_paths": ["results", "Z_Communication", "formations", "strategies", "control/portfolio.yaml",
                              "control/sizing.yaml", "knowledge", "control/jobs", "research/archive_watch.json", "research/intake.jsonl", "research/news"]}
LOCK_STALE_S = 300                      # a git lock file older than this belongs to a git command that died
LOCKS = ("index.lock", "HEAD.lock", "shallow.lock")
NEVER = ("strategies/_inbox",)          # received strategy files wait for the owner's review: never published by the Lab
FAST_PULL = ("control", "results")     # main's new commits touching only these come in within a minute (never code)
FAST_PUBLISH = ("results/ops", "results/ROLLBACK.md")   # answers that go up within a minute


class GitError(RuntimeError):
    pass


class Blocked(GitError):
    """A pull that local uncommitted changes outside the Lab's paths block (nothing was touched)."""


@dataclass
class GitSettings:
    remote: str = "origin"            # GIT_REMOTE (a URL) or the repo's origin
    branch: str = "main"
    token: str = ""

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "GitSettings":
        env = os.environ if env is None else env
        return cls(env.get("GIT_REMOTE", "").strip() or "origin", env.get("GIT_BRANCH", "").strip() or "main",
                   env.get("GIT_TOKEN", "").strip())


def config(root: Path) -> dict:
    from .botcfg import bot                          # a broken file keeps the last good settings
    return {**DEFAULTS, **(bot(root).get("git") or {})}


def _env(s: GitSettings) -> dict:
    env = dict(os.environ)
    env.setdefault("GIT_AUTHOR_NAME", "tradelab-lab")
    env.setdefault("GIT_AUTHOR_EMAIL", "tradelab-lab@localhost")
    env.setdefault("GIT_COMMITTER_NAME", env["GIT_AUTHOR_NAME"])
    env.setdefault("GIT_COMMITTER_EMAIL", env["GIT_AUTHOR_EMAIL"])
    env["GIT_TERMINAL_PROMPT"] = "0"                                  # never hang waiting for a password
    env.pop("GIT_TOKEN", None)
    if s.token:
        basic = base64.b64encode(f"x-access-token:{s.token}".encode()).decode()
        n = int(env.get("GIT_CONFIG_COUNT") or 0)                   # after any the environment already sets
        env.update({"GIT_CONFIG_COUNT": str(n + 1), f"GIT_CONFIG_KEY_{n}": "http.https://github.com/.extraheader",
                    f"GIT_CONFIG_VALUE_{n}": f"AUTHORIZATION: basic {basic}"})
    return env


def clear_stale_lock(root: Path, max_age_s: float = LOCK_STALE_S) -> list[str]:
    """Remove git's lock files in `root`'s .git when they are older than `max_age_s`; returns the names removed."""
    gitdir = Path(root) / ".git"
    if not gitdir.is_dir():                                           # a worktree / submodule: .git is a file
        return []
    now, removed = datetime.now(UTC).timestamp(), []
    for name in LOCKS:
        f = gitdir / name
        try:
            age = now - f.stat().st_mtime
            if age > max_age_s:
                f.unlink()
                removed.append(name)
                log.warning("removed a stale %s (%d min old; no git command runs that long)", name, age // 60)
        except OSError:                                               # none there, or git just released it
            continue
    return removed


def git(root: Path, s: GitSettings, *args: str, timeout: int = 60) -> subprocess.CompletedProcess:
    clear_stale_lock(root)
    return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True, timeout=timeout, env=_env(s))


def _clean(text: str, s: GitSettings) -> str:
    out = (text or "").strip()
    return out.replace(s.token, "***") if s.token else out


def _ok(p: subprocess.CompletedProcess, s: GitSettings, what: str) -> str:
    if p.returncode != 0:
        raise GitError(f"{what}: {_clean(p.stderr or p.stdout, s).splitlines()[-1] if (p.stderr or p.stdout) else 'failed'}")
    return _clean(p.stdout, s)


def status(root: Path, s: GitSettings | None = None, fetch: bool = False) -> dict:
    s = s or GitSettings.from_env()
    if git(root, s, "rev-parse", "--is-inside-work-tree").returncode != 0:
        return {"repo": False}
    if fetch:
        _ok(git(root, s, "fetch", "--quiet", s.remote, s.branch, timeout=120), s, "fetch")
    branch = git(root, s, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    counts = git(root, s, "rev-list", "--left-right", "--count", f"HEAD...{_upstream(s)}")
    ahead = behind = None
    if counts.returncode == 0 and counts.stdout.split():
        ahead, behind = (int(x) for x in counts.stdout.split())
    dirty = [ln for ln in git(root, s, "status", "--porcelain").stdout.splitlines() if ln.strip()]
    url = git(root, s, "remote", "get-url", s.remote).stdout.strip() if s.remote == "origin" else s.remote
    return {"repo": True, "branch": branch, "remote": _mask_url(url), "ahead": ahead, "behind": behind,
            "changed_files": len(dirty), "token": bool(s.token)}


def _upstream(s: GitSettings) -> str:
    return f"{s.remote}/{s.branch}" if s.remote == "origin" else "FETCH_HEAD"


def _mask_url(url: str) -> str:
    if "@" in url and "://" in url:                                   # https://user:secret@host/... -> https://***@host/...
        scheme, rest = url.split("://", 1)
        return f"{scheme}://***@{rest.split('@', 1)[1]}"
    return url


def _on_branch(root: Path, s: GitSettings, what: str) -> None:
    """Refuse to work on another branch: `push HEAD:main` from a feature branch would publish that branch's work."""
    cur = git(root, s, "rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    if cur != s.branch:
        raise GitError(f"{what}: the checked-out branch is {cur!r}, not {s.branch!r}; skipped until you switch back")


def _paths(root: Path, paths: list[str] | None) -> list[str]:
    return [p for p in (paths or DEFAULTS["publish_paths"]) if (root / p).exists()]


def _spec(paths: list[str]) -> list[str]:
    return [*paths, *(f":(exclude){n}" for n in NEVER if any(n == p or n.startswith(p.rstrip("/") + "/") for p in paths))]


def _summary(files: list[str]) -> str:
    """'results 12, formations 3' - what a Lab commit holds, for anyone reading the log."""
    count: dict[str, int] = {}
    for f in files:
        top = "portfolio" if f == "control/portfolio.yaml" else f.split("/", 1)[0]
        count[top] = count.get(top, 0) + 1
    return ", ".join(f"{k} {v}" for k, v in sorted(count.items(), key=lambda kv: -kv[1]))


def commit_local(root: Path, paths: list[str] | None = None, s: GitSettings | None = None,
                 message: str | None = None) -> tuple[str | None, list[str]]:
    """Commit the publish paths (only those, never strategies/_inbox) if they changed. Returns (short hash, files)."""
    s = s or GitSettings.from_env()
    paths = _paths(root, paths)
    if not paths:
        return None, []
    spec = _spec(paths)
    _ok(git(root, s, "add", "-A", "--", *spec), s, "git add")
    staged = git(root, s, "diff", "--cached", "--name-only", "-z", "--", *spec).stdout.split("\0")
    staged = [f for f in staged if f]
    if not staged:
        return None, []
    msg = message or f"lab: {_summary(staged)} ({datetime.now(UTC):%Y-%m-%d %H:%M} UTC)"
    _ok(git(root, s, "commit", "-m", msg, "--", *spec), s, "git commit")
    return git(root, s, "rev-parse", "--short", "HEAD").stdout.strip(), staged


def _counts(root: Path, s: GitSettings) -> tuple[int, int]:
    c = git(root, s, "rev-list", "--left-right", "--count", f"HEAD...{_upstream(s)}").stdout.split()
    return (int(c[0]), int(c[1])) if len(c) == 2 else (0, 0)


def _dirty(root: Path, s: GitSettings) -> set[str]:
    out = set()
    parts = git(root, s, "status", "--porcelain", "-z", "--untracked-files=all").stdout.split("\0")
    i = 0
    while i < len(parts):
        if len(parts[i]) > 3:
            out.add(parts[i][3:])
            if parts[i][0] in "RC":                                   # a rename: the old name follows
                i += 1
                out.add(parts[i])
        i += 1
    return out


def _under(f: str, paths: list[str]) -> bool:
    return (any(f == p or f.startswith(p.rstrip("/") + "/") for p in paths)
            and not any(f == n or f.startswith(n + "/") for n in NEVER))


def sync(root: Path, s: GitSettings, paths: list[str] | None = None) -> dict:
    """Bring main in: fetch, then fast-forward or replay our unpushed commits on top (rebase). Never merges,
    never force-pushes, never loses a local change; a conflict leaves everything as it was and raises."""
    _ok(git(root, s, "fetch", "--quiet", s.remote, s.branch, timeout=120), s, "fetch")
    up = _upstream(s)
    ahead, behind = _counts(root, s)
    if not behind:
        return {"ahead": ahead, "behind": 0, "changed": False}
    incoming = {f for f in git(root, s, "diff", "--name-only", "-z", f"HEAD...{up}").stdout.split("\0") if f}
    clash = incoming & _dirty(root, s)
    if clash:
        mine = _paths(root, paths)
        foreign = sorted(f for f in clash if not _under(f, mine))
        if foreign:
            raise Blocked(f"pull: local changes to {', '.join(foreign[:5])} would be overwritten by main's new commits; "
                           "commit or discard them by hand, the Lab continues by itself after")
        commit_local(root, paths, s)                                  # the Lab's own work: commit it, then replay
    r = git(root, s, "rebase", "--autostash", "--quiet", up, timeout=180)
    stuck = [f for f in git(root, s, "diff", "--name-only", "-z", "--diff-filter=U").stdout.split("\0") if f]
    if r.returncode != 0 or stuck:
        if any((root / git(root, s, "rev-parse", "--git-path", d).stdout.strip()).exists() for d in ("rebase-merge", "rebase-apply")):
            git(root, s, "rebase", "--abort")
        raise GitError(f"pull: our commits conflict with main's in {', '.join(stuck[:5]) or 'some files'}; "
                       "fix by hand (git pull --rebase), the Lab continues by itself after")
    return {"ahead": _counts(root, s)[0], "behind": behind, "changed": True}


def publish(root: Path, message: str | None = None, paths: list[str] | None = None, s: GitSettings | None = None,
            push: bool = True) -> dict:
    """Commit the given paths (only those) if they changed, bring main in, then push. Returns what happened."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "publish")
    if not _paths(root, paths):
        return {"committed": None, "pushed": False, "note": "nothing to publish"}
    commit, staged = commit_local(root, paths, s, message)
    pushed = False
    if push:
        for attempt in (1, 2):                                       # main moved between fetch and push: once more
            try:
                ahead = sync(root, s, paths)["ahead"]
            except Blocked as e:
                n = push_aside(root, s, paths)
                return {"committed": commit, "files": len(staged), "pushed": n > 0, "aside": n, "blocked": str(e)}
            if not ahead:
                break
            p = git(root, s, "push", s.remote, f"HEAD:{s.branch}", timeout=180)
            if p.returncode == 0:
                pushed = True
                break
            if attempt == 2 or "rejected" not in (p.stderr + p.stdout):
                _ok(p, s, "git push")
        commit = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip() if commit else None   # after a rebase
    return {"committed": commit, "files": len(staged), "pushed": pushed}


def push_aside(root: Path, s: GitSettings, paths: list[str] | None = None) -> int:
    """Push the Lab's own unpushed commits without touching the working tree: replay them onto main in a
    temporary worktree (inside .git) and push from there. Only commits whose every file is under the Lab's paths
    go; a commit main already has is skipped; a conflict pushes nothing and raises. Returns the commits pushed."""
    up = git(root, s, "rev-parse", _upstream(s)).stdout.strip()
    mine = _paths(root, paths)
    todo = []
    for c in git(root, s, "rev-list", "--reverse", f"{up}..HEAD").stdout.split():
        files = [f for f in git(root, s, "diff-tree", "--no-commit-id", "--name-only", "-r", "-z", c).stdout.split("\0") if f]
        if files and all(_under(f, mine) for f in files):
            todo.append(c)
    if not todo:
        return 0
    tmp = Path(git(root, s, "rev-parse", "--git-path", "lab-aside").stdout.strip())
    tmp = tmp if tmp.is_absolute() else root / tmp
    git(root, s, "worktree", "remove", "--force", str(tmp))
    git(root, s, "worktree", "prune")
    _ok(git(root, s, "worktree", "add", "--detach", "--quiet", str(tmp), up, timeout=120), s, "worktree add")
    try:
        n = 0
        for c in todo:
            r = git(tmp, s, "cherry-pick", "--allow-empty", c, timeout=120)
            if r.returncode != 0:
                if git(tmp, s, "diff", "--name-only", "--diff-filter=U").stdout.strip():
                    git(tmp, s, "cherry-pick", "--abort")
                    raise GitError(f"push aside: the Lab's commit {c[:7]} conflicts with main; fix by hand")
                git(tmp, s, "cherry-pick", "--skip")                     # already on main: nothing to add
                continue
            if git(tmp, s, "diff", "--quiet", "HEAD~1", "HEAD").returncode == 0:
                git(tmp, s, "reset", "--quiet", "--hard", "HEAD~1")    # became empty: main has it
                continue
            n += 1
        if n:
            _ok(git(tmp, s, "push", s.remote, f"HEAD:{s.branch}", timeout=180), s, "git push (aside)")
        return n
    finally:
        git(root, s, "worktree", "remove", "--force", str(tmp))
        git(root, s, "worktree", "prune")


def pull(root: Path, s: GitSettings | None = None, paths: list[str] | None = None) -> dict:
    """New commits from main (the AI's control/ changes, a cloud session's code): fast-forward or rebase."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "pull")
    before = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    sync(root, s, paths)
    after = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    code = before != after and bool(git(root, s, "diff", "--name-only", before, after, "--", "src", "pyproject.toml").stdout.strip())
    return {"from": before, "to": after, "changed": before != after, "code": code}


def fast(root: Path, s: GitSettings | None = None, paths: list[str] | None = None) -> dict:
    """The minute loop (T-109): bring main in when it only changed FAST_PULL paths, then commit and push any new
    answer under FAST_PUBLISH. Never brings code in (the normal pull does), never force-pushes. Returns
    {pulled: bool, held: why main's new commits wait, published: [ids], aside: n}."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "fast")
    _ok(git(root, s, "fetch", "--quiet", s.remote, s.branch, timeout=120), s, "fetch")
    up = _upstream(s)
    out: dict = {"pulled": False, "published": []}
    if _counts(root, s)[1]:
        incoming = sorted(f for f in git(root, s, "diff", "--name-only", "-z", f"HEAD...{up}").stdout.split("\0") if f)
        other = [f for f in incoming if not _under(f, list(FAST_PULL))]
        if other:
            out["held"] = f"main changed {', '.join(other[:3])}{' …' if len(other) > 3 else ''}: waits for the normal pull"
        else:
            try:
                sync(root, s, paths)                     # the fetch above is repeated: cheap, and sync stays one rule
                out["pulled"] = True
            except Blocked as e:
                out["held"] = str(e)
    answers = [p for p in FAST_PUBLISH if (root / p).exists()]
    commit, staged = (None, [])
    if answers:
        dirty = [f for f in _dirty(root, s) if _under(f, answers)]
        if dirty:
            ids = sorted({Path(f).stem for f in dirty})
            commit, staged = commit_local(root, answers, s, f"lab: ops {' '.join(ids[:8])}{' …' if len(ids) > 8 else ''}")
            out["published"] = ids if commit else []
    ahead, behind = _counts(root, s)
    if not ahead:
        return out
    if behind:                                           # code waits on main: our answers go up without touching it
        out["aside"] = push_aside(root, s, answers)
        return out
    p = git(root, s, "push", s.remote, f"HEAD:{s.branch}", timeout=180)
    if p.returncode != 0:                                # main moved meanwhile: the next minute (or publish) retries
        out["push"] = _clean((p.stderr or p.stdout).strip().splitlines()[-1:][0] if (p.stderr or p.stdout).strip() else "failed", s)
    return out


def follow(root: Path, s: GitSettings | None = None) -> dict:
    """The PC's pull (LAB_MODE=local): fetch main, then fast-forward only when no local commit and no uncommitted
    edit to a file main changed is in the way. Never commits, never rebases anyone's work; `held` says why not."""
    s = s or GitSettings.from_env()
    _on_branch(root, s, "fetch")
    _ok(git(root, s, "fetch", "--quiet", s.remote, s.branch, timeout=120), s, "fetch")
    up = _upstream(s)
    ahead, behind = _counts(root, s)
    if not behind:
        return {"ahead": ahead, "behind": 0, "changed": False}
    if ahead:
        return {"ahead": ahead, "behind": behind, "changed": False, "held": f"{ahead} local commit(s) not on main"}
    incoming = {f for f in git(root, s, "diff", "--name-only", "-z", f"HEAD...{up}").stdout.split("\0") if f}
    clash = sorted(incoming & _dirty(root, s))
    if clash:
        return {"ahead": 0, "behind": behind, "changed": False, "held": f"local edits to {', '.join(clash[:5])}"}
    before = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    _ok(git(root, s, "merge", "--ff-only", "--autostash", "--quiet", up, timeout=180), s, "fast-forward")
    after = git(root, s, "rev-parse", "--short", "HEAD").stdout.strip()
    code = bool(git(root, s, "diff", "--name-only", before, after, "--", "src", "pyproject.toml").stdout.strip())
    return {"from": before, "to": after, "behind": behind, "changed": True, "code": code}


# ---------------- pull now (`tradelab vps pull`; the lab-api's `pull_now`) ----------------
# An agent that pushed to main needn't wait for the next pull (pull_every_min): the lab-api writes the ask, lab-sync's
# loop sees it within seconds (lab_sync_wait), pulls at once and writes the answer.
PULL_ASK, PULL_ANSWER = "lab/pull_ask.json", "lab/pull_answer.json"


def _now_iso(now: datetime | None = None) -> str:
    return (now or datetime.now(UTC)).isoformat(timespec="seconds")


def ask_pull(data: Path, now: datetime | None = None) -> dict:
    """Ask lab-sync to pull main now. Returns the ask ({at, id})."""
    import json
    import uuid
    rec = {"at": _now_iso(now), "id": uuid.uuid4().hex[:8]}
    p = Path(data) / PULL_ASK
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps(rec), encoding="utf-8")
    os.replace(tmp, p)
    return rec


def _read(p: Path) -> dict | None:
    import json
    try:
        rec = json.loads(p.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    return rec if isinstance(rec, dict) else None


def pull_asked(data: Path) -> dict | None:
    return _read(Path(data) / PULL_ASK)


def pull_answer(data: Path) -> dict | None:
    """The last answer: {id, at, result: {changed, from, to, code, behind, held} | error}."""
    return _read(Path(data) / PULL_ANSWER)


def _answer(data: Path, ask: dict, out: dict) -> None:
    import json
    p = Path(data) / PULL_ANSWER
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(f".{os.getpid()}.tmp")
    tmp.write_text(json.dumps({"id": ask.get("id"), "asked_at": ask.get("at"), "at": _now_iso(), **out}, default=str),
                   encoding="utf-8")
    os.replace(tmp, p)
    (Path(data) / PULL_ASK).unlink(missing_ok=True)


def pull_now(data: Path, wait_s: float = 15.0, poll_s: float = 1.0, sleep=None) -> dict:
    """The lab-api's `pull_now`: ask, then wait up to wait_s for lab-sync's answer (else {id, asked_at, pending})."""
    import time
    sleep = sleep or time.sleep
    ask = ask_pull(data)
    for _ in range(max(1, int(wait_s / poll_s))):
        a = pull_answer(data)
        if a and a.get("id") == ask["id"]:
            return a
        sleep(poll_s)
    return {"id": ask["id"], "asked_at": ask["at"], "pending": True}


def lab_sync_wait(stop, seconds: float, data: Path | None, step_s: float = 2.0) -> None:
    """lab-sync's pause between ticks, cut short by a pull ask (or a stop)."""
    end = datetime.now(UTC) + timedelta(seconds=seconds)
    while not stop.is_set() and datetime.now(UTC) < end:
        if data is not None and pull_asked(data):
            return
        stop.wait(min(step_s, seconds))


# data/ files that hold results nobody can recompute (the trial ledger, the evolver's registry), copied under
# results/state/ so the publish sends them to git: losing data/ then costs no results.
STATE_FILES = ["evidence/ledger.jsonl", "evidence/events.jsonl", "evidence/tuned.json", "evidence/calibrate.json",
               "evolver/registry.jsonl", "evolver/chains.jsonl", "evolver/events.jsonl", "evolver/state.json",
               "research/memory.json"]


def mirror_state(root: Path, data: Path | None = None) -> list[str]:
    """Copy STATE_FILES into results/state/ when they changed; returns the names copied."""
    import shutil
    data = data or root / "data"
    out = root / "results" / "state"
    copied = []
    for rel in STATE_FILES:
        src, dst = data / rel, out / rel.replace("/", "_")
        try:
            if src.is_file() and (not dst.exists() or dst.read_bytes() != src.read_bytes()):
                out.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(src, dst)
                copied.append(rel)
        except OSError as e:
            log.warning("state mirror %s: %s", rel, e)
    return copied


class GitLink:
    """The lab-sync worker's clock for publish, pull and the minute loop (`fast`). LAB_MODE=local: never publishes,
    follows main instead."""

    def __init__(self, root: Path, env: Mapping[str, str] | None = None, data: Path | None = None):
        from .research.resources import mode
        self.root, self.s, self.mode, self.data = root, GitSettings.from_env(env), mode(env), data
        self.last_pull: datetime | None = None
        self.last_publish: datetime | None = None
        self.last_fast: datetime | None = None
        self.last_error: str = ""

    def tick(self, now: datetime | None = None) -> dict:
        now = now or datetime.now(UTC)
        cfg = config(self.root)
        done = {}
        ask = pull_asked(self.data) if self.data is not None else None
        try:
            blocked = ""
            if ask and not cfg["pull"]:
                _answer(self.data, ask, {"error": "pulling is off on this Lab (control/bot.yaml git.pull)"})
            if cfg["pull"] and (ask or self.last_pull is None
                                or now - self.last_pull >= timedelta(minutes=cfg["pull_every_min"])):
                self.last_pull = now
                try:
                    r = (follow(self.root, self.s) if self.mode == "local"
                         else pull(self.root, self.s, list(cfg["publish_paths"])))
                    if r["changed"]:
                        done["git:pull"] = r
                    if ask:
                        _answer(self.data, ask, {"result": r})
                except Blocked as e:                                 # publishing still goes on (aside)
                    blocked = str(e)
                    if ask:
                        _answer(self.data, ask, {"error": f"blocked: {e}"})
                except (GitError, subprocess.TimeoutExpired) as e:
                    if ask:
                        _answer(self.data, ask, {"error": _clean(str(e), self.s)})
                    raise
            if (cfg["pull"] and cfg["publish"] and self.mode != "local"
                    and float(cfg.get("fast_every_s") or 0) > 0
                    and (self.last_fast is None or now - self.last_fast >= timedelta(seconds=float(cfg["fast_every_s"]) - 5))):
                self.last_fast = now
                r = fast(self.root, self.s, list(cfg["publish_paths"]))
                if r["pulled"] or r["published"] or r.get("aside"):
                    done["git:fast"] = r
            if cfg["publish"] and self.mode != "local" and (self.last_publish is None or now - self.last_publish >= timedelta(minutes=cfg["publish_every_min"])):
                self.last_publish = now
                mirror_state(self.root, self.data)
                r = publish(self.root, paths=list(cfg["publish_paths"]), s=self.s)
                if r.get("committed") or r.get("aside"):
                    done["git:publish"] = r
            if blocked:
                raise Blocked(blocked)
            self.last_error = ""
        except (GitError, subprocess.TimeoutExpired) as e:
            if str(e) != self.last_error:                                # report a new problem once, not every tick
                log.warning("git: %s", e)
                done["git:error"] = str(e)
            self.last_error = str(e)
        return done
