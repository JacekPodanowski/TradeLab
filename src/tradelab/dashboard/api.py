"""Data for the panel: the analyzer's cleaned tables (or fixtures) as JSON-ready dicts.

Every method returns exactly the shape documented in docs/FRONTEND.md §6. FixtureSource serves
fixtures/*.json (DASHBOARD_FIXTURES=1); AnalyzerSource is where the analyzer's tables plug in.
"""
import copy
import json
import math
import random
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable

from .portfolio import DECISIONS, Target, write_decision

FIXTURES_DIR = Path(__file__).parent / "fixtures"
TF_MINUTES = {"M1": 1, "M5": 5, "M15": 15, "M30": 30, "H1": 60, "H4": 240, "D1": 1440}
EQUITY_RANGES = {"30": 30, "60": 60, "all": None}


class DataUnavailable(RuntimeError):
    """The data behind an endpoint doesn't exist yet (the analyzer hasn't run)."""


class NotFound(LookupError):
    pass


def parse_ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def filter_trades(rows: Iterable[dict], variant=None, symbol=None, tf=None, side=None, exit=None,
                  date_from: date | None = None, date_to: date | None = None, limit: int = 100) -> list[dict]:
    out = []
    for t in sorted(rows, key=lambda t: t["closed_at"], reverse=True):
        day = parse_ts(t["closed_at"]).date()
        if ((variant and t["variant"] != variant) or (symbol and t["symbol"] != symbol) or (tf and t["timeframe"] != tf)
                or (side and t["side"] != side) or (exit and t["exit_reason"] != exit)
                or (date_from and day < date_from) or (date_to and day > date_to)):
            continue
        out.append(t)
        if len(out) >= limit:
            break
    return out


def decision_message(decision: str, sample: bool) -> str:
    if sample:
        return f"{decision.capitalize()} recorded (sample data: control/portfolio.yaml is not changed)."
    return f"{decision.capitalize()} queued. It will be committed to control/portfolio.yaml."


class FixtureSource:
    """Sample data from the approved design. Review decisions are kept in memory only."""

    sample = True

    def __init__(self, directory: Path = FIXTURES_DIR):
        self.dir = directory
        self._cache: dict[str, object] = {}
        self._decisions: dict[str, str] = {}

    def _load(self, name: str):
        if name not in self._cache:
            self._cache[name] = json.loads((self.dir / f"{name}.json").read_text(encoding="utf-8"))
        return copy.deepcopy(self._cache[name])

    def now(self) -> datetime:
        return parse_ts(self._load("overview")["updated_at"])

    # ---- endpoints ----
    def status(self) -> dict:
        s = self._load("status")
        s["review_open"] = sum(1 for r in self.review() if not r["decision"])
        return s

    def overview(self) -> dict:
        return self._load("overview")

    def equity(self, range_: str = "60") -> list[dict]:
        n = EQUITY_RANGES[range_]
        rows = self._load("equity")
        return rows if n is None else rows[-n:]

    def daily(self, days: int = 30) -> list[dict]:
        return self._load("daily")[-days:]

    def leaderboard(self) -> list[dict]:
        return sorted(self._load("leaderboard"), key=lambda v: v["e"], reverse=True)

    def fit(self) -> dict:
        return self._load("fit")

    def flags(self) -> list[dict]:
        return self._load("flags")

    def positions(self) -> list[dict]:
        return self._load("positions")

    def families(self) -> list[dict]:
        return self._load("families")

    def trades(self, **filters) -> list[dict]:
        return filter_trades(self._load("trades"), **filters)

    def trade_options(self) -> dict:
        rows = self._load("trades")
        return {k: sorted({t[f] for t in rows}) for k, f in
                (("variant", "variant"), ("symbol", "symbol"), ("tf", "timeframe"), ("side", "side"), ("exit", "exit_reason"))}

    def trade(self, trade_id: str) -> dict:
        for t in self._load("trades"):
            if t["id"] == trade_id:
                return synth_trade_detail(t)
        raise NotFound(trade_id)

    def agent(self) -> dict:
        return self._load("agent")

    def health(self) -> dict:
        return self._load("health")

    def review(self) -> list[dict]:
        items = self._load("review")
        for it in items:
            it["decision"] = self._decisions.get(it["id"], it["decision"])
        return items

    def decide(self, item_id: str, decision: str) -> dict:
        if decision not in DECISIONS:
            raise ValueError(decision)
        if not any(it["id"] == item_id for it in self.review()):
            raise NotFound(item_id)
        self._decisions[item_id] = decision
        return {"queued": True, "message": decision_message(decision, sample=True)}


class AnalyzerSource:
    """Reads the analyzer's cleaned tables. The analyzer arrives in Phase 2 (README, Plan); until then every read
    returns empty data in the documented shape, so the pages show their full layout with "no data" in it."""

    sample = False
    LAB_SYNC_STALE_S = 180
    EMPTY_OVERVIEW = dict.fromkeys(("risk_per_trade", "equity", "start_equity", "cum_r", "today_r", "today_trades", "r_5d",
                                    "e_all", "trades_all", "win_rate", "open_risk_pct", "open_risk_usd", "open_positions",
                                    "updated_at"))

    def __init__(self, repo_root: Path):
        self.root = repo_root

    def now(self) -> datetime:
        return datetime.now(timezone.utc)

    def status(self) -> dict:
        """The top bar's status, live: the active Trader as lab-sync last saw it, plus the Lab's own workers."""
        import os

        from ..research.worker import read_status
        from ..sync.lab import Lab
        data = self.root / "data"
        now = self.now()
        summary = Lab(self.root, data, os.environ).summary()
        role = summary["active"]
        t = summary["traders"].get(role) or {}
        st = t.get("status") or {}
        comps, state, age, mode = [], "stopped", None, None
        if not summary["configured"]:
            comps.append({"name": "Trader", "state": "down", "detail": "TRADER_URL not set"})
        elif not t.get("online"):
            since = t.get("offline_since")
            comps.append({"name": "Trader", "state": "down",
                          "detail": f"offline since {parse_ts(since):%d %b %H:%M}" if since else "not checked yet"})
        else:
            checked = (now - parse_ts(t["last_ok"])).total_seconds()
            age = round((st.get("heartbeat_age_s") or 0) + checked)
            broker = st.get("broker") or {}
            acc = st.get("account") or {}
            mode = None if not acc else ("demo" if acc.get("demo") else "live")
            trading = st.get("mode") == "trading"
            state = "running" if trading and broker.get("connected") and checked < self.LAB_SYNC_STALE_S else "degraded"
            comps.append({"name": "Trader", "state": "ok" if trading else "warn",
                          "detail": f"{st.get('node')} · {st.get('mode')}" + ("" if role == "primary" else f" ({role})")})
            comps.append({"name": "Broker", "state": "ok" if broker.get("connected") else "warn",
                          "detail": f"{broker.get('name')} · {broker.get('latency_ms')} ms" if broker.get("connected")
                          else (broker.get("error") or "not connected")[:60]})
            j = st.get("journal") or {}
            comps.append({"name": "Not collected", "state": "warn" if st.get("flags") else "ok",
                          "detail": f"{j.get('uncollected', 0)} rows" + (f" · {', '.join(st['flags'])}" if st.get("flags") else "")})
            comps.append({"name": "lab-sync", "state": "ok" if checked < self.LAB_SYNC_STALE_S else "warn",
                          "detail": f"checked {int(checked)}s ago"})
        rs = read_status(data)
        if rs is None or (now - parse_ts(rs["updated_at"])).total_seconds() > self.LAB_SYNC_STALE_S:
            comps.append({"name": "Research", "state": "warn", "detail": "worker not reporting"})
        else:
            job = rs.get("current_job")
            detail = (f"on · {job['kind']} {round((job.get('progress') or 0) * 100)}%" if job else "on · idle") \
                if rs["state"] == "on" else rs.get("reason") or "paused"
            comps.append({"name": "Research", "state": "ok" if rs["state"] == "on" else "warn", "detail": detail})
        comps.append({"name": "Analyzer", "state": "stopped", "detail": "not built yet (Phase 2)"})
        mode = mode or self._configured_mode(os.environ.get("BROKER", ""))
        return {"state": state, "mode": mode, "heartbeat_age_s": age, "components": comps, "review_open": None}

    def _configured_mode(self, broker: str) -> str | None:
        """demo / live from <PREFIX>_ENV in .env, for the top bar before the Trader has reported its real account."""
        from ..broker.profiles import load_profile
        try:
            return load_profile(broker.strip().lower(), self.root).env if broker.strip() else None
        except Exception:
            return None

    # ---- the analyzer's tables (Phase 2): empty until it runs ----
    def overview(self) -> dict:
        import os
        return {**self.EMPTY_OVERVIEW, "mode": self._configured_mode(os.environ.get("BROKER", ""))}

    def equity(self, range_: str = "60") -> list[dict]:
        return []

    def daily(self, days: int = 30) -> list[dict]:
        return []

    def leaderboard(self) -> list[dict]:
        return []

    def fit(self) -> dict:
        return {"symbols": [], "rows": []}

    def flags(self) -> list[dict]:
        return []

    def positions(self) -> list[dict]:
        return []

    def families(self) -> list[dict]:
        return []

    def trades(self, **filters) -> list[dict]:
        return []

    def trade_options(self) -> dict:
        return {k: [] for k in ("variant", "symbol", "tf", "side", "exit")}

    def trade(self, trade_id: str) -> dict:
        raise NotFound(trade_id)

    def agent(self) -> dict:
        return {"note": None, "last_night": None, "reviews": [], "experiments": [], "evolution": []}

    def health(self) -> dict:
        return {"window_days": 7, "uptime_pct": None, "reconnects": None, "reconnects_manual": None, "orders_ok": None,
                "orders_rejected": None, "last_publish": None, "gaps": [], "errors": []}

    def review(self) -> list[dict]:
        return []

    def decide(self, item_id: str, decision: str) -> dict:
        item = next((it for it in self.review() if it["id"] == item_id), None)
        if item is None:
            raise NotFound(item_id)
        t = item["target"]
        write_decision(self.root, Target(t["family"], t.get("version")), decision, item["title"])
        return {"queued": True, "message": decision_message(decision, sample=False)}


# ---------------- sample price bars for the trade drawer ----------------
SYMBOL_PRICE = {  # base price, 1R stop distance, digits
    "EURUSD": (1.0850, 0.0012, 5), "GBPUSD": (1.2710, 0.0015, 5), "USDJPY": (148.20, 0.18, 3), "AUDUSD": (0.6620, 0.0010, 5),
    "XAUUSD": (2655.0, 6.0, 2), "US30": (42150.0, 60.0, 1), "NAS100": (20120.0, 45.0, 1), "BTCUSD": (65200.0, 450.0, 2),
    "ETHUSD": (2610.0, 22.0, 2),
}


def synth_trade_detail(t: dict, before: int = 14, after: int = 8) -> dict:
    """Deterministic, plausible bars around a sample trade: entry, exit, SL and TP all consistent with its R."""
    base, dist, digits = SYMBOL_PRICE.get(t["symbol"], (100.0, 1.0, 2))
    rnd = random.Random(t["id"])
    step = timedelta(minutes=TF_MINUTES.get(t["timeframe"], 15))
    held = max(1, t["bars"])
    exit_t = parse_ts(t["closed_at"])
    entry_t = exit_t - step * held
    d = 1 if t["side"] == "long" else -1
    entry = base * (1 + rnd.uniform(-0.01, 0.01))
    r = t["r"]
    rr = r if t["exit_reason"] == "TP" else max(2.0, round(r + 1, 1))
    sl, tp, exit_px = entry - d * dist, entry + d * dist * rr, entry + d * dist * r
    lo_b, hi_b = sorted((sl, tp))
    vol = dist * 0.28

    closes = []
    px = entry - d * rnd.uniform(0, 0.4) * dist               # walk into the entry
    pre = [px]
    for _ in range(before - 1):
        px += rnd.gauss(0, vol)
        pre.append(px)
    shift = entry - pre[-1]
    closes += [p + shift * (i + 1) / before for i, p in enumerate(pre)]
    for k in range(1, held + 1):                               # Brownian bridge entry -> exit
        frac = k / held
        noise = rnd.gauss(0, vol) * math.sqrt(frac * (1 - frac)) * 2.2
        p = entry + (exit_px - entry) * frac + noise
        closes.append(p if k == held else min(max(p, lo_b + 0.1 * dist), hi_b - 0.1 * dist))
    px = exit_px
    for _ in range(after):
        px += rnd.gauss(0, vol)
        closes.append(px)

    bars, prev = [], closes[0] - rnd.gauss(0, vol)
    for i, c in enumerate(closes):
        o = prev
        wick = abs(rnd.gauss(0, vol * 0.6))
        h, l = max(o, c) + wick, min(o, c) - abs(rnd.gauss(0, vol * 0.6))
        in_trade = before <= i < before + held - 1
        if in_trade:
            h, l = min(h, hi_b - 0.05 * dist), max(l, lo_b + 0.05 * dist)
        ts = entry_t + step * (i - before + 1)
        bars.append({"t": ts.strftime("%Y-%m-%dT%H:%M:%SZ"), "o": round(o, digits), "h": round(h, digits),
                     "l": round(l, digits), "c": round(c, digits)})
        prev = c
    return {**t, "bars_held": t["bars"], "digits": digits, "bars": bars,
            "entry": {"t": entry_t.strftime("%Y-%m-%dT%H:%M:%SZ"), "price": round(entry, digits)},
            "exit": {"t": t["closed_at"], "price": round(exit_px, digits)},
            "sl": round(sl, digits), "tp": round(tp, digits)}
