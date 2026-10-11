"""The Lab's side of the Lab <-> Trader link. The Lab always starts the connection.

- status: every minute. Unreachable for `offline_alert_min` -> an alert (data/lab/alerts.jsonl, shown in the panel).
- pull: every 4 h at :30 (15 min before the BRIEF) and when the Lab starts. Download -> store in the
  Lab database -> acknowledge, so the Trader can delete what the Lab now holds.
- push: after any change to control/ or the active strategies, the settings bundle goes to the active Trader.
- takeover / handback: the PC's standby Trader (TRADER_BACKUP_URL) trades while the VPS is down.

State for the panel and the CLI: data/lab/traders.json.
"""
from __future__ import annotations

import json
import logging
import os
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Mapping


def _host_url(url: str) -> str:
    """`host.docker.internal` (the Lab's containers reach the Trader through it) is not reachable from the Windows
    host itself, where the CLI runs: the Trader's port is published on 127.0.0.1 there. Outside a container the
    name becomes 127.0.0.1; inside one the URL is used as it is."""
    if os.path.exists("/.dockerenv"):
        return url
    return url.replace("://host.docker.internal:", "://127.0.0.1:", 1)


from ..node.bundle import build as build_bundle
from ..paths import data_dir, repo_root
from .client import TraderClient, TraderError, TraderUnreachable
from .labdb import LabDB, db_url

log = logging.getLogger("tradelab.lab")
UTC = timezone.utc
DEFAULTS = {"status_every_s": 60, "pull_every_hours": 4, "pull_first_hour": 3, "pull_at_minute": 30, "offline_alert_min": 5}


class SyncError(RuntimeError):
    pass


def now_utc() -> datetime:
    return datetime.now(UTC)


def _iso(t: datetime | None) -> str | None:
    return t.isoformat(timespec="seconds") if t else None


def next_pull(after: datetime, cfg: dict) -> datetime:
    """The next pull slot strictly after `after` (default 03:30, 07:30 ... 23:30 UTC)."""
    every, first, minute = cfg["pull_every_hours"], cfg["pull_first_hour"], cfg["pull_at_minute"]
    day = after.replace(hour=0, minute=0, second=0, microsecond=0)
    for d in range(3):
        for h in range(first % every, 24, every):
            slot = day + timedelta(days=d, hours=h, minutes=minute)
            if slot > after:
                return slot
    raise AssertionError("unreachable")


class Lab:
    def __init__(self, root: Path | None = None, data: Path | None = None, env: Mapping[str, str] | None = None,
                 db: LabDB | None = None):
        self.root = root or repo_root()
        self.data = data or data_dir()
        self.env = os.environ if env is None else env
        self._db = db
        self.state_path = self.data / "lab" / "traders.json"
        self.alerts_path = self.data / "lab" / "alerts.jsonl"
        self.state = self._load_state()

    # ---------------- config + state ----------------
    @property
    def db(self) -> LabDB:
        if self._db is None:
            self._db = LabDB(db_url(self.env, self.data))
        return self._db

    def cfg(self) -> dict:
        from ..botcfg import bot                     # a broken file keeps the last good settings (never a crash)
        return {**DEFAULTS, **(bot(self.root).get("lab") or {})}

    def clients(self) -> dict[str, TraderClient]:
        token = self.env.get("TRADER_TOKEN", "").strip()
        out = {}
        for role, key in (("primary", "TRADER_URL"), ("backup", "TRADER_BACKUP_URL")):
            if self.env.get(key, "").strip():
                out[role] = TraderClient(_host_url(self.env[key].strip()), token)
        return out

    def client(self, role: str) -> TraderClient:
        c = self.clients().get(role)
        if c is None:
            raise SyncError(f"no {'TRADER_URL' if role == 'primary' else 'TRADER_BACKUP_URL'} in .env")
        if not c.token:
            raise SyncError("TRADER_TOKEN is empty in .env")
        return c

    def _load_state(self) -> dict:
        try:
            return json.loads(self.state_path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {"active": "primary", "traders": {}}

    def save(self) -> None:
        self.state_path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=1, default=str), encoding="utf-8")
        os.replace(tmp, self.state_path)

    def _t(self, role: str) -> dict:
        return self.state.setdefault("traders", {}).setdefault(role, {})

    def alert(self, code: str, message: str, role: str | None = None) -> None:
        self.alerts_path.parent.mkdir(parents=True, exist_ok=True)
        with self.alerts_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps({"time": _iso(now_utc()), "code": code, "trader": role, "message": message}) + "\n")
        log.warning("%s: %s", code, message)

    def alerts(self, limit: int = 20) -> list[dict]:
        try:
            lines = self.alerts_path.read_text(encoding="utf-8").splitlines()[-limit:]
        except OSError:
            return []
        return [json.loads(x) for x in reversed(lines) if x.strip()]

    # ---------------- status ----------------
    def check(self, role: str, now: datetime | None = None) -> dict:
        now = now or now_utc()
        t = self._t(role)
        c = self.client(role)
        t["url"] = c.url
        try:
            st = c.status()
        except (TraderUnreachable, TraderError) as e:
            t["online"] = False
            t["last_error"] = str(e)
            if not t.get("offline_since"):
                t["offline_since"] = _iso(now)
            since = datetime.fromisoformat(t["offline_since"])
            if not t.get("alerted") and now - since >= timedelta(minutes=self.cfg()["offline_alert_min"]):
                t["alerted"] = True
                self.alert("TRADER_OFFLINE", f"{role} Trader ({c.url}) unreachable since {t['offline_since']}: {e}", role)
            self.save()
            return t
        if t.get("alerted"):
            self.alert("TRADER_BACK", f"{role} Trader ({c.url}) is reachable again", role)
        t.update(online=True, last_ok=_iso(now), last_error=None, offline_since=None, alerted=False, status=st)
        if st.get("flags"):
            for flag in st["flags"]:
                if flag not in (t.get("flags_seen") or []):
                    self.alert(flag, f"{role} Trader reports {flag}", role)
            t["flags_seen"] = st["flags"]
        self.save()
        return t

    # ---------------- pull ----------------
    def pull(self, role: str = "primary") -> dict:
        c = self.client(role)
        stored = pages = 0
        after = None
        store_id = node = None
        while True:
            if after is None:
                st = c.status()
                node, store_id = st["node"], st["store_id"]
                after = self.db.max_seq(node, store_id)
            rows, h = c.export(after)
            if h["store_id"] != store_id:
                raise SyncError("the Trader's database changed during the download; try again")
            if pages == 0 and after < h["acked_upto"] and self._t(role).get("gap_alerted") != store_id:
                self._t(role)["gap_alerted"] = store_id                     # we acknowledged rows we no longer hold (A-21)
                self.alert("LAB_HISTORY_GAP", f"{role} Trader: the Lab's journal ends at row {after}, but rows up to "
                           f"{h['acked_upto']} were acknowledged and may be deleted on the Trader; the Lab database "
                           "was lost or reset", role)
            stored += self.db.store(node, store_id, rows)
            pages += 1
            after = h["last_seq"]
            if not h["more"]:
                break
        acked_upto = h["acked_upto"]
        last = self.db.max_seq(node, store_id)
        result = {"trader": role, "node": node, "store_id": store_id, "new_rows": stored, "pages": pages,
                  "upto": last, "at": _iso(now_utc())}
        if last > acked_upto:
            count, sha = self.db.digest(node, store_id, acked_upto, last)
            res = c.ack(store_id, last, count, sha)
            result.update(acked=count, deleted_on_trader=res.get("deleted"), rows_left_on_trader=res.get("rows_left"))
        else:
            result.update(acked=0)
        result["journal"] = self.import_journal(role)
        self._t(role)["last_pull"] = result
        self.save()
        return result

    def import_journal(self, role: str | None = None) -> dict:
        """The typed journal tables (journal/) from the rows now in the Lab; a traded version whose file changed
        is an E_HASH_CHANGED alert. A failed import never breaks collecting: it's an alert, and the next pull retries."""
        from ..journal import Journal
        try:
            got = Journal(self.db.engine).sync()
        except Exception as e:                                   # noqa: BLE001 - keep the pull's result
            log.exception("journal import")
            self.alert("JOURNAL_IMPORT_FAILED", f"{type(e).__name__}: {e}"[:300], role)
            return {"error": str(e)[:300]}
        for ch in got["hash_changed"]:
            if ch["traded"]:
                self.alert("E_HASH_CHANGED", f"{ch['strategy']} has traded {ch['traded']} times, but its file changed "
                           f"(sha256 {ch['sha256'][:12]}, was {', '.join(x[:12] for x in ch['before'])}): make a new "
                           "version instead of editing a traded one", role)
        return {"rows": got["rows"], "new_versions": got["new_versions"], "hash_changed": len(got["hash_changed"])}

    # ---------------- push ----------------
    def bundle(self) -> dict:
        """The Trader's settings: only versions proven by their full 10Y backtest, of families enabled in
        control/portfolio.yaml; everything else stays in backtests (owner, 2026-10-05)."""
        from ..research.backfill import proven_versions
        return build_bundle(self.root, proven_versions(self.root, self.data))

    def push(self, role: str | None = None, force: bool = False) -> dict:
        role = role or self.state.get("active", "primary")
        c = self.client(role)
        b = self.bundle()
        self.state["lab_bundle"] = {"sha256": b["sha256"], "at": _iso(now_utc())}   # results/VPS.md compares it (vpsinfo.py)
        if not force:
            st = c.status()
            have = {(st.get("bundle", {}).get("applied") or {}).get("sha256"), st.get("bundle", {}).get("pending")}
            if b["sha256"] in have:
                return {"trader": role, "sha256": b["sha256"], "sent": False, "note": "the Trader already has it"}
        res = c.put_bundle(b)
        out = {"trader": role, "sha256": b["sha256"], "sent": True, **res}
        self._t(role)["last_push"] = {**out, "at": _iso(now_utc())}
        self.save()
        return out

    # ---------------- failover ----------------
    def takeover(self) -> list[str]:
        """The PC's standby Trader starts trading; the VPS Trader is told to stand by (if it can hear us)."""
        steps = []
        backup = self.client("backup")
        try:
            self.client("primary").standby("takeover: the Lab moved trading to the backup Trader")
            steps.append("primary: standby")
        except (TraderUnreachable, TraderError, SyncError) as e:
            steps.append(f"primary: not reachable ({e}); it will stand down by itself when it sees the backup's trades")
        backup.status()
        steps.append(f"backup: bundle {self.push('backup')['sha256'][:12]}")
        backup.resume("takeover: the primary Trader is down")
        steps.append("backup: trading")
        self.state["active"] = "backup"
        self.save()
        return steps

    def handback(self) -> list[str]:
        """The primary (VPS) Trader trades again; the backup stands by."""
        steps = []
        primary = self.client("primary")
        primary.status()                                      # must be reachable, or we keep the backup trading
        backup = self.client("backup")
        backup.standby("handback: trading moves back to the primary Trader")
        steps.append("backup: standby")
        steps.append(f"primary: bundle {self.push('primary')['sha256'][:12]}")
        primary.resume("handback from the backup Trader")
        steps.append("primary: trading")
        self.state["active"] = "primary"
        self.save()
        try:
            got = self.pull("backup")
            steps.append(f"backup: {got['new_rows']} rows collected")
        except (TraderUnreachable, TraderError, SyncError) as e:
            steps.append(f"backup: collect later ({e})")
        return steps

    # ---------------- the worker's tick ----------------
    def tick(self, now: datetime | None = None) -> dict:
        now = now or now_utc()
        cfg = self.cfg()
        done = {}
        for role in self.clients():
            t = self.check(role, now)
            if not t.get("online"):
                continue
            due = self.state.get("next_pull", {}).get(role)
            if due is None or now >= datetime.fromisoformat(due):
                try:
                    done[f"pull:{role}"] = self.pull(role)
                except (TraderUnreachable, TraderError, SyncError) as e:
                    self.alert("PULL_FAILED", f"{role}: {e}", role)
                self.state.setdefault("next_pull", {})[role] = _iso(next_pull(now, cfg))
            if role == self.state.get("active", "primary"):
                try:
                    res = self.push(role)
                    if res.get("sent"):
                        done[f"push:{role}"] = res
                except TraderError as e:
                    self.alert("BUNDLE_REFUSED", f"{role}: {e.detail}", role)
                except (TraderUnreachable, SyncError) as e:
                    log.info("push later: %s", e)
        self.save()
        return done

    def summary(self) -> dict:
        """What the panel's Trader card and `tradelab trader status` show."""
        roles = list(self.clients()) or ["primary"]
        return {"active": self.state.get("active", "primary"), "configured": bool(self.clients()),
                "traders": {r: self.state.get("traders", {}).get(r, {}) for r in roles},
                "next_pull": self.state.get("next_pull", {}), "alerts": self.alerts(10)}
