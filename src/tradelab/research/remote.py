"""The VPS side of the PC helper (owner, 2026-10-10; IDEAS.md I-022, docs/VPS.md phase 2, docs/CORES.md -> The PC
helper): the research coordinator lends tasks to the PC's cores over the private link.

    hub = Hub(root, data, token)              # in the coordinator (research/worker.py), LAB_MODE=vps with LAB_TOKEN
    serve(hub, host, port)                    # a small HTTP server in a thread: the helper's only door
    Scheduler(..., remote=hub)                # the scheduler's remote cores (research/scheduler.py)

- **Leases.** The scheduler gives a free remote core a task like any core (`submit`); the hub holds it until the
  helper's next sync (every ~2 s) takes it. Every sync renews the leases the helper still runs; a lease not renewed
  for LEASE_S (the PC slept, the link fell) is lost: the scheduler puts the task back in its queue, and a late result
  for it is dropped (its lease is gone). The helper restarting (a new `boot`) loses its leases at once.
- **Only the tasks a helper can run alone**: a backtest unit (`evolver/pool._child`: backfill cells, evolver units,
  research job runs), never an exclusive one (the calibrator, the bar check) and never a formation test (its worker
  records the FDR trial in the VPS's ledger). The coordinator stays the one writer of every state file.
- **The same code and files.** The hub says which code it plans on (codeversion.fingerprint: the commit and the src/
  tree); a helper on other code takes nothing until it has that commit. Each task carries the hash of every repo
  file its arguments name (a strategy file), so a file the VPS changed after its last commit is refused, never run
  on an older copy: the task goes back and runs on the VPS (`refused`).
- **Bars**: the helper's missing bar months come from the VPS's cache (`/helper/bars`, RemoteBarSource), never from
  the broker; a range the VPS doesn't hold is refused like a broker gap (the cell waits).
- **The link** is token-checked (`Authorization: Bearer <LAB_TOKEN>`, docs/VPS.md -> One token) before any body is
  read; the bodies are pickles (a task's function and arguments), so the server listens only on the private link
  (LAB_LINK_HOST, published by docker-compose.yml) and never runs without a token.
"""
from __future__ import annotations

import hashlib
import hmac
import logging
import os
import pickle
import re
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from typing import Mapping

from ..strategy.indicators import MOOD_CSV, VIX_CSV

log = logging.getLogger("tradelab.research")
UTC = timezone.utc
LEASE_S = 120                  # a lease the helper stopped renewing for this long goes back to its queue
HELPER_GONE_S = 30             # a helper not heard from for this long offers no cores
LEASABLE = ("backfill", "evolver", "jobs")   # Task.kind a helper may run (backtest units through pool._child)
MAX_BODY = 256 << 20           # a sync with many results at most (a backtest's trades travel with it)
PORT = 7779                    # LAB_HELPER_PORT (docs/VPS.md -> One token)


def env_token(env: Mapping[str, str] | None = None) -> str:
    env = os.environ if env is None else env
    return (env.get("LAB_TOKEN") or "").strip()


def port(env: Mapping[str, str] | None = None) -> int:
    env = os.environ if env is None else env
    try:
        return int((env.get("LAB_HELPER_PORT") or "").strip() or PORT)
    except ValueError:
        return PORT


def enabled(env: Mapping[str, str] | None = None) -> bool:
    """The VPS lends tasks to a helper: LAB_MODE=vps and a LAB_TOKEN."""
    env = os.environ if env is None else env
    return (env.get("LAB_MODE") or "").strip().lower() == "vps" and bool(env_token(env))


def leasable(task) -> bool:
    """A task a helper can run alone: a backtest unit, not exclusive."""
    return task.kind in LEASABLE and not task.exclusive


# ---------------- the files a task's arguments name ----------------
def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (tuple, list)):
        for v in x:
            yield from _strings(v)
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)


def file_hash(p: Path) -> str:
    """A file's content hash, line endings ignored (a Windows checkout has CRLF)."""
    return hashlib.sha1(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


# the indicators that read a Lab-written daily file: the file goes with a backtest of a strategy that reads it
_DAILY_FN = {MOOD_CSV: re.compile(r"""\bfn:\s*["']?sentiment\b"""), VIX_CSV: re.compile(r"""\bfn:\s*["']?vix\b""")}


def files_of(args, root: Path, data: Path) -> dict[str, str]:
    """{path relative to root: content hash} of every repo file (not data/) the arguments name, and
    results/data/sentiment.csv or vix.csv when a named strategy or formation reads it (fn: sentiment, fn: vix)."""
    root, data = Path(root).resolve(), Path(data).resolve()
    out = {}
    for s in _strings(args):
        if len(s) > 400 or "\n" in s or not (s.startswith(str(root)) or s.startswith(root.as_posix())):
            continue
        p = Path(s)
        try:
            rp = p.resolve()
            if not rp.is_file() or rp.is_relative_to(data):
                continue
            out[rp.relative_to(root).as_posix()] = file_hash(rp)
            if rp.suffix in (".yaml", ".yml"):
                text = rp.read_text(encoding="utf-8", errors="replace")
                for rel, fn in _DAILY_FN.items():       # the indicator reads it: the same copy, or the VPS runs it
                    if fn.search(text) and (root / rel).is_file():
                        out[rel.as_posix()] = file_hash(root / rel)
        except (OSError, ValueError):
            continue
    return out


def remap(x, pairs: list[tuple[str, str]]):
    """The arguments with the VPS's root and data paths swapped for the helper's (the same in Docker: /repo)."""
    if isinstance(x, str):
        for a, b in pairs:
            if a != b and (x == a or x.startswith(a.rstrip("/\\") + "/") or x.startswith(a.rstrip("/\\") + "\\")):
                return b + x[len(a):].replace("\\", "/")
        return x
    if isinstance(x, tuple):
        return tuple(remap(v, pairs) for v in x)
    if isinstance(x, list):
        return [remap(v, pairs) for v in x]
    if isinstance(x, dict):
        return {k: remap(v, pairs) for k, v in x.items()}
    return x


# ---------------- the hub: the scheduler's remote cores ----------------
class Hub:
    """The leases and the helper's state, shared by the scheduler (main thread) and the HTTP server's threads.

    The scheduler's side, like an executor for its remote cores: capacity(), submit(n, tid, fn, args), alive(n),
    poll() -> the same messages as the workers ("progress", n, tid, share) / ("done", n, tid, blob, secs), plus
    ("refused", n, tid, why) and ("died", n, tid, why), cancel(), resume(), drop(n)."""

    def __init__(self, root: Path, data: Path, token: str, code: dict | None = None, clock=time.time):
        from ..codeversion import fingerprint
        self.root, self.data, self.token, self.clock = Path(root), Path(data), token, clock
        self.code = code if code is not None else fingerprint(self.root)
        self.lock = threading.Lock()
        self.helper: dict | None = None          # the last sync's {name, boot, cores, free, mode, load, code_ok, seen}
        self.leases: dict[str, dict] = {}        # lease id -> {n, tid, fn, args, files, sent, renewed, title}
        self.msgs: list = []
        self.cancelling = False
        self.known_cores = 0                     # the helper's usual cores, kept while it is away (the time estimate)
        self._cache = None

    def refresh_code(self) -> None:
        """The commit the helper must have follows the VPS's HEAD (the Lab commits its results every few minutes;
        a change of src/ restarts the coordinator anyway)."""
        from ..codeversion import fingerprint
        code = fingerprint(self.root)
        if code.get("commit"):
            self.code = code

    # ---------- the scheduler's side ----------
    def capacity(self) -> int:
        """Remote cores to offer now: the helper's workers, while it is heard from and runs the same code."""
        with self.lock:
            h = self.helper
            if not h or self.clock() - h["seen"] > HELPER_GONE_S or not h.get("code_ok"):
                return 0
            return max(0, int(h.get("cores") or 0))

    def submit(self, n: int, tid: int, fn, args, title: str = "") -> None:
        files = files_of(args, self.root, self.data)
        with self.lock:
            for k in [k for k, v in self.leases.items() if v["n"] == n]:
                del self.leases[k]                # one lease per remote core
            self.leases[f"{n}-{tid}"] = {"n": n, "tid": tid, "fn": fn, "args": args, "files": files, "sent": False,
                                         "renewed": self.clock(), "title": title}

    def alive(self, n: int) -> bool:
        with self.lock:
            t = self.clock()
            return any(v["n"] == n and t - v["renewed"] <= LEASE_S for v in self.leases.values())

    def drop(self, n: int) -> None:
        """The scheduler gave up on core n's task (requeued): its lease ends, a late result is dropped."""
        with self.lock:
            for k in [k for k, v in self.leases.items() if v["n"] == n]:
                del self.leases[k]

    def poll(self, wait: float = 0.0) -> list:
        with self.lock:
            out, self.msgs = self.msgs, []
        return out

    def cancel(self) -> None:
        self.cancelling = True

    def resume(self) -> None:
        self.cancelling = False

    def status(self) -> dict | None:
        """The helper as the status shows it (None: never seen since the coordinator started)."""
        with self.lock:
            h = dict(self.helper) if self.helper else None
            leased = sum(1 for v in self.leases.values() if v["sent"])
        if h is None:
            return {"seen": None, "online": False, "cores": 0, "known_cores": self.known_cores} if self.known_cores else None
        online = self.clock() - h["seen"] <= HELPER_GONE_S
        return {"name": h.get("name"), "online": online, "code_ok": h.get("code_ok"), "cores": h.get("cores") if online else 0,
                "known_cores": self.known_cores, "most": h.get("most"), "mode": h.get("mode"), "load": h.get("load"), "running": leased,
                "seen": datetime.fromtimestamp(h["seen"], UTC).isoformat(timespec="seconds"), "why": h.get("why")}

    # ---------- the helper's side (the server's threads) ----------
    def sync(self, req: dict) -> dict:
        """One helper sync: its state in, its results in, new tasks out."""
        t = self.clock()
        code_ok = (req.get("code") or {}).get("src") == self.code.get("src") and bool(self.code.get("src"))
        with self.lock:
            prev = self.helper
            if prev and prev.get("boot") != req.get("boot"):          # the helper restarted: its leases are lost
                for k, v in list(self.leases.items()):
                    if v["sent"]:
                        self.msgs.append(("died", v["n"], v["tid"], "the PC helper restarted"))
                        del self.leases[k]
            self.helper = {"name": str(req.get("name") or "pc")[:40], "boot": req.get("boot"), "seen": t,
                           "cores": int(req.get("cores") or 0), "free": int(req.get("free") or 0),
                           "mode": req.get("mode"), "load": req.get("load"), "code_ok": code_ok, "why": req.get("why")}
            if req.get("usual"):
                self.known_cores = int(req["usual"])
            if req.get("most"):
                self.helper["most"] = int(req["most"])
            stop = []
            for lid, share in (req.get("running") or {}).items():
                v = self.leases.get(lid)
                if v is None:
                    stop.append(lid)                                   # requeued meanwhile: the helper drops it
                    continue
                v["renewed"] = t
                if share is not None:
                    self.msgs.append(("progress", v["n"], v["tid"], float(share)))
            for lid, blob, secs in req.get("done") or []:
                v = self.leases.pop(lid, None)
                if v is not None:
                    self.msgs.append(("done", v["n"], v["tid"], blob, float(secs)))
            for lid, why in req.get("refused") or []:
                v = self.leases.pop(lid, None)
                if v is not None:
                    self.msgs.append(("refused", v["n"], v["tid"], str(why)[:300]))
            for lid, why in req.get("died") or []:
                v = self.leases.pop(lid, None)
                if v is not None:
                    self.msgs.append(("died", v["n"], v["tid"], str(why)[:300]))
            for lid, why in req.get("returned") or []:                 # given back unfinished (the PC's Sleep)
                v = self.leases.pop(lid, None)
                if v is not None:
                    self.msgs.append(("returned", v["n"], v["tid"], str(why)[:300]))
            tasks = []
            if code_ok:
                for lid, v in self.leases.items():
                    if len(tasks) >= int(req.get("free") or 0):
                        break
                    if not v["sent"]:
                        v["sent"], v["renewed"] = True, t
                        tasks.append({"lease": lid, "fn": v["fn"], "args": v["args"], "files": v["files"],
                                      "title": v["title"]})
        from . import helper
        return {"code": self.code, "root": str(self.root), "data": str(self.data), "tasks": tasks,
                "cancel": self.cancelling, "stop": stop, "ctl": helper.read_ctl(self.data)}

    def control(self, req: dict) -> dict:
        """Sleep / Full power for the helper, set from the PC's CLI (the panel writes the same files on the VPS):
        {"sleep": {hours, on, why}} and / or {"full": {hours}}. Answers the resulting {"ctl": {sleep, full}}."""
        from . import helper
        if isinstance(req.get("sleep"), dict):
            s = req["sleep"]
            helper.set_sleep(self.data, s.get("hours") or None, on=bool(s.get("on", True)), why=str(s.get("why") or "sleep"))
        if isinstance(req.get("full"), dict):
            helper.set_full(self.data, req["full"].get("hours") or None)
        return {"ctl": helper.read_ctl(self.data)}

    def bars(self, req: dict) -> dict:
        """M1 rows [time, o, h, l, c, v] of `symbol` in [start, end) from the VPS's cache (its Trader fills a gap
        when it can); a range the VPS doesn't hold whole is refused (the helper's cell waits, as for a broker gap)."""
        from ..backtest.run import default_cache
        symbol = str(req["symbol"])
        a, b = datetime.fromisoformat(req["start"]), datetime.fromisoformat(req["end"])
        if self._cache is None:
            self._cache = default_cache(self.root, self.data)
        cache = self._cache
        try:
            cache.ensure(symbol, "M1", a, b)
        except Exception as e:                                         # noqa: BLE001  the cache decides below
            log.info("helper bars %s %s..%s: the VPS couldn't fill a gap: %s", symbol, a, b, e)
        b = min(b, datetime.now(UTC).replace(second=0, microsecond=0))
        if cache.missing(symbol, "M1", a, b):
            return {"error": f"{symbol} M1 {a:%Y-%m-%d} .. {b:%Y-%m-%d} is not in the VPS's bar cache"}
        return {"rows": cache.load_rows(symbol, "M1", a, b)}


# ---------------- the HTTP server (the VPS) ----------------
def check_token(header: str | None, token: str) -> bool:
    scheme, _, given = (header or "").partition(" ")
    return bool(token) and scheme.lower() == "bearer" and hmac.compare_digest(given.strip().encode(), token.encode())


def make_handler(hub: Hub):
    class Handler(BaseHTTPRequestHandler):
        server_version = "tradelab-helper-link"

        def log_message(self, fmt, *args):                             # the research log, not stderr per request
            log.debug("helper link: " + fmt, *args)

        def _send(self, code: int, body: bytes, ctype: str = "application/octet-stream") -> None:
            self.send_response(code)
            self.send_header("Content-Type", ctype)
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            if self.path == "/healthz":
                return self._send(200, b"ok", "text/plain")
            self._send(404, b"", "text/plain")

        def do_POST(self):
            try:
                n = int(self.headers.get("Content-Length") or 0)
            except ValueError:
                n = -1
            if not check_token(self.headers.get("Authorization"), hub.token):
                if 0 < n <= 1 << 20:
                    self.rfile.read(n)                                 # never unpickled: read so the answer arrives
                self.close_connection = True
                return self._send(401, b"the token differs from the VPS's LAB_TOKEN", "text/plain")
            if n < 0 or n > MAX_BODY:
                return self._send(413, b"", "text/plain")
            try:
                req = pickle.loads(self.rfile.read(n))                 # token-checked, private link only
                if self.path == "/helper/sync":
                    out = hub.sync(req)
                elif self.path == "/helper/bars":
                    out = hub.bars(req)
                elif self.path == "/helper/control":
                    out = hub.control(req)
                else:
                    return self._send(404, b"", "text/plain")
                self._send(200, pickle.dumps(out))
            except Exception as e:                                     # noqa: BLE001  one bad call never stops the link
                log.exception("helper link %s: %s", self.path, e)
                self._send(500, f"{type(e).__name__}: {e}"[:300].encode(), "text/plain")
    return Handler


def serve(hub: Hub, host: str = "0.0.0.0", port_: int = PORT) -> ThreadingHTTPServer:
    """The helper link in a daemon thread (inside the research container; docker-compose.yml publishes the port on
    LAB_LINK_HOST only)."""
    if not hub.token:
        raise RuntimeError("LAB_TOKEN is not set: the helper link never runs without a token (docs/VPS.md)")
    srv = ThreadingHTTPServer((host, port_), make_handler(hub))
    srv.daemon_threads = True
    threading.Thread(target=srv.serve_forever, name="helper-link", daemon=True).start()
    log.info("helper link: listening on %s:%d", host, port_)
    return srv


# ---------------- the client (the PC helper) ----------------
class LinkError(RuntimeError):
    pass


class Link:
    """The helper's calls to the VPS: `call(path, request) -> answer`, both pickles, the token on every call."""

    def __init__(self, url: str, token: str, timeout: float = 60.0):
        self.url, self.token, self.timeout = url.rstrip("/"), token, timeout

    @classmethod
    def from_env(cls, env: Mapping[str, str] | None = None) -> "Link":
        env = os.environ if env is None else env
        host = (env.get("LAB_VPS_HOST") or "").strip()
        if not host or not env_token(env):
            raise LinkError("LAB_VPS_HOST and LAB_TOKEN must be set in .env for the helper (docs/VPS.md)")
        url = host if "://" in host else f"http://{host}:{port(env)}"
        return cls(url, env_token(env))

    def call(self, path: str, req: dict) -> dict:
        r = urllib.request.Request(self.url + path, data=pickle.dumps(req), method="POST",
                                   headers={"Authorization": f"Bearer {self.token}",
                                            "Content-Type": "application/octet-stream"})
        try:
            with urllib.request.urlopen(r, timeout=self.timeout) as resp:
                return pickle.loads(resp.read())
        except urllib.error.HTTPError as e:
            raise LinkError(f"the VPS answered {e.code}: {e.read()[:200].decode(errors='replace')}") from None
        except (urllib.error.URLError, OSError, TimeoutError) as e:
            raise LinkError(f"the VPS can't be reached at {self.url}: {e}") from None


class RemoteBarSource:
    """A bar source for the helper's cache: the VPS's bars, never the broker (only the Trader logs in)."""

    def __init__(self, link: Link, broker: str):
        self.link, self.name = link, broker

    def fetch(self, symbol, tf, start, end):
        from ..broker.base import Bar
        try:
            out = self.link.call("/helper/bars", {"symbol": symbol, "start": start.isoformat(), "end": end.isoformat()})
        except LinkError as e:
            raise LookupError(str(e)) from None
        if out.get("error"):
            raise LookupError(out["error"])
        return [Bar(datetime.fromtimestamp(int(t), UTC), o, h, lo, c, v) for t, o, h, lo, c, v in out["rows"]]
