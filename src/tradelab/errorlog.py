"""One list of the VPS's errors: `results/ERRORS.md` (CLAUDE.md → Managing the VPS; docs/VPS.md; T-110).

Written on the VPS by `scripts/lab_ops.py` (cron, root, with Docker) from `docker compose logs --since 24h`, at most
every `REFRESH_MIN` minutes; the Lab publishes `results/` with the rest. Errors and tracebacks of every service,
grouped by their text with numbers, ids, paths and times stripped: service, count, first and last seen, one full
example (a traceback's last `EXAMPLE_LINES` lines). Newest last seen first, at most `MAX_GROUPS` groups. Secrets are
masked before anything is grouped or written: the values of the keys in `.env` / `.env.vps` (compared in memory,
never written) and token-looking strings.

Standard library only: the host script loads this file by its path, without the package.
"""
from __future__ import annotations

import re
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

UTC = timezone.utc
RESULT = "results/ERRORS.md"
SINCE = "24h"
REFRESH_MIN = 10                 # lab_ops runs every 2 minutes; the file is rewritten when older than this
MAX_GROUPS = 30
EXAMPLE_LINES = 15
MIN_SECRET_LEN = 6               # an .env value shorter than this (a flag, a port) is not masked: it would eat plain words

# `research-1  | 2026-10-11T15:42:01.123456789Z message` (docker compose logs --no-color --timestamps)
LOG_RE = re.compile(r"^(?P<svc>[A-Za-z0-9_.-]+?)(?:-\d+)?\s+\|\s(?P<ts>\d{4}-\d\d-\d\dT[\d:.]+Z)\s?(?P<msg>.*)$")
TRACE_RE = re.compile(r"^Traceback \(most recent call last\):")
CHAIN_RE = re.compile(r"^(During handling of the above exception|The above exception was the direct cause)")
ERROR_RE = re.compile(r"\b(ERROR|CRITICAL|FATAL)\b|^\s*[\w.]*(Error|Exception)\b[^\n]*:|\b(Unhandled|Uncaught) exception")

SECRET_RE = re.compile(r"(?i)((?:token|secret|password|passwd|api[_-]?key|auth)[A-Za-z0-9_]*\s*[=:]\s*(?:bearer\s+)?)\S+")
BEARER_RE = re.compile(r"(?i)\b(bearer|basic)\s+[A-Za-z0-9._~+/=-]{8,}")
TOKENISH_RE = re.compile(r"\b(?=[A-Za-z0-9_\-]*\d)(?=[A-Za-z0-9_\-]*[A-Za-z])[A-Za-z0-9_\-]{32,}\b")
KEYED_RE = re.compile(r"\b(?:sk|ghp|gho|github_pat|xox[bp]|AKIA)[A-Za-z0-9_\-]{12,}")

TIME_RE = re.compile(r"\d{4}-\d\d-\d\d[T ]\d\d:\d\d:\d\d(?:[.,]\d+)?(?:Z|[+-]\d\d:?\d\d)?|\b\d\d:\d\d:\d\d(?:[.,]\d+)?\b")
UUID_RE = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b", re.I)
HEX_RE = re.compile(r"\b(?:0x)?[0-9a-f]{7,}\b", re.I)
PATH_RE = re.compile(r"(?:[A-Za-z]:)?(?:[\\/][\w.\-@+~]+){2,}[\\/]?")
NUM_RE = re.compile(r"\b\d+(?:\.\d+)?\b")


# ---------------- masking ----------------
def env_values(root: Path) -> list[str]:
    """The values of every key in .env and .env.vps worth masking, longest first (kept in memory, never written)."""
    out: set[str] = set()
    for name in (".env", ".env.vps"):
        try:
            lines = (Path(root) / name).read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for line in lines:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            value = line.partition("=")[2].strip().strip("\"'")
            if len(value) >= MIN_SECRET_LEN:
                out.add(value)
    return sorted(out, key=len, reverse=True)


def mask(text: str, secrets: list[str] | tuple[str, ...] = ()) -> str:
    for value in secrets:
        if value in text:
            text = text.replace(value, "<hidden>")
    text = SECRET_RE.sub(r"\1<hidden>", text)
    text = BEARER_RE.sub(r"\1 <hidden>", text)
    return KEYED_RE.sub("<hidden>", TOKENISH_RE.sub("<hidden>", text))


# ---------------- grouping ----------------
def normalise(text: str) -> str:
    """The text with what changes between two occurrences of one error stripped: times, ids, paths, numbers."""
    text = TIME_RE.sub("<time>", text)
    text = UUID_RE.sub("<id>", text)
    text = PATH_RE.sub("<path>", text)
    text = HEX_RE.sub(lambda m: "<id>" if re.search(r"\d", m.group(0)) else m.group(0), text)
    text = NUM_RE.sub("<n>", text)
    return re.sub(r"\s+", " ", text).strip()[:300]


def parse_line(raw: str):
    """(service, timestamp, message) of one `docker compose logs --timestamps` line, or None."""
    m = LOG_RE.match(raw.rstrip("\r\n"))
    return (m.group("svc"), m.group("ts"), m.group("msg")) if m else None


def _traceback(rows: list[tuple[str, str]], i: int) -> tuple[list[str], int]:
    """(the traceback's lines, the index after it) for a `Traceback` row at i: its indented lines, then the exception
    line; a chained one ("During handling of the above exception …") goes on with the next traceback."""
    block, j = [rows[i][1]], i + 1
    while j < len(rows):
        msg = rows[j][1]
        if msg[:1] in (" ", "	") or CHAIN_RE.match(msg) or TRACE_RE.match(msg) or not msg.strip():
            block.append(msg)
            j += 1
            continue
        block.append(msg)                                     # the exception line closes the traceback
        j += 1
        if j < len(rows) and (CHAIN_RE.match(rows[j][1]) or not rows[j][1].strip()):
            continue
        break
    return [b for b in block if b.strip()], j


def find_errors(text: str, secrets=()) -> list[dict]:
    """Every error in a compose log as {service, ts, head, lines}: a traceback (with the error line just before it, if
    any: one error, named by the log line) or a single line that says ERROR / CRITICAL / FATAL or starts `SomeError:`."""
    per: dict[str, list[tuple[str, str]]] = {}
    for raw in text.splitlines():
        if p := parse_line(raw):
            per.setdefault(p[0], []).append((p[1], mask(p[2], secrets)))
    found = []
    for svc, rows in per.items():
        i = 0
        while i < len(rows):
            ts, msg = rows[i]
            if TRACE_RE.match(msg):
                block, i = _traceback(rows, i)
                found.append({"service": svc, "ts": ts, "head": "", "lines": block})
            elif ERROR_RE.search(msg):
                if i + 1 < len(rows) and TRACE_RE.match(rows[i + 1][1]):
                    block, i = _traceback(rows, i + 1)
                    found.append({"service": svc, "ts": ts, "head": msg, "lines": block})
                else:
                    found.append({"service": svc, "ts": ts, "head": msg, "lines": []})
                    i += 1
            else:
                i += 1
    return found


def group(errors: list[dict]) -> list[dict]:
    """Errors with the same service and normalised text become one group: count, first / last seen, one example."""
    groups: dict[tuple[str, str], dict] = {}
    for e in errors:
        last = e["lines"][-1] if e["lines"] else ""
        title = e["head"] or last
        key = (e["service"], normalise(e["head"] + " → " + last if e["head"] and last else title))
        g = groups.get(key)
        example = "\n".join(([e["head"]] if e["head"] else []) + e["lines"][-EXAMPLE_LINES:])
        if g is None:
            groups[key] = {"service": e["service"], "count": 1, "first": e["ts"], "last": e["ts"], "title": title.strip()[:200],
                           "example": example}
        else:
            g["count"] += 1
            g["first"], g["last"] = min(g["first"], e["ts"]), max(g["last"], e["ts"])
            g["example"] = example                          # the newest occurrence is the example
    return sorted(groups.values(), key=lambda g: g["last"], reverse=True)


# ---------------- the file ----------------
def short(ts: str) -> str:
    return ts[:19].replace("T", " ") + " UTC"


def render(groups: list[dict], now: datetime | None = None) -> str:
    now = now or datetime.now(UTC)
    lines = [f"# VPS errors, last {SINCE}",
             f"Written {now:%Y-%m-%d %H:%M} UTC on the VPS from `docker compose logs --since {SINCE}`: errors and tracebacks of "
             f"every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. "
             f"Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.", ""]
    if not groups:
        return "\n".join(lines + [f"none in {SINCE}", ""])
    shown = groups[:MAX_GROUPS]
    lines.append(f"{len(groups)} group(s), {sum(g['count'] for g in groups)} error(s) in total.")
    lines.append("")
    for n, g in enumerate(shown, 1):
        lines += [f"## {n}. {g['service']} · {g['count']}× · first {short(g['first'])} · last {short(g['last'])}",
                  "```text", g["example"].rstrip() or g["title"], "```", ""]
    if len(groups) > len(shown):
        lines += [f"{len(groups) - len(shown)} older group(s) not shown.", ""]
    return "\n".join(lines)


def stale(root: Path, now: float | None = None) -> bool:
    try:
        return (now or time.time()) - (Path(root) / RESULT).stat().st_mtime > REFRESH_MIN * 60
    except OSError:
        return True


def write(root: Path, run=None, now: datetime | None = None, force: bool = False) -> bool:
    """Rewrite results/ERRORS.md when it is older than REFRESH_MIN (or `force`). Returns whether it did."""
    root = Path(root)
    if not force and not stale(root):
        return False
    if run is None:
        def run(cmd):
            p = subprocess.run(cmd, cwd=root, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
            return p.returncode, p.stdout
    code, out = run(["docker", "compose", "logs", "--no-color", "--timestamps", "--since", SINCE])
    if code != 0 and not out:
        return False                                          # Docker not reachable: keep the last file
    body = render(group(find_errors(out, env_values(root))), now)
    p = root / RESULT
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(body, encoding="utf-8", newline="\n")
    return True
