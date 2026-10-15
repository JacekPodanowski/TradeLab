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


def test_first_run_freezes_the_median_target(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 3.0)])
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


def test_the_cluster_budget_multiplies_weights_only_when_switched_on(tmp_path):
    make(tmp_path, [("a@v1", 200, 1.0), ("b@v1", 300, 1.0)])
    (tmp_path / "results" / "data" / "risk.csv").write_text(
        "book,kind,a,b,value,note\ndemo,factor,a@v1,,0.5,\ndemo,factor,b@v1,,1.0,\nwide,factor,a@v1,,0.1,\n",
        encoding="utf-8")
    assert S.update(tmp_path, date(2026, 11, 1))["weights"] == {"a": 1.0, "b": 1.0}      # off: no effect
    (tmp_path / "control" / "sizing.yaml").write_text("enabled: false\ncluster_budget: true\n", encoding="utf-8")
    doc = S.update(tmp_path, date(2026, 11, 1))
    assert doc["cluster_budget"] is True and doc["weights"] == {"a": 0.5, "b": 1.0}       # the demo book's factor
