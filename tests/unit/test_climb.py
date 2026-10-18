"""T-69: the climb (evolver/climb.py, docs/EVOLUTION.md §4). The fake backtest of test_evolver.py plants edges in
known places, so a whole chain runs in seconds: a planted filter and a planted tuned value are climbed to, noise
makes nothing, the check window picks, the holdout is never read, and the version, the evolution files and
results/EVOLUTIONS.md are written."""
import json
from datetime import datetime, timezone

import pytest
import yaml

from tradelab import evolver
from tradelab.backtest.engine import COSTS_V
from tradelab.evidence import Ledger, Sample, gate
from tradelab.evolver import features as F
from tradelab.evolver import variants as V
from tradelab.evolver.climb import Climber, hints, merge
from tradelab.evolver.report import evolutions_md
from tradelab.evolver.store import Store
from tradelab.research.backfill import holdout_start
from tradelab.strategy.validate import validate_file

from .test_evolver import FAM, NOW, Fake, events, fake, repo

UTC = timezone.utc


def cells(root, data, fam=FAM, v=1, tracks=(("EURUSD", "M5"), ("EURUSD", "M15")), **periods):
    """The backfill cells a chain qualifies on: {period: (trades, total R)} per track."""
    d = data / "research" / "backfill" / fam / f"v{v}"
    d.mkdir(parents=True, exist_ok=True)
    for per, (n, r) in (periods or {"10Y": (300, 12.0)}).items():
        for sym, tf in tracks:
            (d / f"{sym}_{tf}_{per}.json").write_text(json.dumps({"costs_v": COSTS_V, "trades": n, "r": r}))


def drive(root, data, bt, now=NOW, limit=3000) -> list[str]:
    out = []
    for _ in range(limit):
        msg = evolver.step(root, data, now=now, backtest_fn=bt, cache=object())
        if msg is None:
            return out
        out.append(msg)
    raise AssertionError("the climb never finished")


def rr_peak(params, rng):
    """R a trade peaks at rr 2.0 (the file has 1.5): +0.30 there, falling 0.4 per unit of rr away from it."""
    return 0.3 - 0.4 * abs(float(params["rr"]) - 2.0)


def test_the_windows_train_on_seven_years_and_check_the_last_three(tmp_path):
    ev = Climber(repo(tmp_path), tmp_path / "data", now=NOW)
    w = ev.climb_window()
    end = holdout_start(NOW)
    assert w["check"][1] == end.isoformat() and w["train"][1] == w["check"][0]
    assert w["train"][0][:7] == f"{end.year - 10}-{end.month:02d}" and w["check"][0][:7] == f"{end.year - 3}-{end.month:02d}"
    assert ev.cell_period() == "10Y"


def test_a_planted_filter_is_climbed_to_and_becomes_a_valid_version(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    calls = []
    drive(root, data, fake({"trend_h1_l": (0.9, 0.2, -0.9)}, calls=calls))
    assert all(b <= holdout_start(NOW) for _, b in calls)              # the holdout is never read
    new = events(data, "NEW")
    assert [e["variant"] for e in new] == [f"{FAM}@v2"] and new[0]["origin"] == "evolver"
    path = root / "strategies" / FAM / "v2.tsf.yaml"
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    lin = doc["meta"]["lineage"]
    assert lin["origin"] == "evolver" and lin["parent"] == f"{FAM}@v1"
    assert {"path": "evolution.optional_filters.trend_h1_l", "from": "off", "to": "on"} in lin["changes"]
    ev = lin["evidence"]
    assert ev["train"]["new"]["total_r"] > ev["train"]["base"]["total_r"]
    assert ev["check"]["new"]["n"] >= 100 and ev["check"]["new"]["total_r"] >= ev["check"]["base"]["total_r"]
    assert "swing score" in ev["why"] and ev["check"]["new"]["score"] >= ev["check"]["base"]["score"]   # T-120's rule
    rep = validate_file(path, root=root)
    assert rep.ok and not [i for i in rep.issues if i.code == "W_ONE_CHANGE"]   # a chain: not one change
    assert "v2 (evolver, from london_breakout@v1, e" in (root / "strategies" / FAM / "CHANGELOG.md").read_text(encoding="utf-8")
    evo = sorted((root / "results" / "evolutions").glob(f"{FAM}_v1_e*.tsf.yaml"))
    assert evo and "for reading only" in evo[0].read_text(encoding="utf-8")
    chain = Store(data).chains(FAM)[-1]
    assert chain["outcome"] == "new" and chain["version"] == f"{FAM}@v2" and chain["rounds"][0]["kept"]
    assert chain["rounds"][0]["change"] == "+trend_h1_l"
    tried = [r for r in Store(data).registry(FAM) if r["role"] in ("climb", "combo") and r.get("ledger")]
    assert len(Ledger(data).pool(f"evolver:{FAM}")) == len(tried) > 5               # every variant tried counts
    md = evolutions_md(data, now=NOW)
    assert f"## {FAM}: C-0001 from {FAM}@v1" in md and "**new**" in md and "+trend_h1_l" in md
    assert "← **the pick**" in md and f"→ **{FAM}@v2**" in md
    # the chain is done for this base: the next one waits for a new base version
    assert drive(root, data, fake({"trend_h1_l": (0.9, 0.2, -0.9)})) == []


def test_a_tuned_value_climbs_step_by_step_toward_its_peak(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, fake(tune=rr_peak))
    chain = Store(data).chains(FAM)[-1]
    kept = [r for r in chain["rounds"] if r.get("kept")]
    assert len(kept) >= 2                                              # more than one step: a climb, not a jump
    assert all("rr" in r["change"] for r in kept)
    doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
    assert 1.75 <= doc["params"]["rr"] <= 2.0
    assert any(r.get("half") for r in chain["rounds"])                 # it ended on a half-step retry
    ok = [r for r in chain["rounds"] if r.get("kept")]
    assert all(r["after"]["total"] > r["before"]["total"] for r in ok)


def test_noise_makes_no_version(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, fake())
    assert not events(data, "NEW") and not (root / "strategies" / FAM / "v2.tsf.yaml").exists()
    chain = Store(data).chains(FAM)[-1]
    assert chain["outcome"] == "nothing" and [r["half"] for r in chain["rounds"]] == [False, True]
    assert "no evolution" in chain["why"]


def test_a_filter_that_drops_trades_counts_when_the_total_is_higher(tmp_path):
    # keeps 70% of the trades at a higher total: the trade count is free, the biggest total is the goal (owner, 2026-10-11)
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, fake({"trend_h1_l": (0.7, 0.35, -0.75)}))
    assert events(data, "NEW")
    reg = [r for r in Store(data).registry(FAM) if r["role"] == "climb" and "trend_h1_l" in json.dumps(r["changes"])]
    assert any(r["ok"] for r in reg) and not any("trades" in r["why"] and "% of" in r["why"] for r in reg)


def test_an_edge_that_dies_on_check_makes_no_version(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    w = Climber(root, data, now=NOW).climb_window()
    until = datetime.fromisoformat(w["check"][0])
    drive(root, data, fake({"trend_h1_l": (0.9, 0.2, -0.9)}, edge_until=until, shift={"EURUSD@M5": 0.0}))
    chain = Store(data).chains(FAM)[-1]
    assert chain["evolutions"] and chain["outcome"] in ("nothing", "new")
    # on check the filter only drops trades (no edge there): fewer trades of the same mean = a lower total
    assert chain["outcome"] == "nothing" and not events(data, "NEW")


def test_which_families_climb_and_in_what_order(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    ev = Climber(root, data, now=NOW)
    assert ev.queue({}) == []                                           # no backfill numbers yet
    cells(root, data, **{"10Y": (300, -5.0), "3Y": (150, 2.0), "5Y": (200, 3.0)})
    q = ev.queue({})
    assert [(x["family"], x["rank"][0]) for x in q] == [(FAM, 1)] and "3Y" in q[0]["why"]
    cells(root, data, **{"10Y": (300, -5.0), "3Y": (150, 2.0), "5Y": (200, -1.0)})
    assert ev.queue({}) == []                                           # 10Y and 5Y below 0: not a base
    cells(root, data, **{"10Y": (40, 5.0)})                            # 2 tracks: 80 trades
    assert ev.queue({}) == []                                           # 10Y positive on too few trades


def test_under_test_the_base_is_the_best_finished_version_not_the_newest(tmp_path):
    root = repo(tmp_path, portfolio="families:\n  london_breakout: {enabled: false}\n", versions=3)
    data = tmp_path / "data"
    ev = Climber(root, data, now=NOW)
    vs = ev.versions(FAM)
    cells(root, data, v=1, **{"10Y": (300, 4.0)})
    cells(root, data, v=2, **{"10Y": (300, 9.0)})                     # the best 10Y (no trade logs: by total)
    assert ev.base_version(FAM, {"enabled": False}, vs) == 3           # v3's 10Y still runs: wait for it
    cells(root, data, v=3, **{"10Y": (300, 1.0)})                      # v3 lost to its parent
    assert ev.base_version(FAM, {"enabled": False}, vs) == 2
    assert ev.base_version(FAM, {"enabled": False, "prune": ["v2"]}, vs) == 1
    cells(root, data, v=3, **{"10Y": (40, 20.0)})                      # 80 trades: not judged
    assert ev.base_version(FAM, {"enabled": False}, vs) == 2
    assert ev.base_version(FAM, {"enabled": True}, vs) == 1            # enabled: the champion, as before


def test_the_base_needs_100_trades_on_train(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, fake(per_day=0))
    chain = Store(data).chains(FAM)[-1]
    assert chain["outcome"] == "refused" and "base on train" in chain["why"]


def test_the_score_gates_take_a_cleaner_step_with_a_lower_total():
    """T-120 (owner 2026-10-12): decide.climb_better judges by profit at equal swing; the total rule would refuse."""
    days = [f"20{y:02d}-0{m}-1{d}" for y in range(16, 23) for m in range(1, 10) for d in range(0, 5)]
    base = [(t, 1.0 if i % 2 == 0 else -0.8) for i, t in enumerate(days)]                   # +0.1R a day, a big swing
    clean = [(t, 0.2 if i % 2 == 0 else -0.2) for i, t in enumerate(days) if i % 2 == 0 or i % 10 == 1]
    win = ("2016-01-01T00:00:00+00:00", "2023-01-01T00:00:00+00:00")
    g, s = gate("decide.climb_better"), Sample.trades(clean, base=Sample.trades(base))
    assert sum(r for _, r in clean) < sum(r for _, r in base)
    v = g.test(s, record=False, window=win, cost_r=0.02)
    assert v and v.num["score"] > v.num["score_base"], v.why
    assert not gate("decide.climb_better_total").test(s, record=False)                       # the way back: no
    assert "under 1× its costs" in g.test(s, record=False, window=win, cost_r=0.5).why      # the cost guard
    assert not g.test(Sample.trades(clean[:60], base=Sample.trades(base)), record=False, window=win)   # < 100 trades
    c = gate("decide.climb_check")
    assert c.test(s, record=False, objective="score", window=win)                           # check: the score holds
    assert not c.test(s, record=False)                                                       # the total rule's check: no


def test_the_climb_gates():
    days = [f"20{y:02d}-0{m}-1{d}" for y in range(16, 23) for m in range(1, 10) for d in range(0, 5)]
    base = [(t, (-1.0) ** i * 1.0) for i, t in enumerate(days)]
    up = [(t, r + 0.2) for t, r in base]
    g = gate("decide.climb_better_total")                                                      # objective: total
    assert g.test(Sample.trades(up, base=Sample.trades(base)), record=False)
    assert not g.test(Sample.trades(base, base=Sample.trades(base)), record=False)          # not higher
    worse = [(t, r - 0.05) for t, r in up]                                                       # lower R a trade
    assert not g.test(Sample.trades(worse + [(t, 0.15) for t in days[:40]], base=Sample.trades(up)), record=False)
    more = up + [(t, 0.25) for t in days]                                                         # twice the trades, same
    assert g.test(Sample.trades(more, base=Sample.trades(up)), record=False)                     # R a trade: a bigger total
    late = [(t, r + (0.6 if t >= "2021" else -0.05)) for t, r in base]                          # better in 2 of 7 years
    assert not g.test(Sample.trades(late, base=Sample.trades(base)), record=False)
    c = gate("decide.climb_check")
    assert c.test(Sample.trades(up, base=Sample.trades(base)), record=False)
    assert not c.test(Sample.trades(up[:50], base=Sample.trades(base)), record=False)          # < 100 trades


def test_merge_keeps_one_change_per_path_from_the_base():
    a = merge([], {"path": "params.rr", "from": 1.5, "to": 1.75})
    a = merge(a, {"path": "params.rr", "from": 1.75, "to": 2.0})
    assert a == [{"path": "params.rr", "from": 1.5, "to": 2.0}]
    b = merge(a, {"path": "evolution.optional_filters.x", "from": "off", "to": "on"})
    assert merge(b, {"path": "evolution.optional_filters.x", "from": "on", "to": "off"}) == a   # back off: gone


def test_a_filter_switches_off_again_and_half_steps():
    import pathlib
    doc = yaml.safe_load((pathlib.Path(__file__).resolve().parents[2] / "strategies" / "archive" / FAM / "v1.tsf.yaml")
                         .read_text(encoding="utf-8"))
    on = V.apply(doc, [{"path": "evolution.optional_filters.adx_min", "from": "off", "to": "on"}])
    assert "adx_min" in V.filters_on(on)
    off = V.apply(on, [{"path": "evolution.optional_filters.adx_min", "from": "on", "to": "off"}])
    assert "adx_min" not in V.filters_on(off) and off["filters"] == doc["filters"]
    assert V.neighbour(doc, "rr", 1.5, 1, half=True) == pytest.approx(1.625)
    assert V.label([{"path": "evolution.optional_filters.adx_min", "from": "on", "to": "off"}]) == "-adx_min"


def test_hints_say_how_far_the_trades_went():
    rows = [{"r": -1.0, "mfe_r": 1.2, "exit_reason": "SL", "post_r": 1.5},
            {"r": -1.0, "mfe_r": 0.3, "exit_reason": "SL", "post_r": 0.2},
            {"r": 2.0, "mfe_r": 2.4, "exit_reason": "TP", "post_r": 0.5},
            {"r": 0.5, "mfe_r": None, "exit_reason": "TIME", "post_r": None}]
    h = hints(rows)
    assert h == {"n": 4, "measured": 3, "losers_1r": 0.5, "winners_mfe": 2.4, "tp_share": 0.25, "stops_back_1r": 0.5}
    assert hints([{"r": 1.0, "exit_reason": "TP"}])["measured"] == 0           # a cell from before T-69: no MFE


def test_evolution_files_are_never_loaded_backfilled_or_traded(tmp_path):
    from tradelab.node.bundle import strategy_files
    from tradelab.research.backfill import discover
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, fake({"trend_h1_l": (0.9, 0.2, -0.9)}))
    assert list((root / "results" / "evolutions").glob("*.tsf.yaml"))
    assert all("results" not in str(c.path) for c in discover(root))
    assert all("evolutions" not in str(p) for p in strategy_files(root, None))


# ---------------- the machinery under the climb (moved from test_evolver.py) ----------------
def test_moves_stay_inside_the_evolution_block():
    import pathlib
    from tradelab.evolver.climb import moves
    doc = yaml.safe_load((pathlib.Path(__file__).resolve().parents[2] / "strategies" / "archive" / FAM / "v1.tsf.yaml")
                         .read_text(encoding="utf-8"))
    tune = V.tune(doc)                       # the file's ranges plus the default stop/target ranges (T-66)
    ms = moves(doc)
    for c in ms:
        if c["path"].startswith("params."):
            spec = tune[c["path"].split(".")[1]]
            assert spec["min"] <= c["to"] <= spec["max"] and abs(abs(c["to"] - c["from"]) - spec["step"]) < 1e-9
    assert {c["path"] for c in ms if c["path"].startswith(V.FILTER)} == {
        V.FILTER + n for n in ("trend_h1_l", "trend_h1_s", "adx_min")}
    assert not [c for c in moves(doc, half=True) if c["path"].startswith(V.FILTER)]   # a retry: params only
    with pytest.raises(ValueError):
        V.apply(doc, [{"path": "close.take_profit.r", "from": 1.5, "to": 2}])
    frozen = {k: v for k, v in doc.items() if k != "evolution"}
    assert moves(frozen) == []


def test_the_cap_makes_the_family_need_review(tmp_path):
    from tradelab.evolver import portfolio as PF
    old = "[v2, v3, v4, v5, v6, v7, v8, v9]"                       # retired by the evolver: still in the cap
    root, data = repo(tmp_path, versions=10, portfolio=f"families:\n  london_breakout: {{enabled: true, prune: {old}, "
                                                        f"retired: {old}}}\n"), tmp_path / "data"
    cells(root, data, v=1)
    calls = []
    drive(root, data, fake(calls=calls))
    assert calls == [] and events(data, "NEEDS_REVIEW")
    PF.write(root, FAM, "prune", 2)                                # the Executor archives one: a slot frees
    ev = Climber(root, data, now=NOW)
    assert ev.limit(FAM, ev.portfolio()[FAM], ev.versions(FAM)) is None


def test_one_process_steps_at_a_time(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    other = Store(data)
    assert other.lock()
    assert evolver.step(root, data, now=NOW, backtest_fn=fake(), cache=object()) is None     # held elsewhere
    other.unlock()
    assert evolver.step(root, data, now=NOW, backtest_fn=fake(), cache=object()).startswith("evolver: climb")
    assert other.lock()                                            # released after the step


def test_a_chain_never_mixes_cost_models(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    bt = fake({"trend_h1_l": (0.9, 0.2, -0.9)})
    evolver.step(root, data, now=NOW, backtest_fn=bt, cache=object())      # the chain starts
    st = Store(data).state()
    st["search"]["costs_v"] = COSTS_V - 1                                  # as if begun under the old model
    Store(data).save(st)
    assert "dropped (measured under older rules or costs)" in evolver.step(root, data, now=NOW, backtest_fn=bt,
                                                                           cache=object())
    drive(root, data, bt)
    assert [e["variant"] for e in events(data, "NEW")] == [f"{FAM}@v2"]


def test_a_chain_whose_file_is_archived_ends_instead_of_failing_every_plan(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    bt = fake({"trend_h1_l": (0.9, 0.2, -0.9)})
    evolver.step(root, data, now=NOW, backtest_fn=bt, cache=object())      # the chain starts
    st = Store(data).state()
    path = root / st["search"]["path"]
    path.rename(path.with_suffix(".gone"))                                 # the Lab archived the family meanwhile
    units, ended = Climber(root, data, now=NOW, backtest_fn=bt, cache=object()).units(st)
    assert units == [] and "gone" in ended and st["search"] is None        # the planner's side
    assert st["done"][FAM]["outcome"] == "gone"
    assert "gone" in evolver.step(root, data, now=NOW, backtest_fn=bt, cache=object())   # the step's side
    assert Store(data).state()["search"] is None


def _outcome(data):
    rows = [(r["role"], r.get("n"), r.get("d"), r.get("ok")) for r in Store(data).registry()]
    return rows, [(e["event"], e.get("variant"), e.get("why")) for e in events(data) if e["event"] in ("NEW", "REFUSED")]


def test_the_pool_gives_the_same_results_as_one_process(tmp_path):
    from .test_evolver import set_workers
    one, many = tmp_path / "one", tmp_path / "many"
    r1 = repo(one)
    cells(r1, one / "data")
    drive(r1, one / "data", fake({"trend_h1_l": (0.9, 0.2, -0.9)}))
    r2 = repo(many)
    set_workers(r2, 3)
    cells(r2, many / "data")
    msgs = drive(r2, many / "data", fake({"trend_h1_l": (0.9, 0.2, -0.9)}))
    assert any("3 backtest(s)" in m for m in msgs)                   # three side by side in one step
    assert _outcome(one / "data") == _outcome(many / "data")
    assert [e[0] for e in _outcome(many / "data")[1]] == ["NEW"]


def test_the_bases_trades_come_from_its_10y_cell(tmp_path):
    plain, withcells = tmp_path / "plain", tmp_path / "cells"
    edge = {"trend_h1_l": (0.9, 0.2, -0.9)}
    r1 = repo(plain)
    cells(r1, plain / "data")
    drive(r1, plain / "data", fake(edge))
    root, data = repo(withcells), withcells / "data"
    w = Climber(root, data, now=NOW).climb_window()
    a, b = datetime.fromisoformat(w["train"][0]), datetime.fromisoformat(w["check"][1])
    for tf in ("M5", "M15"):                                          # the backfill's continuous 10Y run
        out = fake(edge)(yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8")),
                         "EURUSD", tf, a, b)
        p = data / "research" / "backfill" / FAM / "v1" / f"EURUSD_{tf}_10Y.json"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps({**out, "r": 10.0, "start": w["train"][0], "end": w["check"][1], "costs_v": COSTS_V}))
    calls = []
    drive(root, data, fake(edge, calls=calls))
    assert _outcome(plain / "data") == _outcome(data)                 # the same chain, the same result
    assert Store(data).state()["done"][FAM]["from_cells"] >= 2        # the base's train came from the cells
    assert (a, datetime.fromisoformat(w["train"][1])) in calls        # (the variants' train ran)


# ---------------- widening: add a symbol group, add a timeframe (T-121) ----------------
def bars(data, *symbols, start="2010-01-01", end="2027-01-01"):
    """A coverage.json for each symbol (the bar cache's record of what it holds): bars over the whole window."""
    a, b = (datetime.fromisoformat(x).replace(tzinfo=UTC).timestamp() for x in (start, end))
    for sym in symbols:
        d = data / "bars" / "icmarkets" / sym / "M1"
        d.mkdir(parents=True, exist_ok=True)
        (d / "coverage.json").write_text(json.dumps([[a, b]]))


def test_a_planted_group_is_climbed_to_and_a_losing_timeframe_is_not(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    bars(data, "EURUSD", "GBPUSD", "USDJPY", "AUDUSD")                # the rest of fx has no bars: left out
    shift = {f"{s}@{tf}": 0.3 for s in ("GBPUSD", "USDJPY", "AUDUSD") for tf in ("M5", "M15")}
    shift.update({f"{s}@{tf}": -0.5 for s in ("EURUSD", "GBPUSD", "USDJPY", "AUDUSD") for tf in ("M1", "M30")})
    shift.update({"EURUSD@M5": 0.05, "EURUSD@M15": 0.05})
    drive(root, data, fake(shift=shift, per_day=1))
    doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
    assert doc["market"]["symbols"] == ["EURUSD", "GBPUSD", "USDJPY", "AUDUSD"]      # the whole usable fx group
    assert doc["market"]["timeframes"] == ["M5", "M15"]                               # M1 and M30 lose: not added
    assert validate_file(root / "strategies" / FAM / "v2.tsf.yaml", root=root).ok
    chain = Store(data).chains(FAM)[-1]
    assert chain["rounds"][0]["change"] == "+group fx: GBPUSD,USDJPY,AUDUSD (symbol)"
    reg = Store(data).registry(FAM)
    tried = {V.label([r["step"]]) for r in reg if r["role"] == "climb" and r.get("step")}
    assert {"+M1 (timeframe)", "+M30 (timeframe)", "+group jpy: USDJPY (symbol)"} <= tried   # each a ledger trial
    assert len(Ledger(data).pool(f"evolver:{FAM}")) == len([r for r in reg if r.get("ledger")])


class Better:
    """A gate verdict that passes (the whole is better): only the added tracks' own guard can refuse."""
    why = "better"

    def __bool__(self):
        return True


class Pass:
    def test(self, *a, **kw):
        return Better()


def test_a_widening_whose_added_tracks_lose_on_their_own_is_refused(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    ev = Climber(root, data, now=NOW)
    ev.g = lambda name: Pass()
    add = {"path": "market.symbols", "from": ["EURUSD"], "to": ["EURUSD", "GBPUSD"], "group": "fx"}
    s = {"id": "C-0001/N001", "family": FAM, "parent": f"{FAM}@v1", "path": f"strategies/{FAM}/v1.tsf.yaml",
         "tracks": [["EURUSD", "M15"]], "noise": {"seed": 1},
         "variants": {"P": {"changes": []}, "W": {"changes": [add], "role": "variant"}}}
    own = {"EURUSD": 0.4}

    def trades(s, vid, period, tracks=None):
        return sorted((f"2020-01-{d:02d}T10:00:00", own[sym]) for sym, _ in (tracks or ev.vtracks(s, vid))
                      for d in range(1, 29))
    ev.trades = trades
    own["GBPUSD"] = -0.1                                              # the whole still earns: EURUSD carries it
    assert not ev._measure(s, "W", "P", "climb")
    assert "the added tracks lose on their own" in s["variants"]["W"]["why"]
    own["GBPUSD"] = 0.1
    assert ev._measure(s, "W", "P", "climb")
    assert ev.added(s, "W", "P") == [["GBPUSD", "M15"]]


def test_the_null_climb_widens_like_the_real_one(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    bars(data, "EURUSD", "GBPUSD", "USDJPY")
    ev = Climber(root, data, now=NOW)
    doc = yaml.safe_load((root / "strategies" / FAM / "v1.tsf.yaml").read_text(encoding="utf-8"))
    real = {"window": ev.climb_window()}
    null = {**real, "noise": {"seed": 4, "block_days": 20, "until": real["window"]["train"][1]}}
    wide = [c for c in ev.moves(doc, False, real) if c["path"] in V.MARKET]
    assert wide and ev.moves(doc, False, null) == ev.moves(doc, False, real)
    assert {c.get("group") for c in wide} >= {"fx", "jpy"} and ev.moves(doc, True, real) == ev.moves(doc, True)
    late = Climber(root, data, now=NOW)
    late.widen_on = False                                             # climb.widen: false, the way back
    assert not [c for c in late.moves(doc, False, real) if c["path"] in V.MARKET]


# ---------------- invented filters (T-144) ----------------
class FakeInv(Fake):
    """The fake market plus a feature the file never names: each trade's `vol` (0..2, from the trade alone); a trade
    under 0.4 loses 1.5R more. A features run (context=True) returns each trade's values; an invented filter on
    `vol` that is switched on keeps only the trades its cut keeps (the other invented filters change nothing)."""

    def __call__(self, doc, symbol, tf, start, end, cache=None, context=False, noise=None):
        import random
        import re
        import zlib
        out = super().__call__(doc, symbol, tf, start, end, cache)
        on = V.filters_on(doc)
        cuts = [(m.group(1), float(m.group(2))) for f in (doc.get("evolution") or {}).get("optional_filters") or []
                if f["name"] in on and f["name"].startswith("inv_vol")
                for m in [re.search(r"(>=|<=) (-?[\d.]+)$", f["when"])] if m]
        rows, ctx = [], []
        for t in out["trade_log"]:
            vol = random.Random(zlib.crc32(f"{symbol}{tf}{t[0]}".encode())).uniform(0, 2)
            if not all(vol >= c if op == ">=" else vol <= c for op, c in cuts):
                continue
            t = list(t)
            t[3] = round(t[3] - (1.5 if vol < 0.4 else 0.0), 4)
            rows.append(t)
            ctx.append({"inv_vol": round(vol, 4), "inv_hour": float(t[0][11:13])})
        out.update(trades=len(rows), trade_log=rows, **({"trade_context": ctx} if context else {}))
        return out


def invent_on(root):
    p = root / "control" / "evolution.yaml"
    cfg = yaml.safe_load(p.read_text(encoding="utf-8"))
    cfg["climb"]["invent"] = ["filters"]
    p.write_text(yaml.safe_dump(cfg, sort_keys=False), encoding="utf-8")


def test_a_planted_feature_is_invented_as_a_filter_and_becomes_a_valid_version(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    invent_on(root)
    cells(root, data)
    drive(root, data, FakeInv(shift={"EURUSD@M5": 0.3, "EURUSD@M15": 0.3}))
    chain = Store(data).chains(FAM)[-1]
    first = chain["rounds"][0]
    assert first["invented"]["cuts"] > 3 and first["invented"]["tried"][0].startswith("vol >= ")
    assert chain["outcome"] == "new", chain["why"]
    doc = yaml.safe_load((root / "strategies" / FAM / "v2.tsf.yaml").read_text(encoding="utf-8"))
    inv = [c for c in doc["meta"]["lineage"]["changes"] if c.get("invented")]
    assert [c["invented"]["feature"] for c in inv] == ["vol"] and inv[0]["path"].endswith("inv_vol_min")
    assert 0.3 <= inv[0]["invented"]["cut"] <= 0.5
    assert doc["meta"]["lineage"]["evidence"]["invented"][0].startswith("+inv_vol_min [invented: vol >= ")
    assert any(f["name"] == "inv_vol_min" for f in doc["filters"]) and doc["indicators"]["inv_atr100"]
    assert validate_file(root / "strategies" / FAM / "v2.tsf.yaml", root=root).ok
    # the stricter bar: every invented filter taken passed 1.5 se, and every cut made is a ledger trial
    reg = [r for r in Store(data).registry(FAM) if r["role"] == "climb" and (r.get("step") or {}).get("invented")]
    assert reg and all(r["z"] >= 1.5 for r in reg if r["ok"])
    trials = [t for t in Ledger(data).pool(f"evolver:{FAM}") if t.get("role") == "invented"]
    assert len(trials) == sum((r.get("invented") or {}).get("cuts", 0) for r in chain["rounds"])
    assert sum(1 for r in chain["rounds"] if r.get("invented")) <= 10
    assert "invented" in evolutions_md(data, now=NOW)


def test_invention_is_off_by_setting_and_never_in_a_half_step_retry(tmp_path):
    root, data = repo(tmp_path), tmp_path / "data"
    cells(root, data)
    drive(root, data, FakeInv())                                    # climb.invent: [] (test_evolver's repo)
    chain = Store(data).chains(FAM)[-1]
    assert not any(r.get("invented") for r in chain["rounds"])
    invent_on(root)
    ev = Climber(root, data, now=NOW)
    s = {"half": True, "variants": {"P": {"changes": []}}, "best": "P", "path": f"strategies/{FAM}/v1.tsf.yaml"}
    assert ev.invent == {"filters"} and not ev.inventing(s) and ev.inventing({**s, "half": False})
    two = [F.change({"feature": f, "op": ">=", "cut": 0.5, "side": None}) for f in ("vol", "trend")]
    assert not ev.inventing({**s, "half": False, "variants": {"P": {"changes": two}}})     # 2 a chain at most
    # a null chain's features run measures on its own shuffled path
    null = {"noise": {"seed": 3}, "variants": {"R1F": {"features": True}, "R1V1": {}}}
    assert ev.unit_kw(null, "R1F") == {"noise": {"seed": 3}, "context": True} and ev.unit_kw(null, "R1V1") == {"noise": {"seed": 3}}
