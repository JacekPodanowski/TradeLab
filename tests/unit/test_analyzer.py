"""The analyzer (Part 3): known journal rows -> known metrics, reports within budget, NEEDS_ACTION computed.

`SyntheticLab` builds a small repo (control/, config/, strategies/) and a Lab database with Trader rows in the
shape execution/trading.py and node/runtime.py write them; tests/dashboard reuses it.
"""
import csv
import io
import json
import math
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest

from tradelab.analyzer import run
from tradelab.backtest.engine import COSTS_V
from tradelab.analyzer.clean import clean_trades
from tradelab.analyzer.health import down_spans, errors, health
from tradelab.analyzer.reports import BUDGET
from tradelab.analyzer.service import due, last_due, slots
from tradelab.analyzer.stats import clustered_se, max_drawdown, profit_factor, summarize, t_quantile, verdict
from tradelab.sync.labdb import LabDB

UTC = timezone.utc
NOW = datetime(2026, 10, 20, 15, 45, tzinfo=UTC)

STRATEGY = """tsf: "1.0"
meta:
  id: {fam}
  version: {v}
  scope: {scope}
  description: {desc}
market:
  symbols: [EURUSD, XAUUSD]
  timeframes: [M5, M15]
"""


class SyntheticLab:
    """A repo root + a SQLite Lab database; add Trader rows, then `run(...)`."""

    def __init__(self, root: Path, families=("alpha", "beta")):
        self.root, self.data, self.seq, self.rows = root, root / "data", 0, []
        (root / "control").mkdir(parents=True, exist_ok=True)
        (root / "config").mkdir(exist_ok=True)
        (root / "control" / "bot.yaml").write_text("mode: demo\nrisk: {mode: fixed_money, per_trade: 100}\n"
                                                   "schedule: {analyze_at: '22:15', brief_every_hours: 4, brief_minute: 45}\n")
        (root / "control" / "safety.yaml").write_text("kill_drawdown_pct: 20\n")
        (root / "control" / "evolution.yaml").write_text("limits: {max_variants_per_family: 10}\n")
        self.portfolio({})
        (root / "config" / "costs.yaml").write_text("symbols:\n  EURUSD: {spread: 0.00002, commission: 0.00007, slippage: 0.00002}\n"
                                                    "  XAUUSD: {spread: 0.15, commission: 0.07, slippage: 0.10}\n")
        for fam in families:
            self.strategy(fam, 1)
        self.db = LabDB(f"sqlite:///{(root / 'lab.db').as_posix()}")

    def strategy(self, fam: str, v: int, scope: str = "{type: general}", desc: str = "A test strategy."):
        p = self.root / "strategies" / fam / f"v{v}.tsf.yaml"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(STRATEGY.format(fam=fam, v=v, scope=scope, desc=desc))

    def portfolio(self, families: dict):
        (self.root / "control" / "portfolio.yaml").write_text("families:\n" + "".join(
            f"  {k}: {json.dumps(v)}\n" for k, v in families.items()) if families else "families: {}\n")

    def add(self, kind: str, t: datetime, data: dict, ref=None):
        self.seq += 1
        self.rows.append({"seq": self.seq, "time": t.isoformat(), "kind": kind, "ref": ref, "data": data})

    def trade(self, strategy: str, r: float, exit_t: datetime, symbol="EURUSD", tf="M15", pid=None, exit_reason=None,
              side="long", risk=100.0, spread=0.00002, slippage=0.00001, commission=-0.7, entry=1.1, dist=0.001, **extra):
        pid = pid or f"p{self.seq + 1}"
        sgn = 1 if side == "long" else -1
        opened = exit_t - timedelta(minutes=45)
        data = {"position_id": pid, "key": f"{strategy}|{symbol}@{tf}", "strategy": strategy, "symbol": symbol, "tf": tf,
                "side": side, "lots": 1.0, "entry": entry, "exit": entry + sgn * r * dist, "initial_sl": entry - sgn * dist,
                "initial_tp": entry + sgn * 2 * dist, "open_time": opened.isoformat(), "opened_at": opened.isoformat(),
                "exit_time": exit_t.isoformat(), "pnl": r * risk, "commission": commission, "risk_money": risk, "r": r,
                "price_r": r, "exit_reason": exit_reason or ("TP" if r > 0 else "SL"), "spread_entry": spread,
                "slippage": slippage, "context": {"session": "LDN"}, **extra}
        self.add("open", opened, {k: data[k] for k in ("position_id", "key", "strategy", "symbol", "tf", "side", "entry",
                                                         "initial_sl", "risk_money")} | {"sl": data["initial_sl"]}, pid)
        self.add("trade", exit_t, data, pid)
        return pid

    def equity(self, t: datetime, eq: float):
        self.add("equity", t, {"balance": eq, "equity": eq, "positions": 0})

    def event(self, t: datetime, code: str, **data):
        self.add("event", t, {"code": code, **data})

    def order(self, t: datetime, ok: bool, code: str = "", symbol="EURUSD"):
        self.add("order", t, {"key": "alpha@v1|EURUSD@M15", "symbol": symbol, "ok": ok, "code": code, "message": "invalid stops"})

    def flush(self):
        self.db.store("pc", "s1", self.rows)
        self.rows = []

    def run(self, kind="nightly", now=NOW):
        self.flush()
        return run(self.root, self.db.engine, kind=kind, now=now, data=self.data)

    def read(self, name: str) -> str:
        return (self.root / "results" / name).read_text(encoding="utf-8")


def steady(lab: SyntheticLab, strategy="alpha@v1", n=120, start=NOW - timedelta(days=60), win=2.0, loss=-1.0, every=2,
           symbol="EURUSD", tf="M15"):
    """n trades, alternating +win / loss (every `every`-th a win), one every 12 h, plus equity rows."""
    for i in range(n):
        t = start + timedelta(hours=12 * i)
        lab.trade(strategy, win if i % every == 0 else loss, t, symbol=symbol, tf=tf)
    return start


@pytest.fixture
def lab(tmp_path):
    return SyntheticLab(tmp_path)


# ---------------- statistics ----------------
@pytest.mark.parametrize("p,df,want", [(0.975, 1, 12.706), (0.975, 2, 4.303), (0.975, 3, 3.182), (0.975, 10, 2.228),
                                       (0.95, 29, 1.699), (0.975, 100, 1.984), (0.95, 5, 2.015), (0.975, 4000, 1.9606)])
def test_t_quantile_matches_the_tables(p, df, want):
    assert t_quantile(p, df) == pytest.approx(want, abs=0.0005)


def test_day_clustered_standard_error_by_hand():
    se, k = clustered_se([1.0, -1.0, 2.0, 0.0], ["a", "a", "b", "b"])
    assert k == 2 and se == pytest.approx(0.5)              # residual sums -1, +1 -> 2/1 * 2 / 16 = 0.25
    rs = [1.0, -1.0, 2.0, 0.5, -0.3]
    se, _ = clustered_se(rs, list(range(5)))                # every trade its own day = the classic SD / sqrt(n)
    mean = sum(rs) / 5
    assert se == pytest.approx(math.sqrt(sum((r - mean) ** 2 for r in rs) / 4) / math.sqrt(5))
    assert clustered_se([1.0, 2.0], ["a", "a"]) == (None, 1)   # one day: no interval


def test_clustering_widens_the_interval_when_a_day_moves_together():
    rs = [1.0] * 5 + [-1.0] * 5 + [1.0] * 5 + [-1.0] * 5
    iid = summarize(rs, list(range(20)))
    by_day = summarize(rs, ["d1"] * 5 + ["d2"] * 5 + ["d3"] * 5 + ["d4"] * 5)
    assert by_day["ci_hi"] - by_day["ci_lo"] > 2 * (iid["ci_hi"] - iid["ci_lo"])


def test_summary_of_known_trades():
    s = summarize([2.0, -1.0, -1.0, 2.0, -1.0], ["a", "a", "b", "c", "c"])
    assert (s["n"], s["wins"], s["win_rate"]) == (5, 2, 40.0)
    assert s["e"] == pytest.approx(0.2) and s["pf"] == pytest.approx(4 / 3) and s["max_dd_r"] == -2.0
    assert s["e30"] is None and s["total_r"] == pytest.approx(1.0) and s["days"] == 3 and not s["conclusive"]
    assert s["ci_lo"] < s["e"] < s["ci_hi"] and s["ci90_lo"] == s["ci_lo"]      # CONF = 0.90: one level
    assert max_drawdown([1, -2, 1, -1, 3]) == -2 and profit_factor([1, 2]) is None


def test_no_verdict_below_100_trades():
    def s(n):
        return summarize([1.0 if i % 2 else 0.5 for i in range(n)], [i // 3 for i in range(n)])
    assert verdict(s(99)) == "OPEN" and verdict(s(100)) == "FAV"
    assert verdict(summarize([-1.0 if i % 2 else -0.5 for i in range(100)], list(range(100)))) == "AVOID"


# ---------------- clean ----------------
def test_clean_dedupes_drops_manual_and_computes_costs(lab):
    t = NOW - timedelta(days=1)
    lab.trade("alpha@v1", -1.0, t, pid="A", spread=0.0002, slippage=0.0001, commission=-7.0)
    lab.trade("alpha@v1", -1.0, t, pid="A")                              # the backup Trader recorded it too
    lab.trade("", 1.0, t, pid="M")                                      # a manual position
    lab.trade("alpha@v1", 2.0, t + timedelta(hours=1), pid="B", exit_reason="OFFLINE_TP")   # its r is removed below
    rows = [r["data"] | {"seq": r["seq"], "time": r["time"]} for r in lab.rows if r["kind"] == "trade"]
    rows[3]["r"] = None
    got, dropped = clean_trades(rows)
    assert [t["id"] for t in got] == ["A", "B"] and dropped == {"duplicate": 1, "manual": 1, "no_r": 0}
    a, b = got
    assert a["cost_r"] == pytest.approx(0.2 + 0.1 + 0.07)                # spread/dist + slip/dist + |comm|/risk
    assert b["r"] == 2.0 and b["r_src"] == "price" and b["offline"] and b["bars"] == 3


# ---------------- health ----------------
def test_uptime_counts_gaps_missed_bars_and_restarts():
    t0 = NOW - timedelta(days=1)
    ev = [{"time": t0.isoformat(), "code": "TRADER_STARTED"}, {"time": t0.isoformat(), "code": "BROKER_CONNECTED"},
          {"time": (t0 + timedelta(hours=2)).isoformat(), "code": "GAP", "start": (t0 + timedelta(hours=1)).isoformat(),
           "end": (t0 + timedelta(hours=2)).isoformat()},
          {"time": (t0 + timedelta(hours=2)).isoformat(), "code": "NOT_EVALUATED", "start": (t0 + timedelta(minutes=110)).isoformat(),
           "end": (t0 + timedelta(minutes=129)).isoformat(), "minutes": 20},            # 110..130: 10 min past the GAP
          {"time": (t0 + timedelta(hours=8)).isoformat(), "code": "TRADER_STARTED"},     # stopped at 6h (last row)
          {"time": (t0 + timedelta(hours=8)).isoformat(), "code": "BROKER_CONNECTED"},
          {"time": (t0 + timedelta(hours=9)).isoformat(), "code": "BROKER_LOST", "error": "socket closed"},
          {"time": (t0 + timedelta(hours=9)).isoformat(), "code": "BROKER_CONNECTED"}]
    eq = [{"time": (t0 + timedelta(minutes=15 * i)).isoformat(), "equity": 1.0} for i in range(0, 25)]    # up to 6h
    eq += [{"time": (t0 + timedelta(hours=8, minutes=15 * i)).isoformat(), "equity": 1.0} for i in range(0, 65)]   # to 24h
    h = health(ev, eq, [], [], [], start=t0 - timedelta(days=7))
    down = 60 + 10 + 120                                   # gap + the NOT_EVALUATED minutes past it + the restart
    assert h["gap_s"] == down * 60 and h["uptime_pct"] == pytest.approx(100 * (1 - down / (24 * 60)))
    assert [g["why"] for g in h["gaps"]] == ["RESTART", "GAP+NOT_EVALUATED"] and h["reconnects"] == 1
    assert h["errors"] == [{"code": "BROKER_LOST", "count": 1, "first": h["errors"][0]["first"], "last": h["errors"][0]["last"],
                            "example": "socket closed"}]
    assert len(down_spans(ev, [])) == 1                     # without rows to date the stop: only the GAP span


def test_errors_are_grouped_by_code():
    t = NOW.isoformat()
    orders = [{"time": t, "ok": False, "code": "10016", "symbol": "XAUUSD", "message": "invalid stops"}] * 3 + \
             [{"time": t, "ok": True}]
    got = errors([{"time": t, "code": "LOOP_ERROR", "error": "boom"}, {"time": t, "code": "TRADE_OPENED"}], orders)
    assert [(g["code"], g["count"]) for g in got] == [("ORD_10016", 3), ("LOOP_ERROR", 1)]
    assert got[0]["example"] == "XAUUSD invalid stops"


# ---------------- a whole run ----------------
def test_known_trades_give_known_metrics(lab):
    steady(lab)                                            # 60 x +2R, 60 x -1R: E +0.50, WR 50, PF 2.0
    lab.equity(NOW - timedelta(days=61), 1_000_000)
    lab.equity(NOW - timedelta(hours=1), 1_006_000)
    got = lab.run()
    assert got["trades"] == 120 and got["kind"] == "nightly"
    summary = lab.read("SUMMARY.md")
    row = next(ln for ln in summary.splitlines() if ln.startswith("|alpha@v1|"))
    cells = row.strip("|").split("|")
    assert cells[1:5] == ["★", "120", "50", "+0.50"] and cells[6] == "2.0" and cells[-1] == "FAV"
    lo, hi = (float(x) for x in cells[5].split(".."))
    assert 0 < lo < 0.5 < hi
    trades = list(csv.DictReader(io.StringIO(lab.read("data/trades.csv"))))
    assert len(trades) == 120 and trades[0]["variant"] == "alpha@v1" and float(trades[0]["r"]) == 2.0
    board = json.loads((lab.data / "analyzer" / "leaderboard.json").read_text())
    assert board[0]["variant"] == "alpha@v1" and board[0]["n"] == 120 and board[0]["e"] == 0.5 and board[0]["pf"] == 2.0
    fit = json.loads((lab.data / "analyzer" / "fit.json").read_text())
    assert fit["rows"][0]["cells"]["EURUSD"]["verdict"] == "FAV"
    ov = json.loads((lab.data / "analyzer" / "overview.json").read_text())
    assert ov["trades_all"] == 120 and ov["e_all"] == 0.5 and ov["cum_r"] == 60.0 and ov["equity"] == 1_006_000
    assert (lab.root / "results" / "families" / "alpha.md").exists()
    assert (lab.root / "results" / "history" / f"{NOW.isocalendar()[0]}-W{NOW.isocalendar()[1]:02d}" / "SUMMARY.md").exists()


def test_below_100_trades_nothing_is_concluded(lab):
    steady(lab, n=60)
    lab.run()
    row = next(ln for ln in lab.read("SUMMARY.md").splitlines() if ln.startswith("|alpha@v1|"))
    assert row.endswith("|n<100|")
    assert json.loads((lab.data / "analyzer" / "fit.json").read_text())["rows"][0]["cells"]["EURUSD"]["verdict"] == "OPEN"


def test_money_on_demo_with_its_base_and_never_on_live(lab):
    steady(lab, n=20)
    lab.equity(NOW - timedelta(days=61), 1_000_000)
    lab.equity(NOW - timedelta(hours=1), 1_002_500)
    lab.run()
    assert "eq 1,002,500 (" in lab.read("BRIEF.md") and "+2,500 since start; base 1,000,000 demo)" in lab.read("BRIEF.md")
    assert "base 1,000,000 demo" in lab.read("SUMMARY.md") and "| P/L " in lab.read("SUMMARY.md")
    assert list(csv.DictReader(io.StringIO(lab.read("data/trades.csv"))))[0]["pnl"] == "200.0"
    bot = lab.root / "control" / "bot.yaml"                       # a live account: % and R only (results/ goes to git)
    bot.write_text(bot.read_text().replace("mode: demo", "mode: live"))
    lab.run()
    for p in (lab.root / "results").rglob("*"):
        if p.is_file() and "history" not in p.parts:
            text = p.read_text(encoding="utf-8")
            assert "1,002,500" not in text and "1,000,000" not in text and "P/L" not in text, p
    assert list(csv.DictReader(io.StringIO(lab.read("data/trades.csv"))))[0]["pnl"] == ""


def test_retirement_flag_and_review_item(lab):
    steady(lab, "beta@v1", n=40, win=1.0, every=5)          # 8 x +1, 32 x -1: E -0.60
    lab.run()
    flags = json.loads((lab.data / "analyzer" / "flags.json").read_text())
    assert {"code": "RETIRE?", "item": "beta@v1"}.items() <= next(f for f in flags if f["code"] == "RETIRE?").items()
    assert "prune" in lab.read("REVIEW.md").lower() and "beta@v1" in lab.read("REVIEW.md")
    review = json.loads((lab.data / "analyzer" / "review.json").read_text())
    assert review[0]["target"] == {"family": "beta", "version": 1} and review[0]["decision"] is None
    lab.portfolio({"beta": {"enabled": True, "prune": ["v1"]}})      # decided: no longer open, no flag on a retired one
    lab.run()
    assert "nothing to decide" in lab.read("REVIEW.md")
    assert not [f for f in json.loads((lab.data / "analyzer" / "flags.json").read_text()) if f["code"] == "RETIRE?"]


def test_needs_action_is_computed(lab):
    steady(lab, n=30, start=NOW - timedelta(days=20))
    lab.equity(NOW - timedelta(days=21), 1_000_000)
    lab.equity(NOW - timedelta(minutes=20), 1_000_000)
    lab.run()
    later = NOW + timedelta(hours=4)
    lab.equity(later - timedelta(minutes=20), 1_000_000)
    assert lab.run("brief", later)["needs_action"] is False           # nothing new since the last BRIEF
    assert "NEEDS_ACTION no" in lab.read("BRIEF.md")
    later += timedelta(hours=4)
    lab.order(later - timedelta(hours=1), ok=False, code="10016")
    lab.equity(later - timedelta(minutes=20), 1_000_000)
    got = lab.run("brief", later)
    brief = lab.read("BRIEF.md")
    assert got["needs_action"] and "NEEDS_ACTION yes" in brief
    assert any(ln.startswith("WHY 1 ") and "ORD_10016" in ln and "HEALTH.md#errors" in ln for ln in brief.splitlines())
    assert (lab.root / "results" / "history" / "brief" / f"{later - timedelta(hours=4):%Y-%m-%dT%H%M}Z.md").exists()


def test_a_big_loss_in_the_window_needs_action(lab):
    for i in range(12):
        lab.trade("alpha@v1", -1.0, NOW - timedelta(minutes=10 * i + 5))
    got = lab.run("brief")
    assert any("below -10R" in w for w in got["why"])


def test_reports_stay_within_their_budgets(lab):
    for f in range(60):
        lab.strategy(f"fam{f:02d}", 1)
        for i in range(12):
            lab.trade(f"fam{f:02d}@v1", -1.0 if i % 3 else 1.0, NOW - timedelta(hours=i * 7 + f), symbol=["EURUSD", "XAUUSD"][i % 2],
                      tf=["M5", "M15", "H1"][i % 3], slippage=0.01)
        for k in range(10):
            lab.order(NOW - timedelta(hours=2, minutes=k), ok=False, code=f"E{k}{f}")
    for i in range(40):
        lab.event(NOW - timedelta(hours=3, minutes=i * 3), "GAP", start=(NOW - timedelta(hours=3, minutes=i * 3)).isoformat(),
                  end=(NOW - timedelta(hours=3, minutes=i * 3 - 2)).isoformat())
    lab.run()
    for name, budget in BUDGET.items():
        files = list((lab.root / "results" / "families").glob("*.md")) if name == "family" else [lab.root / "results" / name]
        assert files
        for p in files:
            n = len(p.read_text(encoding="utf-8").splitlines())
            assert n <= budget, f"{p.name}: {n} lines > {budget}"


def test_backtest_cells_are_read_and_the_holdout_never(lab):
    d = lab.data / "research" / "backfill" / "alpha" / "v1"
    d.mkdir(parents=True)
    rs = [2.0 if i % 3 == 0 else -1.0 for i in range(90)] + [1.5] * 30
    (d / "EURUSD_M15_1Y.json").write_text(json.dumps({"cell": "alpha@v1|EURUSD|M15|1Y", "start": "2025-01-01T00:00:00+00:00",
                                                      "end": "2026-01-01T00:00:00+00:00", "r": sum(rs), "trades": len(rs),
                                                      "pf": 1.2, "max_dd_r": -8.0, "sd_r": 1.4, "trades_r": rs,
                                                      "exits": {"SL": 60, "TP": 60}, "skipped": 0, "costs_v": COSTS_V}))
    (d / "GBPUSD_M15_1Y.json").write_text(json.dumps({"r": 50.0, "trades": 150, "sd_r": 1.0, "trades_r": [1 / 3] * 150}))
    (d / "EURUSD_M15_1Y.costs_v1.json").write_text(json.dumps({"r": 77.0, "trades": 300}))   # kept old result
    (d / "EURUSD_M15_HO.json").write_text(json.dumps({"r": 99.0, "trades": 200, "sd_r": 1.0, "trades_r": [0.5] * 200}))
    lab.run()
    rows = list(csv.DictReader(io.StringIO(lab.read("data/backtests.csv"))))
    assert [(r["variant"], r["symbol"], r["period"], r["n"]) for r in rows] ==         [("alpha@v1", "EURUSD", "1Y", "120"), ("alpha@v1", "ALL", "1Y", "120")]   # GBPUSD: cost model 1; ALL: T-119
    assert float(rows[0]["e"]) == pytest.approx(sum(rs) / 120, abs=1e-4) and rows[0]["verdict"] in ("OPEN", "FAV")
    assert rows[0]["score"] == "" and rows[1]["tracks"] == "1"          # no trade log: no score
    assert "alpha@v1|EURUSD@M15|1Y|120|" in lab.read("SUMMARY.md") and "HO" not in lab.read("families/alpha.md")


# ---------------- memory (T-162): one version's cells at a time, the BRIEF reuses the nightly tables ----------------
def _cell(lab, fam, v, sym="EURUSD", n=120):
    d = lab.data / "research" / "backfill" / fam / f"v{v}"
    d.mkdir(parents=True, exist_ok=True)
    rs = [2.0 if i % 3 == 0 else -1.0 for i in range(n)]
    (d / f"{sym}_M15_1Y.json").write_text(json.dumps({"r": sum(rs), "trades": n, "sd_r": 1.4, "trades_r": rs,
                                                       "costs_v": COSTS_V}))


def test_backtest_cells_come_one_version_at_a_time(lab):
    from tradelab.analyzer import load
    _cell(lab, "alpha", 1)
    _cell(lab, "alpha", 1, "XAUUSD")
    _cell(lab, "beta", 1)
    groups = [[c["variant"] for c in cs] for cs in load.backtest_groups(lab.data, costs_v=COSTS_V)]
    assert groups == [["alpha@v1", "alpha@v1"], ["beta@v1"]]
    assert len(load.backtests(lab.data, costs_v=COSTS_V)) == 3


def test_the_brief_reuses_the_nightly_backtest_tables(lab):
    _cell(lab, "alpha", 1)
    lab.run("nightly")
    assert (lab.data / "analyzer" / "backtests.json").exists()
    import shutil
    shutil.rmtree(lab.data / "research" / "backfill")                    # a BRIEF reads no cell
    lab.run("brief", NOW + timedelta(hours=4))
    rows = json.loads((lab.data / "analyzer" / "backtests.json").read_text())["rows"]
    assert [r["variant"] for r in rows] == ["alpha@v1"]
    lab.run("nightly", NOW + timedelta(days=1))                         # the nightly run works them out again
    assert json.loads((lab.data / "analyzer" / "backtests.json").read_text())["rows"] == []


def test_the_run_keeps_only_the_signal_decisions_of_the_last_week(lab):
    from tradelab.analyzer import load
    lab.add("decision", NOW - timedelta(days=1), {"key": "k", "strategy": "alpha@v1", "outcome": "SPREAD", "sl": 1.0})
    lab.add("decision", NOW - timedelta(days=1), {"key": "k", "strategy": "alpha@v1", "outcome": "NO_SIGNAL"})
    lab.add("decision", NOW - timedelta(days=9), {"key": "k", "strategy": "alpha@v1", "outcome": "SPREAD", "sl": 1.0})
    lab.flush()
    j = load.journal(lab.db.engine, since=(NOW - timedelta(days=30)).isoformat(),
                     signals_since=(NOW - timedelta(days=7)).isoformat())
    assert [(d["outcome"], d["sl"]) for d in j.decisions] == [("SPREAD", 1.0)]


def test_a_run_records_its_own_memory_peak(lab, monkeypatch):
    import tradelab.research.memory as M
    monkeypatch.setattr(M, "reset_peak", lambda: True)
    monkeypatch.setattr(M, "own_peak_mb", lambda: 321)
    lab.run()
    assert json.loads((lab.data / "analyzer" / "run.json").read_text())["peak_mb"] == 321
    assert json.loads((lab.data / "analyzer" / "peaks.jsonl").read_text().splitlines()[-1])["peak_mb"] == 321


def test_a_due_run_waits_for_room_on_the_machine(lab, tmp_path):
    from tradelab.analyzer import service as S
    meminfo = tmp_path / "meminfo"
    meminfo.write_text("MemTotal: 8000000 kB\nMemAvailable:  512000 kB\n")
    assert S.mem_available_mb(str(meminfo)) == 500 and S.mem_available_mb(str(tmp_path / "none")) is None
    (lab.data / "analyzer").mkdir(parents=True, exist_ok=True)
    (lab.data / "analyzer" / "run.json").write_text(json.dumps({"peak_mb": 600}))
    assert S.room_need_mb(lab.data) == int(600 * S.ROOM_MARGIN)
    assert not S.room_ok(lab.data, 0, available=lambda: 500)            # 780 MB needed, 500 free: it waits
    assert S.room_ok(lab.data, S.ROOM_WAIT_S, available=lambda: 500)    # but never longer than ROOM_WAIT_S
    assert S.room_ok(lab.data, 0, available=lambda: 2000) and S.room_ok(lab.data, 0, available=lambda: None)


def test_an_empty_lab_still_writes_every_report(lab):
    got = lab.run()
    assert got["trades"] == 0
    for name in ("BRIEF.md", "SUMMARY.md", "REVIEW.md", "HEALTH.md", "data/trades.csv"):
        assert (lab.root / "results" / name).exists()
    assert "(no closed live trades yet)" in lab.read("SUMMARY.md")
    ov = json.loads((lab.data / "analyzer" / "overview.json").read_text())
    assert ov["equity"] is None and ov["trades_all"] is None


# ---------------- the schedule ----------------
def test_schedule_slots_and_catch_up(lab):
    briefs, nightly = slots({"brief_every_hours": 4, "brief_minute": 45, "analyze_at": "22:15"})
    assert briefs == [(3, 45), (7, 45), (11, 45), (15, 45), (19, 45), (23, 45)] and nightly == (22, 15)
    assert last_due(briefs, datetime(2026, 10, 20, 2, 0, tzinfo=UTC)) == datetime(2026, 10, 19, 23, 45, tzinfo=UTC)
    assert due(lab.root, lab.data, NOW) == "nightly"                     # never ran: the full run first
    lab.run("nightly", datetime(2026, 10, 19, 22, 15, tzinfo=UTC))
    assert due(lab.root, lab.data, datetime(2026, 10, 19, 23, 0, tzinfo=UTC)) is None
    assert due(lab.root, lab.data, datetime(2026, 10, 19, 23, 46, tzinfo=UTC)) == "brief"
    assert due(lab.root, lab.data, datetime(2026, 10, 20, 22, 20, tzinfo=UTC)) == "nightly"   # slept through it


def test_cli_runs_the_analyzer(lab, monkeypatch, capsys):
    from tradelab.cli import main
    steady(lab, n=10)
    lab.flush()
    monkeypatch.setenv("TRADELAB_ROOT", str(lab.root))
    monkeypatch.setenv("LAB_DB_URL", f"sqlite:///{(lab.root / 'lab.db').as_posix()}")
    monkeypatch.delenv("TRADELAB_DATA", raising=False)
    assert main(["analyze"]) == 0
    assert "analyzer nightly: 10 trades" in capsys.readouterr().out
    assert main(["analyze", "--brief"]) == 0 and (lab.root / "results" / "BRIEF.md").exists()


# ---------------- shadow outcomes (Part 2's backtest.shadow on the Lab's M1 cache) ----------------
def _m1_cache(root: Path, symbol: str, start: datetime, minutes: int, spike_at: int):
    """Flat 1.1000 bid bars with one minute reaching 1.1030 at `spike_at`."""
    import gzip
    d = root / "data" / "bars" / "icmarkets" / symbol / "M1"
    d.mkdir(parents=True, exist_ok=True)
    with gzip.open(d / f"{start:%Y-%m}.csv.gz", "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "open", "high", "low", "close", "volume"])
        for i in range(minutes):
            hi = 1.1030 if i == spike_at else 1.1002
            w.writerow([int((start + timedelta(minutes=i)).timestamp()), 1.1, hi, 1.0998, 1.1, 5])
    (d / "coverage.json").write_text(json.dumps([[start.timestamp(), (start + timedelta(minutes=minutes)).timestamp()]]))


def test_shadow_outcomes_fill_from_the_bar_cache(lab):
    exit_t = NOW.replace(hour=10, minute=0)               # opened 09:15, the real trade closed on a moved stop at +0.5R
    lab.trade("alpha@v1", 0.5, exit_t, exit_reason="TRAIL")
    _m1_cache(lab.root, "EURUSD", exit_t.replace(hour=9, minute=0), 50, spike_at=55)     # ends 09:50: before the exit
    lab.run()
    assert list(csv.DictReader(io.StringIO(lab.read("data/trades.csv"))))[0]["static_bracket_r"] == ""   # not known yet
    _m1_cache(lab.root, "EURUSD", exit_t.replace(hour=9, minute=0), 180, spike_at=55)    # the TP (1.1020) at 09:55
    lab.run()
    row = list(csv.DictReader(io.StringIO(lab.read("data/trades.csv"))))[0]
    assert 1.8 < float(row["static_bracket_r"]) < 2.0 and row["no_manage_r"] == row["static_bracket_r"]   # 2R less costs
    assert "|alpha@v1|1|+0.50|+1." in lab.read("families/alpha.md")
    assert json.loads((lab.data / "analyzer" / "shadow.json").read_text())      # kept: computed once


def test_shadow_stats_measure_each_management_modes_sd():
    from tradelab.analyzer.metrics import shadow_stats
    # managed: small wins and full losses; the untouched bracket: -1R / +1.5R (the partner's TB-1 #14)
    ts_ = [{"r": r, "static_bracket_r": b, "no_manage_r": b} for r, b in
           [(0.3, 1.5), (0.3, 1.5), (0.3, -1.0), (-1.0, -1.0), (0.3, -1.0)] * 20]
    ts_.append({"r": 0.5, "static_bracket_r": None, "no_manage_r": None})            # not settled: left out
    s = shadow_stats(ts_)
    assert s["n"] == 100 and s["e"] == pytest.approx(0.04) and s["static"] == pytest.approx(0.0)
    assert s["sd"] == pytest.approx(math.sqrt(0.2704 * 100 / 99))                   # 4 of 5 at +0.3, 1 at -1.0
    assert s["sd_static"] == pytest.approx(math.sqrt(1.5 * 100 / 99)) == s["sd_no_manage"]   # 2 of 5 at +1.5
    assert s["sd_static"] > 2 * s["sd"]
    assert shadow_stats([])["sd_static"] is None
