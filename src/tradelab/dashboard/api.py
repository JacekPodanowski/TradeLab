"""Data for the panel: the analyzer's cleaned tables (or fixtures) as JSON-ready dicts.

Every method returns exactly the shape documented in docs/FRONTEND.md §6. FixtureSource serves
fixtures/*.json (DASHBOARD_FIXTURES=1); AnalyzerSource serves the analyzer's tables (data/analyzer/*.json,
written by `tradelab analyze`) and the live Lab state.
"""
import copy
import json
import math
import random
import re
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

    def backtests(self) -> dict:
        return {}

    def trading(self) -> dict:
        return {}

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
    """Reads the analyzer's tables (data/analyzer/*.json, written by `tradelab analyze`) plus the live Lab state.
    Before the analyzer's first run every read returns empty data in the documented shape, so the pages show their
    full layout with "no data" in it."""

    sample = False
    LAB_SYNC_STALE_S = 180
    ANALYZER_STALE_S = 5 * 3600               # a BRIEF is due every 4 h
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
            if rs.get("cores_limit"):                            # the research scheduler (docs/CORES.md)
                on = f"on · {rs.get('cores_in_use', 0)}/{rs['cores_limit']} cores"
            else:
                on = f"on · {job.get('kind', 'job')} {round((job.get('progress') or 0) * 100)}%" if job else "on · idle"
            detail = on if rs["state"] == "on" else rs.get("reason") or "paused"
            comps.append({"name": "Research", "state": "ok" if rs["state"] == "on" else "warn", "detail": detail})
        comps.append(self._analyzer_component(now))
        mode = mode or self._configured_mode(os.environ.get("BROKER", "")) or             {"demo": "demo", "live": "live"}.get(self._doc("overview", {}).get("mode"))     # control/bot.yaml, via the analyzer
        return {"state": state, "mode": mode, "heartbeat_age_s": age, "components": comps,
                "review_open": sum(1 for it in self.review() if not it["decision"])}

    def _configured_mode(self, broker: str) -> str | None:
        """demo / live from <PREFIX>_ENV in .env, for the top bar before the Trader has reported its real account."""
        from ..broker.profiles import load_profile
        try:
            return load_profile(broker.strip().lower(), self.root).env if broker.strip() else None
        except Exception:
            return None

    # ---- the analyzer's tables: data/analyzer/*.json (tradelab analyze); empty shapes until it has run ----
    def _doc(self, name: str, default):
        try:
            return json.loads((self.root / "data" / "analyzer" / f"{name}.json").read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return copy.deepcopy(default)

    def _analyzer_component(self, now: datetime) -> dict:
        run, worker = self._doc("run", {}), self._doc("worker", {})
        if not run.get("at"):
            return {"name": "Analyzer", "state": "stopped", "detail": "not run yet (tradelab analyze)"}
        age = (now - parse_ts(run["at"])).total_seconds()
        nxt = f" · next {parse_ts(worker['next']):%H:%M}" if worker.get("next") else ""
        state = "warn" if run.get("error") or age > self.ANALYZER_STALE_S else "ok"
        what = "failed" if run.get("error") else run.get("kind", "run")
        return {"name": "Analyzer", "state": state, "detail": f"{what} {parse_ts(run['at']):%d %b %H:%M}{nxt}"}

    def overview(self) -> dict:
        import os
        doc = self._doc("overview", self.EMPTY_OVERVIEW)
        return {**self.EMPTY_OVERVIEW, **doc, "mode": self._configured_mode(os.environ.get("BROKER", "")) or doc.get("mode")}

    def equity(self, range_: str = "60") -> list[dict]:
        n = EQUITY_RANGES[range_]
        rows = self._doc("equity", [])
        return rows if n is None else rows[-n:]

    def daily(self, days: int = 30) -> list[dict]:
        return self._doc("daily", [])[-days:]

    def _archived(self) -> set[str]:
        """Families in strategies/archive/ (archive.py): the panel never shows them."""
        adir = self.root / "strategies" / "archive"
        return {d.name for d in adir.iterdir() if d.is_dir()} if adir.is_dir() else set()

    def leaderboard(self) -> list[dict]:
        """Live variants only: no retired version, no archived family (strategies/archive/, archive.py)."""
        arch = self._archived()
        rows = [v for v in self._doc("leaderboard", [])
                if v.get("status") != "retired" and str(v.get("variant", "")).split("@")[0] not in arch]
        return sorted(rows, key=lambda v: v["e"], reverse=True)

    def fit(self) -> dict:
        return self._doc("fit", {"symbols": [], "rows": []})

    def flags(self) -> list[dict]:
        return self._doc("flags", [])

    def _live_positions(self) -> list[dict] | None:
        """The active Trader's open positions as lab-sync last saw them (None when it isn't online)."""
        doc = self._doc_at(self.root / "data" / "lab" / "traders.json")
        t = (doc.get("traders") or {}).get(doc.get("active") or "primary") or {}
        if not t.get("online") or not t.get("last_ok"):
            return None
        if (self.now() - parse_ts(t["last_ok"])).total_seconds() > self.LAB_SYNC_STALE_S:
            return None
        return (t.get("status") or {}).get("positions") or []

    @staticmethod
    def _doc_at(p: Path) -> dict:
        try:
            return json.loads(p.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}

    def positions(self) -> list[dict]:
        """The analyzer's open positions (as of the last pull), narrowed to what the Trader holds now, plus the
        ones it opened since the pull (from their labels). open_r needs the position's profit from the Trader."""
        known = {p["id"]: p for p in self._doc("positions", [])}
        live = self._live_positions()
        if live is None:
            rows = list(known.values())
        else:
            rows = []
            for lp in live:
                p = dict(known.get(str(lp.get("id"))) or {})
                if not p:
                    key = str(lp.get("label") or "").split(":", 2)[-1]
                    variant, _, track = key.partition("|")
                    p = {"id": str(lp.get("id")), "variant": variant or "manual", "symbol": lp.get("symbol"),
                         "timeframe": track.partition("@")[2] or None, "opened_at": None, "risk": None}
                    p["side"] = "long" if lp.get("side") in ("buy", "long") else "short"
                profit = lp.get("profit")
                p["open_r"] = round(profit / p["risk"], 2) if profit is not None and p.get("risk") else None
                rows.append(p)
        return [{k: p.get(k) for k in ("variant", "symbol", "timeframe", "side", "opened_at", "open_r")}
                for p in sorted(rows, key=lambda p: p.get("opened_at") or "", reverse=True)]

    def families(self) -> list[dict]:
        """The analyzer's families without the archived ones, plus every library family it hasn't listed yet (its
        table is refreshed every few hours; a new or archived family shows at once)."""
        arch = self._archived()
        rows = [f for f in self._doc("families", []) if f.get("id") not in arch]
        for f in rows:                                   # a version file the analyzer hasn't listed yet joins too
            have = {v.get("v") for v in f.get("versions") or []}
            for p in self._version_files(f.get("id", "")):
                v = p.name.split(".")[0]
                if v not in have:
                    f["versions"] = [*(f.get("versions") or []), {"v": v, "status": "candidate"}]
        return rows + self._library_families({f.get("id") for f in rows} | arch)

    def _version_files(self, family: str) -> list:
        """strategies/<family>/vN.tsf.yaml, in version order."""
        d = self.root / "strategies" / family
        if not family or not d.is_dir():
            return []
        return sorted(d.glob("v*.tsf.yaml"), key=lambda p: int(re.sub(r"\D", "", p.name.split(".")[0]) or 0))

    def _library_families(self, skip: set) -> list[dict]:
        """strategies/<family>/vN.tsf.yaml the analyzer doesn't know yet, in the analyzer's row shape."""
        import yaml
        sdir = self.root / "strategies"
        trading = self.trading()
        out = []
        for d in sorted(sdir.iterdir() if sdir.is_dir() else []):
            vers = self._version_files(d.name)
            if not d.is_dir() or d.name in skip or d.name.startswith("_") or d.name == "archive" or not vers:
                continue
            try:
                doc = yaml.safe_load(vers[-1].read_text(encoding="utf-8")) or {}
            except (OSError, ValueError):
                continue
            meta, market = doc.get("meta") or {}, doc.get("market") or {}
            scope = meta.get("scope") or {}
            on = trading.get(d.name) is True
            out.append({"id": d.name, "scope": scope.get("type", "general"),
                        "adjusted_for": scope.get("adjusted_for"), "base": scope.get("base"),
                        "description": str(meta.get("description") or "").strip(),
                        "versions": [{"v": p.name.split(".")[0], "status": "champion" if on else "candidate"} for p in vers],
                        "timeframes": [{"tf": tf, "e": None} for tf in market.get("timeframes") or []],
                        "symbols": [{"symbol": sym, "verdict": "OPEN", "e": None, "n": 0} for sym in market.get("symbols") or []],
                        "cap_used": len(vers), "cap_max": 10})
        return out

    def backtests(self) -> dict:
        """{"family@vN": {period: {r, trades, mean_r, ci_r, state}}}: the Lab's backfill grid."""
        try:
            from ..research.backfill import Backfill, load_engine
            grid = Backfill(self.root, self.root / "data", None, load_engine()).grid()
        except Exception:                                # noqa: BLE001  the page shows "—" without it
            return {}
        return {r["row"]: r["periods"] for r in grid.get("rows", [])}

    def traded_versions(self, backtests: dict | None = None) -> dict:
        """{family: {"v1", ...}}: the versions the Trader's bundle carries, as sync/lab.py picks them: an enabled
        family's files minus `prune`, and (given the backfill grid, `backtests`) only versions whose 10Y backtest
        proves them (research/backfill.py is_proven): an untested new version never trades."""
        try:
            import yaml
            fams = (yaml.safe_load((self.root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}).get("families") or {}
        except (OSError, ValueError):
            return {}
        out = {}
        for fam, entry in fams.items():
            entry = entry or {}
            if entry.get("enabled", True) is not False:
                pruned = set(entry.get("prune") or [])
                vs = {p.name.split(".")[0] for p in self._version_files(fam)} - pruned
                if backtests is not None:
                    from ..research.backfill import PROOF, is_proven
                    vs = {v for v in vs if is_proven((backtests.get(f"{fam}@{v}") or {}).get(PROOF))}
                out[fam] = vs
        return out

    def trading(self) -> dict:
        """{family: True (trades on the Trader) | False (backtests only)} from control/portfolio.yaml."""
        try:
            import yaml
            fams = (yaml.safe_load((self.root / "control" / "portfolio.yaml").read_text(encoding="utf-8")) or {}).get("families") or {}
        except (OSError, ValueError):
            return {}
        return {k: (v or {}).get("enabled", True) is not False for k, v in fams.items()}

    def trades(self, **filters) -> list[dict]:
        return filter_trades(self._doc("trades", []), **filters)

    def trade_options(self) -> dict:
        rows = self._doc("trades", [])
        return {k: sorted({t[f] for t in rows}) for k, f in
                (("variant", "variant"), ("symbol", "symbol"), ("tf", "timeframe"), ("side", "side"), ("exit", "exit_reason"))}

    def trade(self, trade_id: str) -> dict:
        t = next((t for t in self._doc("trades", []) if t["id"] == trade_id), None)
        if t is None:
            raise NotFound(trade_id)
        return trade_detail(t, self.root / "data" / "bars")

    def agent(self) -> dict:
        return agent_notes(self.root, self.now())

    def health(self) -> dict:
        h = self._doc("health", {"window_days": 7, "uptime_pct": None, "reconnects": None, "reconnects_manual": None,
                                 "orders_ok": None, "orders_rejected": None, "gaps": [], "errors": []})
        h["last_publish"] = last_publish(self.root)
        return h

    def review(self) -> list[dict]:
        """The analyzer's items, with the decision read from control/portfolio.yaml now (so a click shows at once)."""
        from ..analyzer.flags import decided
        from ..analyzer.load import portfolio
        pf = portfolio(self.root)
        items = self._doc("review", [])
        for it in items:
            it["decision"] = decided(it["target"], pf)
        return items

    def decide(self, item_id: str, decision: str) -> dict:
        item = next((it for it in self.review() if it["id"] == item_id), None)
        if item is None:
            raise NotFound(item_id)
        t = item["target"]
        write_decision(self.root, Target(t["family"], t.get("version")), decision, item["title"])
        return {"queued": True, "message": decision_message(decision, sample=False)}


# ---------------- real data helpers (AnalyzerSource) ----------------
class _CacheOnly:
    """A bar source that never fetches: the panel only reads what the Lab's bar cache already holds."""

    def __init__(self, name: str):
        self.name = name

    def fetch(self, symbol, tf, start, end):
        return []


def _iso(t: datetime) -> str:
    return t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def price_digits(symbol: str, price: float | None) -> int:
    if symbol in SYMBOL_PRICE:
        return SYMBOL_PRICE[symbol][2]
    p = abs(price or 0)
    return 5 if p < 10 else 3 if p < 1000 else 2


def trade_bars(bars_root: Path, symbol: str, tf: str, start: datetime, end: datetime) -> list[dict]:
    """Bid bars from the Lab's cache (data/bars/<broker>/), [] when it doesn't hold that time yet."""
    import os
    from ..market.bar_cache import BarCache
    brokers = [os.environ.get("BROKER", "").strip().lower()] + sorted(p.name for p in bars_root.glob("*") if p.is_dir())
    for name in [b for b in brokers if b and (bars_root / b / symbol).is_dir()][:1]:
        try:
            got = BarCache(bars_root, _CacheOnly(name)).load(symbol, tf, start, end)
        except Exception:
            return []
        return [{"t": _iso(b.time), "o": b.open, "h": b.high, "l": b.low, "c": b.close} for b in got]
    return []


def trade_detail(t: dict, bars_root: Path, before: int = 14, after: int = 8) -> dict:
    """A live trade for the drawer: the recorded prices, and the bars around it from the Lab's bar cache."""
    step = timedelta(minutes=TF_MINUTES.get(t["timeframe"], 15))
    t_out = parse_ts(t["closed_at"])
    t_in = parse_ts(t["opened_at"]) if t.get("opened_at") else t_out
    floor = lambda x: datetime.fromtimestamp(x.timestamp() // step.total_seconds() * step.total_seconds(), timezone.utc)
    bars = trade_bars(bars_root, t["symbol"], t["timeframe"], floor(t_in) - before * step, floor(t_out) + (after + 1) * step)
    if not bars or parse_ts(bars[0]["t"]) > t_in or parse_ts(bars[-1]["t"]) < floor(t_out):
        bars = []                                 # the cache doesn't hold the whole trade yet: no chart beats a wrong one

    def at(x: datetime) -> str:                   # the bar that holds x (the chart marks it)
        held = [b["t"] for b in bars if parse_ts(b["t"]) <= x]
        return held[-1] if held else _iso(floor(x))

    return {**t, "bars_held": t["bars"], "digits": price_digits(t["symbol"], t.get("entry_price")), "bars": bars,
            "entry": {"t": at(t_in), "price": t.get("entry_price")}, "exit": {"t": at(t_out), "price": t.get("exit_price")},
            "sl": t.get("sl"), "tp": t.get("tp")}


def ho_cell(g: dict | None) -> dict | None:
    """A version's 6-month check for the Strategies page (research/gate.py): {r, n, verdict} or None (not opened)."""
    if not g or not g.get("ho_at"):
        return None
    return {"r": g.get("ho_r"), "n": g.get("ho_n"), "verdict": g.get("ho_verdict"), "at": g.get("ho_at")}


def strategy_rows(families: list[dict], board: list[dict], backtests: dict, trading: dict,
                  traded: dict | None = None, gate: dict | None = None) -> list[dict]:
    """The Strategies page: one row per family with its live results (all its versions' trades together), the
    newest version's backtest per period, and per-version detail for the expanded view and the version switch
    (owner, 2026-10-07: clicking a version shows its results and its own status: trading, not traded, backtest only)."""
    out = []
    for f in families:
        fam = f["id"]
        live = [v for v in board if v.get("family") == fam or str(v.get("variant", "")).split("@")[0] == fam]
        n = sum(v.get("n") or 0 for v in live)
        e = sum((v.get("e") or 0) * (v.get("n") or 0) for v in live) / n if n else None
        win = sum((v.get("win_rate") or 0) * (v.get("n") or 0) for v in live) / n if n else None
        versions = []
        for v in f.get("versions") or []:
            key = f"{fam}@{v['v']}"
            lv = next((x for x in live if x.get("variant") == key), None)
            on = trading.get(fam) is True and (traded is None or fam not in traded or v["v"] in traded[fam])
            state = "trading" if on else "not traded" if trading.get(fam) is True else "backtest only"
            # replaced = pruned in a family that trades (the analyzer's "retired" also covers a backtest-only family)
            replaced = trading.get(fam) is True and v.get("status") == "retired"
            versions.append({**v, "key": key, "live": lv, "bt": backtests.get(key) or {}, "state": state,
                             "replaced": replaced, "old": v.get("status") == "retired",
                             "ho": ho_cell((gate or {}).get(key))})
        newest = next((x for x in reversed(versions) if x["bt"]), versions[-1] if versions else None)
        # the version shown first (owner, 2026-10-07): the one that trades (the newest of them), else the newest tested
        sel = next((x for x in reversed(versions) if x["state"] == "trading"), newest)
        out.append({**f, "ho": (sel or {}).get("ho") if sel else None, "trading": trading.get(fam), "live": {"n": n, "e": e, "win_rate": win},
                    "bt": (newest or {}).get("bt") or {}, "bt_version": (newest or {}).get("v"), "version_rows": versions,
                    "sel": (sel or {}).get("v")})
    return sorted(out, key=lambda r: (r["trading"] is not True, -(((r["bt"].get("3Y") or {}).get("mean_r")) or -9)))


REVIEW_LINE = re.compile(r"^\s*[-*]?\s*(\d{2}:\d{2})\s*(?:UTC)?\s*[·|:-]?\s*(quick|deep)\b\s*[·|:-]?\s*(.*)$", re.I)


SENTENCE_END = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9*(])")


def manager_review(root: Path) -> dict | None:
    """research/review.md, the last agent run's short summary (EXECUTOR.md / INVENTOR.md, end of every run): a front
    matter (`at`, `lab`, `by`: Executor or Inventor), a `# title`, then one paragraph of at most 5 sentences with the important things in
    **bold**. More than 5 sentences are cut to 5."""
    p = root / "research" / "review.md"
    try:
        text = p.read_text(encoding="utf-8")
    except OSError:
        return None
    meta, body = {}, text
    if text.startswith("---"):
        head, _, body = text[3:].partition("\n---")
        for ln in head.splitlines():
            k, sep, v = ln.partition(":")
            if sep:
                meta[k.strip()] = v.strip()
    title, rest = None, []
    for ln in body.splitlines():
        if ln.startswith("# ") and title is None:
            title = ln[2:].strip()
        elif ln.strip() and not ln.lstrip().startswith("#"):
            rest.append(re.sub(r"^\s*[-*]\s+", "", ln).strip())
    sentences = [s.strip() for s in SENTENCE_END.split(" ".join(rest)) if s.strip()][:5]
    summary = " ".join(sentences)
    if not title and not summary:
        return None
    return {"at": meta.get("at"), "lab": meta.get("lab"), "by": meta.get("by"), "title": title, "summary": summary, "sentences": sentences}


def agent_notes(root: Path, now: datetime) -> dict:
    """The Executor's notes from research/journal/<date>.md: the latest file is the daily note; its '- ' bullets are
    the "Last night" card; lines like `- 16:00 quick: no action` in today's file are the reviews (docs/FRONTEND.md)."""
    out = {"note": None, "last_night": None, "reviews": [], "experiments": [], "evolution": [],
           "review": manager_review(root)}
    files = sorted(p for p in (root / "research" / "journal").glob("*.md") if re.fullmatch(r"\d{4}-\d{2}-\d{2}", p.stem))
    if not files:
        return out
    last = files[-1]
    text = last.read_text(encoding="utf-8")
    out["note"] = {"date": last.stem, "path": f"research/journal/{last.name}", "markdown": text}
    bullets = [re.sub(r"^\s*[-*]\s+", "", ln).strip() for ln in text.splitlines()
               if re.match(r"^\s*[-*]\s+", ln) and not REVIEW_LINE.match(ln)]
    if bullets:
        out["last_night"] = {"at": f"{last.stem}T00:00:00Z", "bullets": bullets[:5]}
    today = root / "research" / "journal" / f"{now:%Y-%m-%d}.md"
    if today.exists():
        for ln in today.read_text(encoding="utf-8").splitlines():
            if m := REVIEW_LINE.match(ln):
                out["reviews"].append({"time": f"{now:%Y-%m-%d}T{m[1]}:00Z", "kind": m[2].lower(), "outcome": m[3].strip()})
        out["reviews"].sort(key=lambda r: r["time"], reverse=True)
    return out


def last_publish(root: Path) -> dict | None:
    """The last commit that touched results/ (what the Executor and GitHub see)."""
    import subprocess
    try:
        got = subprocess.run(["git", "log", "-1", "--format=%cI|%h", "--", "results"], cwd=root, capture_output=True,
                             text=True, timeout=10)
    except (OSError, subprocess.SubprocessError):
        return None
    if got.returncode or "|" not in got.stdout:
        return None
    at, commit = got.stdout.strip().split("|", 1)
    return {"at": _iso(parse_ts(at)), "commit": commit}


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
