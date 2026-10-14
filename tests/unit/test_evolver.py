"""T-06: the evolver (docs/EVOLUTION.md): its machinery, limits, statistics, promote / retire and the handover,
the holdout exam, and the base's trades from a backfill cell. A fake backtest plants edges in known places, so a
whole climb runs in seconds (the climb's own tests: test_climb.py, T-69)."""
import json
import random
import shutil
import zlib
from datetime import datetime, timedelta, timezone
from pathlib import Path

import pytest
import yaml

from tradelab import evolver
from tradelab.analyzer import evolution as AE
from tradelab.analyzer.metrics import version_status
from tradelab.backtest.engine import COSTS_V, TRADE_FIELDS
from tradelab.evidence import Ledger, Sample
from tradelab.evolver import portfolio as PF
from tradelab.evolver import stats as S
from tradelab.evolver import variants as V
from tradelab.evolver.report import evolver_md
from tradelab.evolver.search import Evolver
from tradelab.evolver.store import Store
from tradelab.research.backfill import holdout_start
from tradelab.strategy.engine import Track
from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
UTC = timezone.utc
NOW = datetime(2026, 9, 30, 12, tzinfo=UTC)
FAM = "london_breakout"
PORTFOLIO = "# steering file\nfamilies:\n  london_breakout: {enabled: true}      # keep this comment\n"


def repo(tmp_path, portfolio=PORTFOLIO, versions=1, symbols=("EURUSD",)) -> Path:
    root = tmp_path / "repo"
    shutil.copytree(ROOT / "config", root / "config")
    (root / "control").mkdir(parents=True)
    for f in ("evolution.yaml", "symbols.yaml"):
        shutil.copy(ROOT / "control" / f, root / "control" / f)
    set_workers(root, 1)                                        # the fakes record calls here; the pool test sets more
    (root / "control" / "portfolio.yaml").write_text(portfolio, encoding="utf-8")
    doc = yaml.safe_load((ROOT / "strategies" / "archive" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    doc["market"]["symbols"] = list(symbols)                    # two tracks a symbol: M5 and M15
    if len(symbols) > 1:
        doc["meta"]["description"] = f"[GENERAL] Works on: {', '.join(symbols)}.\nThe London breakout (a test copy)."
    d = root / "strategies" / FAM
    d.mkdir(parents=True)
    for v in range(1, versions + 1):
        doc["meta"]["version"] = v
        (d / f"v{v}.tsf.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return root


def set_workers(root: Path, n: int) -> None:
    p = root / "control" / "evolution.yaml"
    cfg = yaml.safe_load(p.read_text(encoding="utf-8"))
    cfg["parallel"] = {"workers": n}
    cfg["search"] = {"grid_points": 0}                          # ... and the ±1 search (the grid has its own tests)
    cfg.setdefault("validation", {})["history_months"] = 36     # these tests pin the T-15 window (the repo may tune it)
    cfg.setdefault("climb", {}).update(noise_test=False, noise_retest=[],   # the noise test has its own tests (T-82),
                                       invent=[])                           # the invented filters theirs (T-144)
    p.write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")


class Fake:
    """A backtest whose trades depend only on (track, day, i), so every variant sees the same market.
    features = {filter: (p_good, add_good, add_bad)}: switching that filter on drops its bad trades.
    tune(params, rng) -> an R shift for the tune params (a planted effect, or noise). edge_until: the features
    stop working from that day on (a finding that holds in only part of the history). A module-level class, so
    the evolver's process pool can pickle it (T-15)."""

    def __init__(self, features=None, tune=None, per_day=4, sd=1.0, calls=None, edge_until=None, shift=None,
                 sym_tune=None):
        self.features, self.tune, self.per_day, self.sd, self.calls = features or {}, tune, per_day, sd, calls
        self.edge_until, self.shift, self.sym_tune = edge_until, shift or {}, sym_tune   # T-14: per track / symbol

    def __getstate__(self):
        return {**self.__dict__, "calls": None}

    def __call__(self, doc, symbol, tf, start, end, cache=None):
        if self.calls is not None:
            self.calls.append((start, end))
        on, params = V.filters_on(doc), doc.get("params") or {}
        rows, day = [], start.replace(hour=0)
        while day < end:
            if day.weekday() < 5:
                live = self.edge_until is None or day < self.edge_until
                for i in range(self.per_day):
                    rng = random.Random(zlib.crc32(f"{symbol}{tf}{day:%Y%m%d}{i}".encode()))
                    r, keep = rng.gauss(0, self.sd), True
                    for name, (p, good, bad) in sorted(self.features.items()):
                        ok = rng.random() < p
                        r += (good if ok else bad) if live else 0.0
                        keep &= ok or name not in on
                    if self.tune:
                        r += self.tune(params, random.Random(zlib.crc32(f"{json.dumps(params, sort_keys=True)}{symbol}{tf}{day}{i}".encode())))
                    r += self.shift.get(f"{symbol}@{tf}", 0.0) + (self.sym_tune(params, symbol) if self.sym_tune else 0.0)
                    t = day + timedelta(hours=8 + i)
                    if keep:
                        rows.append([t.isoformat(timespec="seconds"), (t + timedelta(minutes=30)).isoformat(timespec="seconds"),
                                     "long", round(r, 4), "TP", None, None])
            day += timedelta(days=1)
        return {"trades": len(rows), "trade_fields": TRADE_FIELDS, "trade_log": rows, "data_warning": None}


def fake(features=None, tune=None, per_day=4, sd=1.0, calls=None, edge_until=None, shift=None, sym_tune=None):
    return Fake(features, tune, per_day, sd, calls, edge_until, shift, sym_tune)


def drive(root, data, bt, now=NOW, limit=400) -> list[str]:
    out = []
    for _ in range(limit):
        msg = evolver.step(root, data, now=now, backtest_fn=bt, cache=object())
        if msg is None:
            return out
        out.append(msg)
    raise AssertionError("the evolver never finished")


def events(data, kind=None):
    return [e for e in Store(data).events() if kind is None or e["event"] == kind]


# ---------------- statistics ----------------


def test_bh_threshold():
    assert S.bh_threshold([0.001, 0.02, 0.5, 0.9], 0.1) == 0.02
    assert S.bh_threshold([0.04, 0.5], 0.05) == -1


def test_plateau_and_spearman():
    assert S.plateau(0.3, [0.27, 0.28]) == pytest.approx(0.9166, abs=1e-3)
    assert S.plateau(0.3, [0.0, 0.1]) == pytest.approx(1 / 6)
    assert S.plateau(-0.1, [0.2]) is None and S.plateau(0.3, [None]) is None
    assert S.spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert S.spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0)
    assert S.spearman([1, 2], [1, 2]) is None and S.spearman([1, 1, 1], [1, 2, 3]) is None


# ---------------- limits ----------------


def test_active_cooldown_and_daily_limits(tmp_path):
    root, data = repo(tmp_path, versions=3), tmp_path / "data"
    ev = Evolver(root, data, now=NOW)
    assert ev.limit(FAM, {"enabled": True}, ev.versions(FAM))[1].startswith("3/3 versions active")
    entry = {"enabled": True, "prune": ["v3"]}
    ev.store.event("NEW", FAM, NOW - timedelta(days=2), variant=f"{FAM}@v3")
    assert "cooldown" in ev.limit(FAM, entry, ev.versions(FAM))[1]
    for f in ("a", "b", "c"):
        ev.store.event("NEW", f, NOW, variant=f"{f}@v2")
    assert ev.limit("x", entry, ev.versions(FAM))[1] == "3/3 new versions today"
    later = Evolver(root, data, now=NOW + timedelta(days=8))
    assert later.limit(FAM, entry, later.versions(FAM)) is None


def test_a_switched_on_filter_compiles():
    doc = yaml.safe_load((ROOT / "strategies" / "archive" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    new = V.apply(doc, [{"path": "evolution.optional_filters.trend_h1_s", "from": "off", "to": "on"},
                        {"path": "evolution.optional_filters.adx_min", "from": "off", "to": "on"}])
    t = Track(new, "EURUSD", "M15")
    assert "trend_h1_s" in [n for n, _ in t.filters["short"]] and "trend_h1_s" not in [n for n, _ in t.filters["long"]]
    assert "adx_min" in [n for n, _ in t.filters["long"]] and "range_done" in [n for n, _ in t.filters["long"]]


# ---------------- promote / retire ----------------
def trades_csv(root, rows):
    p = root / "results" / "data" / "trades.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("variant,t_out,r\n" + "".join(f"{v},{t},{r}\n" for v, t, r in rows), encoding="utf-8")


def series(variant, n, mean, sd, start=datetime(2026, 5, 1, tzinfo=UTC), seed=1):
    rng = random.Random(seed)
    return [(variant, (start + timedelta(hours=8 * i)).isoformat(), round(rng.gauss(mean, sd), 4)) for i in range(n)]


def test_a_loser_is_retired_but_a_pinned_one_never(tmp_path):
    root = repo(tmp_path, versions=2,
                portfolio="families:\n  london_breakout: {enabled: true, pin: [v1]}   # pinned\n")
    trades_csv(root, series(f"{FAM}@v1", 40, -0.6, 0.5) + series(f"{FAM}@v2", 40, -0.6, 0.5, seed=2))
    msg = evolver.step(root, tmp_path / "data", now=NOW, backtest_fn=fake(), cache=object())
    assert msg == f"evolver: retired {FAM}@v2"
    text = (root / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    assert "london_breakout: {enabled: true, pin: [v1], prune: [v2], retired: [v2]}   # pinned" in text
    assert [e["variant"] for e in events(tmp_path / "data", "RETIRE")] == [f"{FAM}@v2"]


def test_a_better_challenger_is_promoted(tmp_path):
    root = repo(tmp_path, versions=2)
    trades_csv(root, series(f"{FAM}@v1", 300, 0.0, 0.3) + series(f"{FAM}@v2", 300, 0.2, 0.3, seed=2))
    msg = evolver.step(root, tmp_path / "data", now=NOW, backtest_fn=fake(), cache=object())
    assert msg == f"evolver: promoted {FAM}@v2"
    pf = yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8"))["families"]
    assert pf[FAM]["champion"] == "v2"
    lib = {FAM: {"versions": {1: {}, 2: {}}}}
    assert version_status(FAM, 2, lib, pf) == "champion" and version_status(FAM, 1, lib, pf) == "challenger"


def test_forward_outcomes_go_to_the_ledger_for_versions_the_evolver_made(tmp_path):
    """The calibrator's truth: an evolver-made version promoted = good, retired = bad; a library version = none."""
    root, data = repo(tmp_path, versions=3), tmp_path / "data"
    Store(data).event("NEW", FAM, NOW, variant=f"{FAM}@v2", why="test")
    Store(data).event("NEW", FAM, NOW, variant=f"{FAM}@v3", why="test")
    trades_csv(root, series(f"{FAM}@v1", 300, 0.0, 0.3) + series(f"{FAM}@v2", 300, 0.2, 0.3, seed=2)
               + series(f"{FAM}@v3", 60, -0.8, 0.4, seed=3))
    evolver.step(root, data, now=NOW, backtest_fn=fake(), cache=object())
    fw = {f["subject"]: f["outcome"] for f in Ledger(data).forwards()}
    assert fw == {f"{FAM}@v2": "good", f"{FAM}@v3": "bad"}
    evolver.step(root, data, now=NOW + timedelta(days=1), backtest_fn=fake(), cache=object())
    assert len(Ledger(data).forwards()) == 2                                       # once per version


def test_too_few_live_trades_change_nothing(tmp_path):
    root = repo(tmp_path, versions=2)
    trades_csv(root, series(f"{FAM}@v1", 20, -0.3, 0.1) + series(f"{FAM}@v2", 90, 0.5, 0.3, seed=2))
    from tradelab.evolver.lifecycle import lifecycle
    assert lifecycle(Evolver(root, tmp_path / "data", now=NOW), {}) is None


def test_the_portfolio_writer():
    assert PF.change({"enabled": True}, "retire", 2) == {"enabled": True, "prune": ["v2"], "retired": ["v2"]}
    assert PF.change({"enabled": True, "prune": ["v2"], "retired": ["v2"]}, "prune", 2) == {"enabled": True, "prune": ["v2"]}
    with pytest.raises(PF.PortfolioError):
        PF.change({"pin": ["v1"]}, "retire", 1)
    with pytest.raises(PF.PortfolioError):
        PF.change({"pin": ["v1"]}, "promote", 2)
    assert PF.change({"champion": "v2"}, "retire", 2) == {"enabled": True, "prune": ["v2"], "retired": ["v2"]}


# ---------------- the reports ----------------
def test_the_brief_line_summary_and_why(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    d = data / "research" / "backfill" / FAM / "v1"                 # the 10Y backfill a climb starts from
    d.mkdir(parents=True)
    for tf in ("M5", "M15"):
        (d / f"EURUSD_{tf}_10Y.json").write_text(json.dumps({"costs_v": COSTS_V, "trades": 300, "r": 12.0}))
    drive(root, data, fake({"trend_h1_l": (0.9, 0.2, -0.9)}), limit=3000)
    evo = AE.load(data, NOW + timedelta(minutes=1))
    a, b = NOW - timedelta(hours=4), NOW + timedelta(minutes=1)
    line = AE.brief_line(evo, a, b)
    assert line.startswith(f"EVOLVER new {FAM}@v2 (") and "+trend_h1_l" in line and line.endswith("idle")
    (why,) = AE.why_lines(evo, a, b)
    assert why.startswith(f"evolver NEW {FAM}@v2: ") and "+trend_h1_l" in why
    table = AE.summary_lines(evo, b)
    assert table[0].startswith("|when") and any("new ◆" in r for r in table)
    assert AE.brief_line(None, a, b) == "EVOLVER -"


def test_difference_is_paired_by_day():
    base = [(f"2025-04-{d:02d}T10:00:00", r) for d in range(1, 29) for r in (1.0, -0.8, 0.3)]
    same = S.difference(base, base)
    assert same["d"] == 0 and same["se"] == 0 and same["p"] == 1.0
    better = [(t, r + 0.1) for t, r in base]
    d = S.difference(better, base)
    assert abs(d["d"] - 0.1) < 1e-12 and d["p"] < 1e-6


# ---------------- the holdout exam (T-20) ----------------
def test_the_holdout_exam_runs_the_gate(tmp_path):
    from tradelab.evidence.exam import exam
    root, data = repo(tmp_path, versions=2), tmp_path / "data"
    bt = fake(tune=lambda params, rng: 0.4)                                        # every trade +0.4R on average
    good = {"k": {"summary": {"trades": 60, "r": 9.0}}}
    v = exam(root, data, f"{FAM}@v2", good, backtest=bt, cache=object())
    assert [s["method"] for s in v.steps] == ["mean", "dsr", "pbo"]
    assert v.num["dsr"] is not None and v.num["pbo_variants"] == 2
    assert v.passed == (v.num["dsr"] >= 0.95 and (v.num["pbo"] is None or v.num["pbo"] <= 0.20))
    bad = exam(root, data, f"{FAM}@v2", {"k": {"summary": {"trades": 60, "r": -3.0}}}, backtest=bt, cache=object())
    assert not bad and bad.steps[-1]["method"] == "mean"


# ---------------- T-15: the base's trades from the backfill ----------------


def test_a_split_that_could_differ_falls_back_to_a_backtest():
    from tradelab.evolver.search import segment
    cell = {"start": "2025-01-01T00:00:00+00:00", "end": "2026-01-01T00:00:00+00:00", "costs_v": COSTS_V,
            "trade_fields": TRADE_FIELDS,
            "trade_log": [["2025-03-03T10:00:00+00:00", "2025-03-03T11:00:00+00:00", "long", 1.0, "TP", None, None],
                          ["2025-06-30T22:00:00+00:00", "2025-07-01T02:00:00+00:00", "short", -1.0, "SL", None, None]]}
    got = segment(cell, "2025-01-01T00:00:00+00:00", "2025-05-01T00:00:00+00:00")
    assert got["trades"] == [["2025-03-03T11:00:00+00:00", 1.0, "2025-03-03T10:00:00+00:00", "TP", None, None, None]]         and got["from_cell"]                      # exit, R, open, exit reason; a cell from before T-69: no MFE
    assert segment(cell, "2025-07-01T00:00:00+00:00", "2026-01-01T00:00:00+00:00") is None   # open across the start
    assert segment(cell, "2025-01-01T00:00:00+00:00", "2025-07-01T00:00:00+00:00") is None   # open across the end
    assert segment(cell, "2025-03-04T00:00:00+00:00", "2025-05-01T00:00:00+00:00") is None   # a trade the day before
    assert segment(cell, "2025-03-03T00:00:00+00:00", "2025-05-01T00:00:00+00:00") is None   # one just after the start
    assert segment({**cell, "costs_v": COSTS_V - 1}, cell["start"], cell["end"]) is None
    assert segment(cell, "2024-12-01T00:00:00+00:00", "2025-05-01T00:00:00+00:00") is None   # before the cell


def test_a_continuous_engine_run_splits_like_separate_runs(tmp_path):
    """The premise of reusing a cell (measured, not assumed): on real engine runs over synthetic M1, the trades
    of a continuous run inside [a, b) equal a separate run over [a, b) when `segment` accepts the split."""
    from tradelab.backtest.engine import BackfillEngine
    from tradelab.broker.base import Bar
    from tradelab.execution.costs import Costs
    from tradelab.market.bar_cache import resample
    from tradelab.research.backfill import months, warmup_days, warmup_plan
    from tradelab.evolver.search import segment
    t0, rnd, px, m1 = datetime(2026, 3, 2, tzinfo=UTC), random.Random(11), 1.1, []
    for k in range(60 * 24 * 40):
        quiet = k // 1440 in (15, 16, 17, 26, 27, 28)                    # two flat 3-day stretches: no signals
        o, px = px, px if quiet else round(px + rnd.gauss(0, 0.00008), 5)
        m1.append(Bar(t0 + timedelta(minutes=k), o, max(o, px), min(o, px), px, 1))
    doc = {"tsf": "1.1", "meta": {"id": "bt", "version": 1},
           "market": {"symbols": ["EURUSD"], "timeframes": ["M15"]},
           "session": {"timezone": "UTC", "days": ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]},
           "indicators": {"ema": {"fn": "ema", "length": 50}, "atr": {"fn": "atr", "length": 14}},
           "open": {"long": {"trigger": "cross_above(close, ema)"}, "short": {"trigger": "cross_below(close, ema)"},
                    "one_position": True},
           "close": {"stop_loss": {"atr": 2}, "take_profit": {"r": 2}, "time_exit": "4h"}}
    path = tmp_path / "bt.tsf.yaml"
    path.write_text(yaml.safe_dump(doc), encoding="utf-8")
    plan = warmup_plan(doc, "EURUSD", "M15")

    def run(a, b):
        eng = BackfillEngine(costs={"EURUSD": Costs("EURUSD", 0.0, 0.0, 0.0)})
        sel = lambda x, y: [bar for bar in m1 if x <= bar.time < y]
        w0 = a - timedelta(days=warmup_days(plan))
        st = eng.start(path, "EURUSD", "M15", a, b, {tf: resample(sel(w0, a), tf)[-n:] for tf, n in plan.items()})
        for m0, mm in months(a, b):
            bars = sel(m0, mm)
            st = eng.run_month(st, {"M15": resample(bars, "M15"), "M1": bars})
        return {**eng.finish(st), "start": a.isoformat(), "end": b.isoformat(), "costs_v": COSTS_V}

    a, b = t0 + timedelta(days=5), t0 + timedelta(days=38)
    cell = run(a, b)
    checked = 0
    for hour in range(12 * 24, 34 * 24, 5):                            # many boundaries; check the accepted ones
        o = t0 + timedelta(hours=hour)
        first, second = segment(cell, a.isoformat(), o.isoformat()), segment(cell, o.isoformat(), b.isoformat())
        if first is None or second is None:
            continue                                                   # the evolver would backtest these
        checked += 1
        for (x, y), got in (((a, o), first), ((o, b), second)):
            sep = run(x, y)
            assert [t[:3] for t in got["trades"]] == [[t[1], t[3], t[0]] for t in sep["trade_log"]]
    assert checked >= 2


# ---------------- T-14: the handover; T-59: CPCV (a tool, not in the climb) ----------------


def test_an_adjusted_family_that_wins_its_symbol_takes_it_over(tmp_path):
    port = PORTFOLIO + "  london_breakout_eurusd: {enabled: true}\n"
    root, data = repo(tmp_path, portfolio=port, symbols=("EURUSD", "GBPUSD")), tmp_path / "data"
    adj = yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    adj["meta"].update(id=f"{FAM}_eurusd", scope={"type": "adjusted", "base": f"{FAM}@v1",
                                                  "adjusted_for": {"symbols": ["EURUSD"]}},
                       description=f"[ADJUSTED: EURUSD (EURUSD)] Based on {FAM}@v1.")
    adj["market"]["symbols"] = ["EURUSD"]
    (root / "strategies" / f"{FAM}_eurusd").mkdir()
    (root / "strategies" / f"{FAM}_eurusd" / "v1.tsf.yaml").write_text(yaml.safe_dump(adj), encoding="utf-8")
    rows = [(v, t, r, "EURUSD") for v, t, r in series(f"{FAM}@v1", 300, 0.0, 0.3)] + \
           [(v, t, r, "EURUSD") for v, t, r in series(f"{FAM}_eurusd@v1", 300, 0.25, 0.3, seed=2)]
    p = root / "results" / "data" / "trades.csv"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text("variant,t_out,r,sym\n" + "".join(f"{v},{t},{r},{s}\n" for v, t, r, s in rows), encoding="utf-8")
    msg = evolver.step(root, data, now=NOW, backtest_fn=fake(), cache=object())
    assert msg == "evolver: london_breakout: EURUSD handed over to london_breakout_eurusd"
    doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
    assert doc["market"]["symbols"] == ["GBPUSD"] and validate_file(root / "strategies" / FAM / "v2.tsf.yaml", root=root).ok
    pf_ = yaml.safe_load((root / "control" / "portfolio.yaml").read_text(encoding="utf-8"))["families"][FAM]
    assert pf_["champion"] == "v2" and pf_["prune"] == ["v1"]
    assert [e["symbol"] for e in events(data, "HANDOVER")] == ["EURUSD"]


def _day_trades(r_of_day, days=360, start=datetime(2023, 1, 2, tzinfo=timezone.utc)):
    out = []
    for i in range(days):
        o = start + timedelta(days=i, hours=10)
        out.append((o.isoformat(), (o + timedelta(hours=2)).isoformat(), r_of_day(i)))
    return out


def test_cpcv_paths_split_purge_and_pick():
    """6 groups, 2 test groups: 15 splits rebuilt into 5 paths, each covering every group once (T-59, A-28)."""
    from tradelab.evolver.cpcv import cpcv, groups
    start, end = "2023-01-02T00:00:00+00:00", "2023-12-28T00:00:00+00:00"
    rng = random.Random(4)
    par = _day_trades(lambda i: rng.gauss(0, 1))
    better = [(o, x, r + 0.5) for o, x, r in par]                     # beats the parent everywhere
    noise = [(o, x, rng.gauss(0, 1)) for o, x, _ in par]
    res = cpcv(par, {"better": better, "noise": noise}, start, end, 6, 2, 5)
    assert res["paths"] == 5 and res["beat"] == 5 and res["share"] == 1.0 and res["picks"] == {"better": 15}
    assert res["mean_d"] == pytest.approx(0.5)
    worse = [(o, x, r - 0.5) for o, x, r in par]                       # never picked: the parent stands, d = 0
    res = cpcv(par, {"worse": worse}, start, end, 6, 2, 5)
    assert res["beat"] == 0 and res["share"] == 0.0 and res["picks"] == {"parent": 15}
    # a candidate that is good only in the first half: picked on splits that train there, loses on the rest
    half = [(o, x, r + (1.0 if i < 180 else -1.0)) for i, (o, x, r) in enumerate(par)]
    assert cpcv(par, {"half": half}, start, end, 6, 2, 5)["share"] < 0.6
    gs = groups(start, end, 6)
    assert len(gs) == 6 and gs[0][0].isoformat() == start and gs[-1][1].isoformat() == end


def test_cpcv_purges_trades_that_span_a_test_group():
    from tradelab.evolver.cpcv import _train, groups
    gs = groups("2023-01-01T00:00:00+00:00", "2023-01-07T00:00:00+00:00", 6)           # one day each
    long_trade = ("2023-01-01T20:00:00+00:00", "2023-01-02T04:00:00+00:00", 1.0)       # group 0 into group 1
    after = ("2023-01-03T01:00:00+00:00", "2023-01-03T02:00:00+00:00", 2.0)            # just after group 1 ends
    far = ("2023-01-05T10:00:00+00:00", "2023-01-05T11:00:00+00:00", 3.0)
    assert _train([long_trade, after, far], gs, {1}, timedelta(hours=12)) == [3.0]     # purged, embargoed, kept
    assert _train([long_trade, after, far], gs, {4}, timedelta(hours=12)) == [1.0, 2.0]

