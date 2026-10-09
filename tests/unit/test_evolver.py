"""T-06: the evolver (docs/EVOLUTION.md). A fake backtest plants edges in known places, so the whole search runs
in seconds: a planted edge is found and deployed, noise is refused, FDR counts every variant ever tried, the
limits hold, the holdout is never read, and promote / retire write control/portfolio.yaml."""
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


# ---------------- the search ----------------
def test_a_planted_filter_edge_is_found_and_written_as_a_valid_version(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    drive(root, data, fake({"trend_h1_l": (0.7, 0.35, -0.75)}))
    new = events(data, "NEW")
    assert [e["variant"] for e in new] == [f"{FAM}@v2"]
    path = root / "strategies" / FAM / "v2.tsf.yaml"
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    lin = doc["meta"]["lineage"]
    assert lin["origin"] == "lab" and lin["parent"] == f"{FAM}@v1"
    assert lin["changes"] == [{"path": "evolution.optional_filters.trend_h1_l", "from": "off", "to": "on"}]
    assert lin["evidence"]["oos"]["E_new"] > lin["evidence"]["oos"]["E_parent"] + 0.05
    assert doc["filters"]["long"][-1]["name"] == "trend_h1_l"            # one-sided: the {both, long, short} form
    assert validate_file(path, root=root).ok
    assert "v2 (lab, from london_breakout@v1)" in (root / "strategies" / FAM / "CHANGELOG.md").read_text(encoding="utf-8")
    parent = yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    assert {k: v for k, v in doc.items() if k not in ("meta", "filters")} == \
        {k: v for k, v in parent.items() if k not in ("meta", "filters")}      # nothing else changed
    reg = Store(data).registry(FAM)
    assert len([r for r in reg if r["role"] in ("candidate", "screened")]) == len(V.candidates(parent))  # every variant counted
    pool = Ledger(data).pool(f"evolver:{FAM}")
    assert len([r for r in pool if r["role"] in ("candidate", "screened")]) == len(V.candidates(parent))
    assert any(r["role"] == "screened" and not r["discovery"] for r in pool)      # the halving screen ran
    from tradelab.evolver.report import evolver_md
    md = evolver_md(data, now=NOW)                                       # results/EVOLVER.md for cloud sessions (T-43)
    assert f"| {FAM} | {FAM}@v1 · " in md and "| new |" in md and "**searching:** nothing" in md
    assert f"NEW {FAM} variant={FAM}@v2" in md and "change=+trend_h1_l" in md
    assert md.count("| +trend_h1_l |") >= 4 and "| pooled | +trend_h1_l |" in md       # 3 folds + the pooled row
    assert "Candidates of the latest search (S-0001)" in md and "candidate" in md


def test_two_findings_are_combined_within_max_changes(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    drive(root, data, fake({"trend_h1_l": (0.8, 0.2, -0.8), "adx_min": (0.8, 0.2, -0.8)}))
    doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
    paths = sorted(c["path"] for c in doc["meta"]["lineage"]["changes"])
    assert paths == ["evolution.optional_filters.adx_min", "evolution.optional_filters.trend_h1_l"]
    assert [r["role"] for r in Store(data).registry(FAM)].count("combo") == 1


def test_noise_is_refused_and_nothing_is_written(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    drive(root, data, fake(tune=lambda params, rng: rng.gauss(0, 0.5)))
    assert not events(data, "NEW") and not (root / "strategies" / FAM / "v2.tsf.yaml").exists()
    assert "no finding" in events(data, "REFUSED")[-1]["why"]
    assert len(Store(data).registry(FAM)) == len(V.candidates(yaml.safe_load(
        (root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))))


def _finding_sample():
    rng = random.Random(9)
    par = [(f"2025-{1 + i // 20:02d}-{1 + i % 20:02d}T10:00:00", rng.gauss(0, 1)) for i in range(200)]
    return Sample.trades([(ts, r + 0.25 + rng.gauss(0, 0.2)) for ts, r in par], base=Sample.trades(par))


def test_fdr_counts_every_variant_ever_tried(tmp_path):
    """The same candidate is a finding in a fresh family and refused once 300 earlier tries are in the pool."""
    root, data = repo(tmp_path), tmp_path / "data"
    ev = Evolver(root, data, now=NOW)
    g, pool = ev.g("decide.evolver_finding"), f"evolver:{FAM}"
    first = ev.ledger.trial(pool, "C1", 0.002)["id"]
    assert g.test(_finding_sample(), pool=pool, trial_id=first, record=False)
    for _ in range(300):
        ev.ledger.trial(pool, "noise", 0.6)
    late = ev.ledger.trial(pool, "C1 again", 0.002)["id"]
    v = g.test(_finding_sample(), pool=pool, trial_id=late, record=False)
    assert not v and "LORD++ test 302" in v.why


def test_research_job_sweeps_count_in_the_fdr_total(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    ev = Evolver(root, data, now=NOW)
    g, pool = ev.g("decide.evolver_finding"), f"evolver:{FAM}"
    tid = ev.ledger.trial(pool, "C1", 0.002)["id"]
    assert g.test(_finding_sample(), pool=pool, trial_id=tid, record=False)
    assert not g.test(_finding_sample(), pool=pool, trial_id=tid, extra_m=300, record=False)


def test_bh_threshold():
    assert S.bh_threshold([0.001, 0.02, 0.5, 0.9], 0.1) == 0.02
    assert S.bh_threshold([0.04, 0.5], 0.05) == -1


@pytest.mark.parametrize("far, why", [(-0.5, "lucky spike"), (0.1, "a spike, not a plateau"), (0.28, None)])
def test_a_tuned_value_needs_positive_neighbours_on_a_plateau(tmp_path, far, why):
    """decide.evolver_neighbours (both neighbours positive), then the plateau score (A-27): the neighbours must
    earn >= 70% of the finalist's E; a +0.3R peak (rr 1.75; the parent's 1.5 is its other side) beside +0.1R at
    rr 2.0 is a spike."""
    root, data = repo(tmp_path), tmp_path / "data"
    drive(root, data, fake({"trend_h1_s": (0.9, 0.12, -0.2)},
                           tune=lambda p, rng: {1.75: 0.3, 2.0: far}.get(p["rr"], 0.0)))
    if why is None:
        doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
        assert doc["params"]["rr"] == 1.75
        plat = [r for r in Store(data).registry(FAM) if r["role"] == "plateau"]
        assert plat and plat[-1]["ok"] and plat[-1]["score"] >= 0.7
        md = evolver_md(data)
        assert "## Finalists: plateau or spike" in md and "| yes |" in md
    else:
        assert not events(data, "NEW")
        assert why in events(data, "REFUSED")[-1]["why"]


def test_plateau_and_spearman():
    assert S.plateau(0.3, [0.27, 0.28]) == pytest.approx(0.9166, abs=1e-3)
    assert S.plateau(0.3, [0.0, 0.1]) == pytest.approx(1 / 6)
    assert S.plateau(-0.1, [0.2]) is None and S.plateau(0.3, [None]) is None
    assert S.spearman([1, 2, 3, 4], [10, 20, 30, 40]) == pytest.approx(1.0)
    assert S.spearman([1, 2, 3, 4], [4, 3, 2, 1]) == pytest.approx(-1.0)
    assert S.spearman([1, 2], [1, 2]) is None and S.spearman([1, 1, 1], [1, 2, 3]) is None


def set_parent_floor(root: Path, n: int) -> None:
    """The evidence rule's floor (control/evidence.yaml → decide.evolver_parent), raised inside the owner's bounds."""
    cfg = yaml.safe_load((ROOT / "control" / "evidence.yaml").read_text(encoding="utf-8"))
    cfg["gates"]["decide.evolver_parent"]["steps"][0]["n"] = {"value": n, "min": 100, "max": n}
    (root / "control" / "evidence.yaml").write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")


def test_the_evidence_rule_refuses_a_thin_parent(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    set_parent_floor(root, 10_000)                                # more than the parent's ~340 IS trades
    calls = []
    drive(root, data, fake({"trend_h1_l": (0.7, 0.35, -0.75)}, per_day=1, sd=2.0, calls=calls))
    why = events(data, "REFUSED")[-1]["why"]
    assert "evidence (IS)" in why and "needs ≥10000 trades" in why
    assert len(calls) == 2                                        # only the parent's two tracks ran


def test_a_noisy_parent_with_enough_trades_is_searched(tmp_path):
    """The owner dropped the precision gate (2026-09-30): SD 2R per trade is no reason to refuse."""
    root, data = repo(tmp_path), tmp_path / "data"
    calls = []
    drive(root, data, fake({"trend_h1_l": (0.7, 0.35, -0.75)}, per_day=1, sd=2.0, calls=calls))
    assert not any("evidence" in e["why"] for e in events(data, "REFUSED"))
    assert len(calls) > 2                                          # candidates were backtested too


def test_the_backfill_gate_refuses_before_any_backtest(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    ev = Evolver(root, data, now=NOW)
    win = ev.window()
    assert ev.cell_period() == "3Y"                               # 36 months: the backfill's 3Y cell (T-15)
    for tf in ("M5", "M15"):
        p = data / "research" / "backfill" / FAM / "v1" / f"EURUSD_{tf}_3Y.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({"start": win["start"], "end": win["end"], "costs_v": COSTS_V, "trade_fields": TRADE_FIELDS,
                                 "trade_log": [["2025-04-01T08:00:00+00:00", "2025-04-01T09:00:00+00:00", "long", 1.0, "TP", None, None]]}))
    calls = []
    drive(root, data, fake(calls=calls))
    assert calls == [] and "evidence (backfill IS)" in events(data, "REFUSED")[-1]["why"]


def test_the_holdout_is_never_read(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    calls = []
    drive(root, data, fake({"trend_h1_l": (0.7, 0.35, -0.75)}, calls=calls))
    sealed = holdout_start(NOW)
    assert calls and max(e for _, e in calls) == sealed and all(e <= sealed for _, e in calls)
    assert min(s for s, _ in calls) == datetime(2023, 3, 1, tzinfo=UTC)          # 36 months before it (T-15)


def test_a_search_runs_once_per_parent_and_window(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    bt = fake(tune=lambda params, rng: rng.gauss(0, 0.5))
    drive(root, data, bt)
    assert drive(root, data, bt) == []                             # same window: nothing to do
    assert drive(root, data, bt, now=NOW + timedelta(days=31))    # the window moved a month: search again


# ---------------- limits ----------------
def test_the_cap_makes_the_family_need_review(tmp_path):
    old = "[v2, v3, v4, v5, v6, v7, v8, v9]"                       # retired by the evolver: still in the cap
    root, data = repo(tmp_path, versions=10, portfolio=f"families:\n  london_breakout: {{enabled: true, prune: {old}, "
                                                        f"retired: {old}}}\n"), tmp_path / "data"
    calls = []
    drive(root, data, fake(calls=calls))
    assert calls == [] and events(data, "NEEDS_REVIEW")
    PF.write(root, FAM, "prune", 2)                                # the Manager archives one: a slot frees
    ev = Evolver(root, data, now=NOW)
    assert ev.limit(FAM, ev.portfolio()[FAM], ev.versions(FAM)) is None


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


def test_candidates_stay_inside_the_evolution_block():
    doc = yaml.safe_load((ROOT / "strategies" / "archive" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    tune = V.tune(doc)                       # the file's ranges plus the default stop/target ranges (T-66)
    for ch in V.candidates(doc):
        (c,) = ch
        if c["path"].startswith("params."):
            spec = tune[c["path"].split(".")[1]]
            assert spec["min"] <= c["to"] <= spec["max"] and abs(abs(c["to"] - c["from"]) - spec["step"]) < 1e-9
    assert V.neighbour(doc, "rr", 3.0, 1) is None and V.neighbour(doc, "buffer_atr", 0.1, 1) == 0.15
    with pytest.raises(ValueError):
        V.apply(doc, [{"path": "close.take_profit.r", "from": 1.5, "to": 2}])
    with pytest.raises(ValueError):
        V.apply(doc, [{"path": "params.adx_min", "from": 20, "to": 25}])      # a param without a tune range
    frozen = {k: v for k, v in doc.items() if k != "evolution"}
    assert V.candidates(frozen) == []


def test_the_coarse_grid_spreads_over_the_whole_range_nearest_first():
    doc = yaml.safe_load((ROOT / "strategies" / "index_orb" / "v1.tsf.yaml").read_text(encoding="utf-8"))
    assert V.grid(doc, "min_bar_atr", 5) == [0.0, 0.05, 0.1, 0.15, 0.2]
    assert V.grid(doc, "rr", 3) == [2, 3, 5, 10]                    # a choices list: every choice
    assert V.grid(doc, "min_bar_atr", 0) == []
    plain = [c[0]["to"] for c in V.candidates(doc) if c[0]["path"] == "params.min_bar_atr"]
    wide = [c[0]["to"] for c in V.candidates(doc, 5) if c[0]["path"] == "params.min_bar_atr"]
    assert plain == [0.025, 0.075] and wide == [0.025, 0.075, 0.0, 0.1, 0.15, 0.2]   # ±1 first, then by distance
    rr = [c[0]["to"] for c in V.candidates(doc, 5) if c[0]["path"] == "params.rr"]
    assert rr == [5, 3, 2] and len({V.fingerprint(c) for c in V.candidates(doc, 5)}) == len(V.candidates(doc, 5))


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
    drive(root, data, fake({"trend_h1_l": (0.7, 0.35, -0.75)}))
    evo = AE.load(data, NOW + timedelta(minutes=1))
    a, b = NOW - timedelta(hours=4), NOW + timedelta(minutes=1)
    line = AE.brief_line(evo, a, b)
    assert line.startswith(f"EVOLVER new {FAM}@v2 (+trend_h1_l)") and line.endswith("idle")
    assert AE.why_lines(evo, a, b) == [f"evolver NEW {FAM}@v2: +trend_h1_l → SUMMARY.md#evolution-7d"]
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


def test_one_process_steps_at_a_time(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    other = Store(data)
    assert other.lock()
    assert evolver.step(root, data, now=NOW, backtest_fn=fake(), cache=object()) is None     # held elsewhere
    other.unlock()
    assert evolver.step(root, data, now=NOW, backtest_fn=fake(), cache=object()).startswith("evolver: search")
    assert other.lock()                                            # released after the step


def test_a_search_never_mixes_cost_models(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    bt = fake({"trend_h1_l": (0.7, 0.35, -0.75)})
    evolver.step(root, data, now=NOW, backtest_fn=bt, cache=object())      # the search starts
    st = Store(data).state()
    st["search"]["costs_v"] = COSTS_V - 1                                  # as if begun under the old model
    Store(data).save(st)
    assert "dropped (cost model changed)" in evolver.step(root, data, now=NOW, backtest_fn=bt, cache=object())
    drive(root, data, bt)
    assert [e["variant"] for e in events(data, "NEW")] == [f"{FAM}@v2"]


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


# ---------------- T-15: 36 months, the pool, the parent from the backfill, walk-forward folds ----------------
EDGE = {"trend_h1_l": (0.7, 0.35, -0.75)}


def _outcome(data):
    rows = [(r["role"], r.get("n"), r.get("d"), r.get("p")) for r in Store(data).registry()]
    return rows, [(e["event"], e.get("variant"), e.get("why")) for e in events(data) if e["event"] in ("NEW", "REFUSED")]


def test_the_window_is_36_months_with_three_embargoed_folds(tmp_path):
    w = Evolver(repo(tmp_path), tmp_path / "data", now=NOW).window()
    assert w["start"][:10] == "2023-03-01" and w["end"][:10] == "2026-03-01"
    (a1, b1), (a2, b2), (a3, b3) = [[datetime.fromisoformat(x) for x in f] for f in w["folds"]]
    assert a1 - datetime.fromisoformat(w["oos"]) == timedelta(days=5) and b3 == datetime.fromisoformat(w["end"])
    assert b1 < a2 and a2 - b1 == timedelta(days=5) and b2 < a3


def test_the_pool_gives_the_same_results_as_one_process(tmp_path):
    one, many = tmp_path / "one", tmp_path / "many"
    r1 = repo(one)
    drive(r1, one / "data", fake(EDGE))
    r2 = repo(many)
    set_workers(r2, 3)
    msgs = drive(r2, many / "data", fake(EDGE))
    assert any("3 backtest(s)" in m for m in msgs)                   # three side by side in one step
    assert _outcome(one / "data") == _outcome(many / "data")
    assert [e[0] for e in _outcome(many / "data")[1]] == ["NEW"]


def test_a_variant_that_wins_in_only_one_fold_is_refused(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    w = Evolver(root, data, now=NOW).window()
    until = datetime.fromisoformat(w["folds"][0][1])                  # the edge stops after the first fold
    drive(root, data, fake(EDGE, edge_until=until))
    why = events(data, "REFUSED")[-1]["why"]
    assert "out of sample" in why and "1 of 3 folds" in why and "(folds +--)" in why
    folds = [r for r in Store(data).registry() if r["role"] == "oos_fold"]
    assert [r["fold"] for r in folds] == [1, 2, 3] and [r["ok"] for r in folds] == [True, False, False]
    assert not events(data, "NEW")


def test_the_parents_trades_from_a_3y_cell_equal_a_backtests(tmp_path):
    plain, cells = tmp_path / "plain", tmp_path / "cells"
    drive(repo(plain), plain / "data", fake(EDGE))
    root, data = repo(cells), cells / "data"
    w = Evolver(root, data, now=NOW).window()
    for tf in ("M5", "M15"):                                          # the backfill's continuous 3Y run
        out = fake(EDGE)(yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8")),
                         "EURUSD", tf, datetime.fromisoformat(w["start"]), datetime.fromisoformat(w["end"]))
        p = data / "research" / "backfill" / FAM / "v1" / f"EURUSD_{tf}_3Y.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({**out, "start": w["start"], "end": w["end"], "costs_v": COSTS_V}))
    calls = []
    drive(root, data, fake(EDGE, calls=calls))
    assert _outcome(plain / "data") == _outcome(data)                 # the same search, the same result
    done = Store(data).state()["done"][FAM]
    assert done["from_cells"] >= 2                                    # the parent's IS came from the cells
    assert (datetime.fromisoformat(w["start"]), datetime.fromisoformat(w["oos"])) in calls   # (the candidates' IS)


def test_a_split_that_could_differ_falls_back_to_a_backtest():
    from tradelab.evolver.search import segment
    cell = {"start": "2025-01-01T00:00:00+00:00", "end": "2026-01-01T00:00:00+00:00", "costs_v": COSTS_V,
            "trade_fields": TRADE_FIELDS,
            "trade_log": [["2025-03-03T10:00:00+00:00", "2025-03-03T11:00:00+00:00", "long", 1.0, "TP", None, None],
                          ["2025-06-30T22:00:00+00:00", "2025-07-01T02:00:00+00:00", "short", -1.0, "SL", None, None]]}
    got = segment(cell, "2025-01-01T00:00:00+00:00", "2025-05-01T00:00:00+00:00")
    assert got["trades"] == [["2025-03-03T11:00:00+00:00", 1.0, "2025-03-03T10:00:00+00:00"]] and got["from_cell"]   # exit, R, open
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
            assert got["trades"] == [[t[1], t[3], t[0]] for t in sep["trade_log"]]
    assert checked >= 2


# ---------------- T-14: drops, specialize, handover, findings first ----------------
def set_evolution(root: Path, **sections) -> None:
    p = root / "control" / "evolution.yaml"
    cfg = yaml.safe_load(p.read_text(encoding="utf-8"))
    for k, v in sections.items():
        cfg[k] = {**(cfg.get(k) or {}), **v}
    p.write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")


def rr_by_symbol(params, symbol):
    """rr down pays on EURUSD and costs on GBPUSD (rr up the reverse): nothing general, an edge per symbol."""
    rr = params.get("rr", 1.5)
    sign = 1 if symbol == "EURUSD" else -1
    return 0.1 + (0.4 * sign if rr < 1.5 else -0.4 * sign if rr > 1.5 else 0.0)   # the parent pays a little


def test_a_track_planted_as_avoid_is_dropped(tmp_path):
    root, data = repo(tmp_path, symbols=("EURUSD", "GBPUSD")), tmp_path / "data"
    set_evolution(root, specialize={"enabled": False})
    drive(root, data, fake(shift={"EURUSD@M5": -0.7}))
    (new,) = events(data, "NEW")
    assert new["change"] == "-EURUSD@M5"
    doc = yaml.safe_load((root / new["path"]).read_text(encoding="utf-8"))
    assert doc["market"]["avoid"] == ["EURUSD@M5"] and doc["meta"]["lineage"]["changes"][0]["path"] == "market.avoid"
    assert validate_file(root / new["path"], root=root).ok
    st = Store(data).state()
    assert any(r["role"] == "oos_fold" for r in Store(data).registry())


def test_a_symbol_with_a_planted_edge_is_specialized_once(tmp_path):
    root, data = repo(tmp_path, symbols=("EURUSD", "GBPUSD")), tmp_path / "data"
    drive(root, data, fake(sym_tune=rr_by_symbol))
    news = events(data, "NEW")
    assert [(e["variant"], e.get("origin"), e.get("symbol")) for e in news] == \
        [("london_breakout_eurusd@v1", "specialize", "EURUSD")]            # GBPUSD waits: one a week
    p = root / "strategies" / "london_breakout_eurusd" / "v1.tsf.yaml"
    doc = yaml.safe_load(p.read_text(encoding="utf-8"))
    assert doc["meta"]["scope"]["type"] == "adjusted" and doc["meta"]["scope"]["base"] == f"{FAM}@v1"
    assert doc["meta"]["lineage"]["origin"] == "specialize" and doc["market"]["symbols"] == ["EURUSD"]
    assert doc["params"]["rr"] < 1.5 and validate_file(p, root=root).ok
    assert "london_breakout_eurusd: {enabled: false}" in (root / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    assert [e["symbol"] for e in events(data, "SEARCH") if e.get("symbol")] == ["EURUSD"]   # GBPUSD: next week
    assert Evolver(root, data, now=NOW + timedelta(days=8)).specialized_last_week() == 0


def test_a_family_at_the_adjusted_cap_gets_none(tmp_path):
    root, data = repo(tmp_path, symbols=("EURUSD", "GBPUSD")), tmp_path / "data"
    set_evolution(root, specialize={"max_adjusted_per_general": 1})
    adj = yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    adj["meta"].update(id=f"{FAM}_xauusd", scope={"type": "adjusted", "base": f"{FAM}@v1",
                                                  "adjusted_for": {"symbols": ["XAUUSD"]}})
    (root / "strategies" / f"{FAM}_xauusd").mkdir()
    (root / "strategies" / f"{FAM}_xauusd" / "v1.tsf.yaml").write_text(yaml.safe_dump(adj), encoding="utf-8")
    drive(root, data, fake(sym_tune=rr_by_symbol))
    assert not [e for e in events(data, "SEARCH") if e.get("symbol")] and not events(data, "NEW")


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


def test_the_analyzers_findings_put_their_candidates_first(tmp_path):
    doc = yaml.safe_load((ROOT / "strategies" / "archive" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    cands = V.candidates(doc)
    assert cands[0][0]["path"] != "params.rr"
    findings = [{"variant": f"{FAM}@v1", "kind": "segment", "dim": "trend_reg", "value": "down", "effect": "-0.4",
                 "kept": "1"},
                {"variant": f"{FAM}@v1", "kind": "mfe", "dim": "losers_mfe_1r", "value": "0.45", "effect": "",
                 "kept": "1"}]
    got = V.order(cands, findings, doc)
    assert sorted(map(str, got)) == sorted(map(str, cands))                 # every candidate is still tried
    first = [V.label(c) for c in got[:4]]
    assert set(first[:3]) == {"+trend_h1_l", "+trend_h1_s", "+adx_min"} and first[3] == "rr 1.5→1.25"   # trend, then MFE
    root = repo(tmp_path)
    p = root / "results" / "data" / "findings.csv"
    p.parent.mkdir(parents=True)
    p.write_text("variant,family,kind,dim,value,n,e,n_rest,e_rest,effect,se,p,q,kept,note\n"
                 f"{FAM}@v1,{FAM},segment,trend_reg,down,40,-0.5,200,0.1,-0.6,0.1,0.001,0.01,1,\n"
                 f"{FAM}@v1,{FAM},segment,hour,9,40,-0.5,200,0.1,-0.6,0.1,0.001,0.3,0,\n", encoding="utf-8")
    assert [r["dim"] for r in Evolver(root, tmp_path / "data", now=NOW).findings_for(f"{FAM}@v1")] == ["trend_reg"]


def test_a_family_under_test_is_searched_once_its_3y_backfill_earns_it(tmp_path):
    """Owner, 2026-10-06: the evolver also searches `enabled: false` families (under test, never traded) once
    their 3Y backfill has >= 100 trades and a positive total under the current cost model."""
    from tradelab.backtest.engine import COSTS_V
    root = repo(tmp_path, portfolio=f"families:\n  {FAM}: {{enabled: false}}\n")
    data = tmp_path / "data"
    ev = Evolver(root, data, now=NOW)
    vs = ev.versions(FAM)
    assert ev.searchable(FAM, {"enabled": False}, vs) is None                      # no 3Y backfill yet
    cells = data / "research" / "backfill" / FAM / "v1"
    cells.mkdir(parents=True)

    def cell(sym, trades, r, costs_v=COSTS_V):
        (cells / f"{sym}_M5_3Y.json").write_text(json.dumps({"trades": trades, "r": r, "costs_v": costs_v}))
    cell("EURUSD", 60, 4.0)
    assert ev.searchable(FAM, {"enabled": False}, vs) is None                      # 60 trades: too few
    cell("GBPUSD", 50, 1.0)
    assert ev.searchable(FAM, {"enabled": False}, vs) == 1                         # 110 trades, +5R: searched
    cell("GBPUSD", 50, -9.0)
    assert ev.searchable(FAM, {"enabled": False}, vs) is None                      # pooled total below 0
    cell("GBPUSD", 50, 1.0, costs_v=COSTS_V - 1)
    assert ev.searchable(FAM, {"enabled": False}, vs) is None                      # an old cost model doesn't count
    assert ev.searchable(FAM, {"enabled": True}, vs) == 1                          # a trading family: as before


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


def test_a_specialization_starts_with_the_coarse_grid_on(tmp_path):
    """Its general search's key was rebuilt without the grid suffix, so with search.grid_points 5 (production since
    2026-10-06) no family was ever specialized; one key builder now (search_key)."""
    root, data = repo(tmp_path, symbols=("EURUSD", "GBPUSD")), tmp_path / "data"
    set_evolution(root, search={"grid_points": 5})
    ev = Evolver(root, data, now=NOW)
    win = ev.window()
    assert ev.search_key(FAM, 1, win).endswith("|g5|cpcv6|tune2")
    assert ev.search_key(FAM, 1, win, "EURUSD") == ev.search_key(FAM, 1, win).replace(f"{FAM}@v1", f"{FAM}@v1>EURUSD")
    drive(root, data, fake(sym_tune=rr_by_symbol))
    assert [e["symbol"] for e in events(data, "SEARCH") if e.get("symbol")] == ["EURUSD"]
