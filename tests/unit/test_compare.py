"""The comparison page (src/tradelab/research/compare.py): each version against holding its symbol and its random
entries (PLAN.md direction 9 part 2)."""
from datetime import datetime, timezone

from tradelab.research import compare as cp

UTC = timezone.utc
NOW = datetime(2026, 10, 14, 2, 0, tzinfo=UTC)
LONG = ("market: {symbols: [XAUUSD], timeframes: [H4]}\n"
        "open: {long: {trigger: close > open, order: {type: market}}}\n")
BOTH = ("market: {symbols: [NAS100], timeframes: [M5]}\n"
        "open: {long: {trigger: close > open}, short: {mirror_of: long}}\n")
SHORT = ("market: {symbols: [XAUUSD, GER40], timeframes: [H1]}\n"
         "open: {short: {trigger: close < open}}\n")
STARTS = {"3Y": "2023-04-01", "5Y": "2021-04-01", "10Y": "2016-04-01"}
BT_COLS = "variant,symbol,tf,period,start,end,n,e,sd,ci_lo,ci_hi,pf,dd,skipped,verdict,data_warning,score,sd_day,tracks"
BL_COLS = "symbol,rule,period,start,end,days,entries,exposure,total_pct,a_year_pct,swaps_pct,costs_pct,score,dd_pct,dd_sd,worst_12m_end,worst_12m_pct,note"


def _bt(variant, symbol, tf, period, n, score, dd=-10.0, sd_day=0.5, start=None):
    return (f"{variant},{symbol},{tf},{period},{start or STARTS[period]},2026-04-01,{n},0.1,1.5,0,0.2,1.2,{dd},,OPEN,,"
            f"{score},{sd_day},1")


def _bl(symbol, rule, period, score, dd_sd=-40, start=None, note=""):
    return f"{symbol},{rule},{period},{start or STARTS[period]},2026-04-01,778,1,1.0,10,3,-1,0,{score},-20,{dd_sd},,,{note}"


def _timing(name, per, n, real, anytime, p):
    return (f"| {name} (timing) | {per} | {n} | {n * 6} | {real:+.3f} | {anytime:+.3f} | {anytime:+.3f} | "
            f"{anytime + 0.03:+.3f} | {p:.3f} | x |")


def _repo(tmp_path, gold_scores=(1.5, 1.6, 1.4), bl_start=None):
    for d in ("results/data", "results/jobs", "control", "strategies"):
        (tmp_path / d).mkdir(parents=True, exist_ok=True)
    files = {"gold_drift": {1: LONG, 2: LONG}, "orb": {1: BOTH}, "mixed_sides": {1: SHORT}, "old": {1: LONG}}
    for fam, vs in files.items():
        (tmp_path / "strategies" / fam).mkdir()
        for v, text in vs.items():
            (tmp_path / "strategies" / fam / f"v{v}.tsf.yaml").write_text(text, encoding="utf-8")
    (tmp_path / "control" / "portfolio.yaml").write_text(
        "families:\n  orb: {enabled: true, pin: [v1]}\n  gold_drift: {enabled: false}\n"
        "  old: {enabled: false, prune: [v1]}\n  mixed_sides: {enabled: false}\n", encoding="utf-8")
    good = "| +9.0R 300tr (+0.03R/tr ±0.1) "
    (tmp_path / "results" / "BACKFILL.md").write_text(
        "| strategy | 1Y | 3Y | 5Y | 10Y |\n|---|---|---|---|---|\n"
        + "".join(f"| {n} " + good * 4 + "|\n" for n in ("gold_drift@v2", "old@v1", "mixed_sides@v1")),
        encoding="utf-8")
    bt = [BT_COLS]
    for per, sc in zip(cp.PERIODS, gold_scores):
        bt += [_bt("gold_drift@v2", "XAUUSD", "H4", per, 300, sc), _bt("gold_drift@v2", "ALL", "ALL", per, 300, sc),
               _bt("orb@v1", "NAS100", "M5", per, 900, 2.0), _bt("orb@v1", "ALL", "ALL", per, 900, 2.0)]
    bt.append(_bt("gold_drift@v2", "XAUUSD", "H4", "1Y", 40, 0.3, start="2025-04-01"))
    (tmp_path / "results" / "data" / "backtests.csv").write_text("\n".join(bt) + "\n", encoding="utf-8")
    bl = [BL_COLS]
    for per, sc in zip(cp.PERIODS, (1.67, 1.54, 1.24)):
        bl += [_bl("XAUUSD", "hold", per, sc, start=bl_start), _bl("XAUUSD", "sma200", per, round(sc - 0.1, 2), start=bl_start),
               _bl("XAUUSD", "mom12", per, round(sc - 0.2, 2), start=bl_start)]
    (tmp_path / "results" / "data" / "baselines.csv").write_text("\n".join(bl) + "\n", encoding="utf-8")
    jobs = tmp_path / "results" / "jobs"
    (jobs / "auto-placebo-gold_drift-v2.md").write_text(
        "\n".join([_timing("gold_drift@v2", "5Y", 230, 0.27, 0.13, 0.03), _timing("gold_drift@v2", "10Y", 430, 0.10, 0.07, 0.29)]),
        encoding="utf-8")
    (jobs / "orb-agent.md").write_text(
        "\n".join([_timing("orb@v1", "5Y", 900, 0.15, -0.01, 0.20), _timing("orb@v1", "10Y", 1700, 0.15, -0.08, 0.30)]),
        encoding="utf-8")
    (jobs / "auto-placebo-orb-v1.md").write_text(
        "\n".join([_timing("orb@v1", "5Y", 900, 0.15, -0.01, 0.001), _timing("orb@v1", "10Y", 1700, 0.15, -0.08, 0.001)]),
        encoding="utf-8")
    return tmp_path


def test_versions_are_the_trading_ones_and_the_candidates_not_pruned(tmp_path):
    # orb: enabled (on the demo); gold_drift v2 and mixed_sides v1: candidates; old v1: a candidate but pruned
    assert cp.versions(_repo(tmp_path)) == {"orb@v1": True, "gold_drift@v2": False, "mixed_sides@v1": False}


def test_long_only_is_a_long_side_and_no_short_one(tmp_path):
    root = _repo(tmp_path)
    assert cp.long_only(root, "gold_drift@v2") is True
    assert cp.long_only(root, "orb@v1") is False                      # a mirrored short side
    assert cp.long_only(root, "mixed_sides@v1") is False              # short only
    assert cp.long_only(root, "missing@v1") is None


def test_the_auto_placebo_answer_wins_and_the_timing_verdicts(tmp_path):
    t = cp.timing(_repo(tmp_path))
    assert t["orb@v1"]["5Y"]["p"] == 0.001                            # not the agent's job's 0.20
    assert t["gold_drift@v2"]["10Y"] == {"n": 430, "real": 0.10, "anytime": 0.07, "p": 0.29, "same": False}
    assert cp.timing_verdict(t["orb@v1"], 100) == "beats random entries"
    assert cp.timing_verdict(t["gold_drift@v2"], 100) == "mixed"
    late = {"5Y": {"n": 200, "p": 0.4}, "10Y": {"n": 400, "p": 0.3}}
    assert cp.timing_verdict(late, 100).startswith("no better than random entries")
    assert cp.timing_verdict({"5Y": {"n": 60, "p": 0.01}, "10Y": {"n": 400, "p": 0.01}}, 100) == "under 100 trades"
    assert cp.timing_verdict({"10Y": {"n": 400, "p": 0.01}}, 100) == "no timing placebo yet"
    fixed = {p: {"n": 800, "p": 1.0, "same": True} for p in ("5Y", "10Y")}   # tokyo_fix_gotobi: a 09:55 sell
    assert cp.timing_verdict(fixed, 100) == "not measurable: a fixed-time entry"


def test_a_long_only_track_gets_holding_as_its_yardstick(tmp_path):
    rows = cp.rows(_repo(tmp_path))
    gold = {r["period"]: r for r in rows if r["version"] == "gold_drift@v2" and r["symbol"] == "XAUUSD"}
    assert set(gold) == set(cp.PERIODS)                               # 1Y is not compared
    assert gold["10Y"]["hold_score"] == 1.24 and gold["10Y"]["gain"] == 0.16
    assert gold["3Y"]["trend_rule"] == "sma200" and gold["3Y"]["trend_score"] == 1.57
    assert gold["10Y"]["dd_sd"] == -20.0                              # dd -10R ÷ 0.5R a day
    assert cp.track_verdict(gold, 100) == "mixed"                     # 3Y and 5Y below holding, 10Y above
    orb = [r for r in rows if r["version"] == "orb@v1"]
    assert orb and all(r["kind"] == "trading" and r.get("hold_score") is None for r in orb)
    whole = [r for r in rows if r["version"] == "gold_drift@v2" and r["symbol"] == "ALL"]
    assert whole and all(r.get("hold_score") is None for r in whole)  # a basket has no single yardstick


def test_track_verdicts(tmp_path):
    up = cp.rows(_repo(tmp_path, gold_scores=(2.0, 2.0, 2.0)))
    per = {r["period"]: r for r in up if r["version"] == "gold_drift@v2" and r["symbol"] == "XAUUSD"}
    assert cp.track_verdict(per, 100) == "beats holding"
    assert cp.track_verdict({p: {**r, "gain": -0.1} for p, r in per.items()}, 100) == "holding is better"
    assert cp.track_verdict({**per, "3Y": {**per["3Y"], "n": 80}}, 100) == "under 100 trades"
    assert cp.track_verdict({p: r for p, r in per.items() if p != "5Y"}, 100) == "a period missing"


def test_a_stale_baseline_is_no_yardstick(tmp_path):
    # the baselines run weekly: until they catch up with a moved holdout, their periods start a month apart
    rows = cp.rows(_repo(tmp_path, bl_start="2016-03-01"))
    gold = {r["period"]: r for r in rows if r["version"] == "gold_drift@v2" and r["symbol"] == "XAUUSD"}
    assert gold["10Y"].get("hold_score") is None and "not this period" in gold["10Y"]["note"]
    assert cp.track_verdict(gold, 100) == "no yardstick"


def test_write_once_and_only_on_a_change(tmp_path):
    root = _repo(tmp_path)
    assert cp.write(root, NOW) is True
    md = (root / cp.MD).read_text(encoding="utf-8")
    assert "| orb@v1 | trading | yes | – |" in md and "beats random entries" in md
    assert "### gold_drift@v2" in md and "1.40 / 1.24" in md
    assert "### orb@v1" not in md                                     # a two-sided version has no hold table
    assert (root / cp.CSV).read_text(encoding="utf-8").startswith(",".join(cp.COLS))
    assert cp.write(root, NOW.replace(hour=3)) is False               # the date alone is no change
    (root / "control" / "portfolio.yaml").write_text("families: {}\n", encoding="utf-8")
    assert cp.write(root, NOW) is True                                # orb left the demo
