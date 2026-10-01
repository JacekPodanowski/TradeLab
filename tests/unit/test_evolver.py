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


def repo(tmp_path, portfolio=PORTFOLIO, versions=1) -> Path:
    root = tmp_path / "repo"
    shutil.copytree(ROOT / "config", root / "config")
    (root / "control").mkdir(parents=True)
    for f in ("evolution.yaml", "symbols.yaml"):
        shutil.copy(ROOT / "control" / f, root / "control" / f)
    (root / "control" / "portfolio.yaml").write_text(portfolio, encoding="utf-8")
    doc = yaml.safe_load((ROOT / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    doc["market"]["symbols"] = ["EURUSD"]                       # two tracks: EURUSD M5 and M15
    d = root / "strategies" / FAM
    d.mkdir(parents=True)
    for v in range(1, versions + 1):
        doc["meta"]["version"] = v
        (d / f"v{v}.tsf.yaml").write_text(yaml.safe_dump(doc, sort_keys=False), encoding="utf-8")
    return root


def fake(features=None, tune=None, per_day=4, sd=1.0, calls=None):
    """A backtest whose trades depend only on (track, day, i), so every variant sees the same market.
    features = {filter: (p_good, add_good, add_bad)}: switching that filter on drops its bad trades.
    tune(params, rng) -> an R shift for the tune params (a planted effect, or noise)."""
    features = features or {}

    def bt(doc, symbol, tf, start, end, cache=None):
        if calls is not None:
            calls.append((start, end))
        on, params = V.filters_on(doc), doc.get("params") or {}
        rows, day = [], start.replace(hour=0)
        while day < end:
            if day.weekday() < 5:
                for i in range(per_day):
                    rng = random.Random(zlib.crc32(f"{symbol}{tf}{day:%Y%m%d}{i}".encode()))
                    r, keep = rng.gauss(0, sd), True
                    for name, (p, good, bad) in sorted(features.items()):
                        ok = rng.random() < p
                        r += good if ok else bad
                        keep &= ok or name not in on
                    if tune:
                        r += tune(params, random.Random(zlib.crc32(f"{json.dumps(params, sort_keys=True)}{symbol}{tf}{day}{i}".encode())))
                    t = day + timedelta(hours=8 + i)
                    if keep:
                        rows.append([t.isoformat(timespec="seconds"), (t + timedelta(minutes=30)).isoformat(timespec="seconds"),
                                     "long", round(r, 4), "TP", None, None])
            day += timedelta(days=1)
        return {"trades": len(rows), "trade_fields": TRADE_FIELDS, "trade_log": rows, "data_warning": None}
    return bt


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


@pytest.mark.parametrize("far, found", [(-0.5, False), (0.1, True)])
def test_a_tuned_value_needs_positive_neighbours(tmp_path, far, found):
    root, data = repo(tmp_path), tmp_path / "data"
    drive(root, data, fake({"trend_h1_s": (0.9, 0.12, -0.2)}, tune=lambda p, rng: {1.75: 0.3, 2.0: far}.get(p["rr"], 0.0)))
    if found:
        doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
        assert doc["params"]["rr"] == 1.75
    else:
        assert not events(data, "NEW")
        assert "lucky spike" in events(data, "REFUSED")[-1]["why"]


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
    win = Evolver(root, data, now=NOW).window()
    for tf in ("M5", "M15"):
        p = data / "research" / "backfill" / FAM / "v1" / f"EURUSD_{tf}_1Y.json"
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
    assert min(s for s, _ in calls) == datetime(2025, 3, 1, tzinfo=UTC)          # 12 months before it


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
    doc = yaml.safe_load((ROOT / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    tune = doc["evolution"]["tune"]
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


def test_a_switched_on_filter_compiles():
    doc = yaml.safe_load((ROOT / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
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
