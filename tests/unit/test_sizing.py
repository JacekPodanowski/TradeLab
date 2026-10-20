"""research/sizing.py: equal-swing risk multipliers, once a month."""
from datetime import date

import yaml

from tradelab.research import sizing as S


def make(tmp_path, rows, portfolio="families:\n  a: {enabled: true}\n  b: {enabled: true}\n  c: {enabled: false}\n"):
    (tmp_path / "control").mkdir(exist_ok=True)
    (tmp_path / "control" / "portfolio.yaml").write_text(portfolio, encoding="utf-8")
    for fam in ("a", "b", "c"):
        (tmp_path / "strategies" / fam).mkdir(parents=True, exist_ok=True)
        (tmp_path / "strategies" / fam / "v1.tsf.yaml").write_text("x: 1\n", encoding="utf-8")
    d = tmp_path / "results" / "data"
    d.mkdir(parents=True, exist_ok=True)
    lines = ["variant,symbol,tf,period,n,sd_day"] + [f"{v},ALL,,10Y,{n},{sd}" for v, n, sd in rows]
    (d / "backtests.csv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def test_weight_limits_and_defaults():
    assert S.weight(1.0, 2.0, 500, None) == 0.5
    assert S.weight(1.0, 0.1, 500, None) == 3.0 and S.weight(1.0, 10, 500, None) == 0.25     # the bounds
    assert S.weight(1.0, 2.0, 99, None) == 1.0 and S.weight(1.0, None, 500, None) == 1.0     # < 100 trades, no 10Y
    assert S.weight(1.0, 0.5, 500, 1.0) == 1.5 and S.weight(1.0, 4.0, 500, 1.0) == round(1 / 1.5, 3)  # monthly step


def manual(tmp_path):
    (tmp_path / "control" / "sizing.yaml").write_text("mode: manual\nenabled: false\n", encoding="utf-8")


def test_first_run_freezes_the_median_target(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
    manual(tmp_path)
    doc = S.update(tmp_path, date(2026, 11, 1))
    assert doc["target_sd_day"] == 2.0 and doc["enabled"] is False
    assert doc["weights"] == {"a": 2.0, "b": 0.667} and "c" not in doc["weights"]
    assert S.update(tmp_path, date(2026, 11, 20)) is None                     # once a month
    make(tmp_path, [("a@v1", 200, 4.0), ("b@v1", 300, 4.0)])
    nxt = S.update(tmp_path, date(2026, 12, 1))
    assert nxt["target_sd_day"] == 2.0                                        # frozen
    assert nxt["weights"]["a"] == round(2.0 / 1.5, 3)                         # 0.5 wanted, at most /1.5 from 2.0
    assert yaml.safe_load((tmp_path / "control" / "sizing.yaml").read_text(encoding="utf-8")) == nxt


def test_no_10y_figure_gives_weight_one_and_no_file_without_any(tmp_path):
    make(tmp_path, [])
    assert S.update(tmp_path, date(2026, 11, 1)) is None
    make(tmp_path, [("a@v1", 200, 1.0)])
    assert S.update(tmp_path, date(2026, 11, 1))["weights"] == {"a": 1.0, "b": 1.0}


def test_the_trading_version_is_the_pin_else_the_newest_not_pruned():
    assert S.trading_version({"pin": ["v2"], "prune": ["v1"]}, [1, 2, 3]) == 2
    assert S.trading_version({"prune": ["v3"]}, [1, 2, 3]) == 2


def risk_csv(tmp_path, verdict):
    (tmp_path / "results" / "data" / "risk.csv").write_text(
        f"book,kind,a,b,value,note\ndemo,verdict,{verdict},,,why\ndemo,factor,a@v1,,0.5,\ndemo,factor,b@v1,,1.0,\n"
        "wide,factor,a@v1,,0.1,\n", encoding="utf-8")


def test_manual_mode_applies_the_cluster_factors_only_when_written(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 1.0)])
    risk_csv(tmp_path, "cluster")
    manual(tmp_path)
    assert S.update(tmp_path, date(2026, 11, 1))["weights"] == {"a": 1.0, "b": 1.0}      # off: no effect
    (tmp_path / "control" / "sizing.yaml").write_text("mode: manual\ncluster_budget: true\n", encoding="utf-8")
    doc = S.update(tmp_path, date(2026, 11, 1))
    assert doc["cluster_budget"] is True and doc["weights"] == {"a": 0.5, "b": 1.0}       # the demo book's factor


def test_auto_mode_follows_the_risk_books_demo_verdict(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
    doc = S.update(tmp_path, date(2026, 11, 1))                        # no risk book yet: off
    assert doc["mode"] == "auto" and doc["enabled"] is False and "no risk book" in doc["why"]
    assert doc["weights"] == {"a": 1.5, "b": 0.5}                      # scaled to a mean of 1: no extra risk
    risk_csv(tmp_path, "equal_swing")
    doc = S.update(tmp_path, date(2026, 11, 2))                        # the switches changed: recomputed mid-month
    assert doc["enabled"] is True and doc["cluster_budget"] is False
    assert S.update(tmp_path, date(2026, 11, 3)) is None               # nothing changed
    risk_csv(tmp_path, "cluster")
    doc = S.update(tmp_path, date(2026, 11, 4))
    assert doc["enabled"] is True and doc["cluster_budget"] is True
    assert doc["weights"]["a"] < doc["weights"]["b"] * 3               # a's factor 0.5 applied before the scaling
    make(tmp_path, [("a@v1", 200, 1.0)])                              # b without a 10Y figure: stays at 1
    doc = S.update(tmp_path, date(2026, 12, 1))
    assert doc["weights"]["b"] == 1.0 and doc["weights"]["a"] == 1.0
    risk_csv(tmp_path, "")
    doc = S.update(tmp_path, date(2026, 12, 5))
    assert doc["enabled"] is False and "equal R" in doc["why"]


def test_auto_mode_steps_the_scaled_weight_not_the_raw_one(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
    (tmp_path / "results" / "data" / "risk.csv").write_text(
        "book,kind,a,b,value,note\ndemo,verdict,equal_swing,,,why\n", encoding="utf-8")
    first = S.update(tmp_path, date(2026, 11, 1))
    assert first["weights"] == {"a": 1.5, "b": 0.5}
    nxt = S.update(tmp_path, date(2026, 12, 1))                        # same figures next month: unchanged
    assert nxt["weights"] == {"a": 1.5, "b": 0.5}                      # (raw b 0.667 vs 0.5 must not be stepped)


def test_a_new_version_or_first_10y_figure_redoes_the_file_mid_month(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0)])
    (tmp_path / "results" / "data" / "risk.csv").write_text(
        "book,kind,a,b,value,note\ndemo,verdict,equal_swing,,,why\n", encoding="utf-8")
    assert S.update(tmp_path, date(2026, 11, 1))["weights"] == {"a": 1.0, "b": 1.0}
    assert S.update(tmp_path, date(2026, 11, 2)) is None
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])           # b's 10Y row lands mid-month
    doc = S.update(tmp_path, date(2026, 11, 3))
    assert doc["weights"] == {"a": 1.5, "b": 0.5} and doc["from"]["b"]["version"] == "v1"
    (tmp_path / "strategies" / "b" / "v2.tsf.yaml").write_text("x: 1\n", encoding="utf-8")
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0), ("b@v2", 300, 1.0)])
    (tmp_path / "strategies" / "b" / "v2.tsf.yaml").write_text("x: 1\n", encoding="utf-8")
    doc = S.update(tmp_path, date(2026, 11, 4))                        # b's trading version moves to v2
    assert doc["from"]["b"]["version"] == "v2" and doc["weights"] == {"a": 1.0, "b": 1.0}


def hrp_csv(tmp_path, weights, verdict="hrp"):
    rows = "".join(f"demo,weight,{n},hrp,{w},\n" for n, w in weights.items())
    (tmp_path / "results" / "data" / "risk.csv").write_text(
        f"book,kind,a,b,value,note\ndemo,verdict,{verdict},,,why\n{rows}wide,weight,a@v1,hrp,9.0,\n", encoding="utf-8")


def test_auto_mode_applies_the_risk_books_hrp_weights(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
    hrp_csv(tmp_path, {"a@v1": 0.2, "b@v1": 0.6})
    doc = S.update(tmp_path, date(2026, 11, 1))
    assert doc["enabled"] is True and doc["scheme"] == "hrp" and doc["cluster_budget"] is False
    assert doc["weights"] == {"a": 0.5, "b": 1.5}                      # the book's shares, scaled to a mean of 1
    assert S.update(tmp_path, date(2026, 11, 2)) is None               # same verdict: no redo mid-month
    reread = yaml.safe_load((tmp_path / "control" / "sizing.yaml").read_text(encoding="utf-8"))
    assert reread["scheme"] == "hrp" and reread["v"] == S.SIZING_V


def test_hrp_waits_for_a_weight_of_every_trading_version(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
    hrp_csv(tmp_path, {"a@v1": 0.2, "b@v0": 0.6})                      # b's weight is of an older version
    doc = S.update(tmp_path, date(2026, 11, 1))
    assert doc["enabled"] is True and doc["scheme"] == "equal_swing" and "b@v1" in doc["why"]
    assert doc["weights"] == {"a": 1.5, "b": 0.5}


def test_manual_mode_takes_the_scheme_from_the_file(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
    hrp_csv(tmp_path, {"a@v1": 0.2, "b@v1": 0.6}, verdict="")
    (tmp_path / "control" / "sizing.yaml").write_text("mode: manual\nenabled: true\nscheme: hrp\n", encoding="utf-8")
    doc = S.update(tmp_path, date(2026, 11, 1))
    assert doc["mode"] == "manual" and doc["scheme"] == "hrp" and doc["weights"] == {"a": 0.5, "b": 1.5}
