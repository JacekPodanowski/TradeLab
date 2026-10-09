"""A formation with a good verdict becomes a strategy (src/tradelab/formations/to_strategy.py, T-72)."""
import shutil
from datetime import date
from pathlib import Path

import pytest
import yaml

from tradelab.formations import to_strategy as ts
from tradelab.formations.study import STUDY_V

ROOT = Path(__file__).resolve().parents[2]
TODAY = date(2026, 10, 9)


def _formation(fid="up_bar", status="confirmed", symbols=("EURUSD",), **res) -> dict:
    results = {"study_v": STUDY_V, "period": "2016-04 .. 2026-04", "events": 600, "excess_r": 0.12, "ci": [0.05, 0.19],
               "q": 0.01, "why": "edge +0.12 R (q 0.010): confirmed",
               "backtest": {"trades": 600, "e_r": 0.06, "ci": [0.01, 0.11], "bracket": "not needed"}, **res}
    return {"formation": "1", "id": fid, "name": "Up bar", "kind": "continuation",
            "market": {"symbols": list(symbols), "timeframes": ["H1"], "context_timeframes": []},
            "indicators": {"atr": {"fn": "atr", "length": 14}}, "detect": {"long": "close > open"},
            "claim": {"horizon": "4h", "direction": "with", "move_atr": 1.5}, "status": status, "results": results}


def _repo(tmp_path, *formations) -> Path:
    for d in ("config", "control", "formations", "strategies"):
        (tmp_path / d).mkdir(exist_ok=True)
    shutil.copytree(ROOT / "config", tmp_path / "config", dirs_exist_ok=True)
    (tmp_path / "control" / "symbols.yaml").write_text((ROOT / "control" / "symbols.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "control" / "portfolio.yaml").write_text("families:\n  index_orb: {enabled: true}\n\narchived: [old_one]\n", encoding="utf-8")
    for f in formations:
        (tmp_path / "formations" / f"{f['id']}.yaml").write_text(yaml.safe_dump(f, sort_keys=False), encoding="utf-8")
    return tmp_path


def test_classify_the_three_recipes_and_the_rest():
    assert ts.classify(_formation())[0] == "confirmed"
    edge = _formation(status="needs_more_data", why="edge but the trade fails")
    assert ts.classify(edge)[0] == "edge"                                        # the event study passed: no screen flag
    screen = _formation(status="needs_more_data", backtest={"trades": 300, "e_r": -0.02, "ci": [-0.1, 0.06], "screen": True})
    assert ts.classify(screen)[0] == "more_data"                                 # ci [0.05, 0.19], 600 events = 180 in 3 years
    few = dict(screen, results=dict(screen["results"], events=108))
    assert ts.classify(few) is None                                              # 108 events in 10 years = 32 in 3
    below = dict(screen, results=dict(screen["results"], ci=[-0.02, 0.1]))
    assert ts.classify(below) is None                                            # the interval isn't wholly above 0
    assert ts.classify(_formation(status="rejected")) is None
    assert ts.classify(_formation(study_v=1)) is None                            # an older study waits for its re-test
    assert ts.classify(_formation(error="no detector")) is None


def test_exits_keep_the_verdicts_stop_and_widen_an_edge():
    f = _formation()
    assert ts.exits(f, "confirmed") == (1.0, 1.5)
    with_bracket = _formation(backtest={"e_r": -0.05, "bracket": {"stop_atr": 2.4, "e_r": 0.04, "status": "confirmed"}})
    assert ts.exits(with_bracket, "confirmed") == (2.4, 1.5)                     # the cost-aware stop that confirmed it
    assert ts.exits(_formation(), "edge") == (2.0, 4.0)                          # a 2 ATR stop, a 2R target
    far = _formation(backtest={"e_r": -0.05, "bracket": {"stop_atr": 4.0, "e_r": 0.0, "status": "needs_more_data"}})
    assert ts.exits(far, "edge") == (3.0, 6.0)                                   # capped at 3 ATR
    big_move = _formation(); big_move["claim"]["move_atr"] = 9.0
    assert ts.exits(big_move, "edge")[1] == 9.0                                  # never below the claim's move


def test_a_confirmed_formation_is_written_validated_and_added_to_the_portfolio(tmp_path):
    root = _repo(tmp_path, _formation())
    assert ts.write_for(root, "up_bar", TODAY) == "up_bar_f"
    path = root / "strategies" / "up_bar_f" / "v1.tsf.yaml"
    doc = yaml.safe_load(path.read_text(encoding="utf-8"))
    assert doc["meta"]["source"] == "formation up_bar" and doc["meta"]["lineage"]["origin"] == "formation"
    assert doc["open"]["long"]["trigger"] == "close > open"
    assert doc["params"]["sl_atr"] == 1.0 and doc["params"]["tp_atr"] == 1.5
    assert doc["close"]["stop_loss"] == {"atr": "$sl_atr"} and doc["session"]["max_hold"] == "4h"
    assert set(doc["evolution"]["tune"]) == {"sl_atr", "tp_atr"}
    pf = (root / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    assert "up_bar_f: {enabled: false}   # from formation up_bar 2026-10-09" in pf
    from tradelab.strategy.validate import validate_file
    assert validate_file(path, root=root).errors == []


def test_one_strategy_per_verdict_and_a_free_name(tmp_path):
    root = _repo(tmp_path, _formation())
    assert ts.write_for(root, "up_bar", TODAY) == "up_bar_f"
    assert ts.write_for(root, "up_bar", TODAY) is None                           # a re-run writes nothing twice
    path = root / "formations" / "up_bar.yaml"                                   # the verdict changes class: one more
    f = _formation(status="needs_more_data", why="edge but the trade fails")
    path.write_text(yaml.safe_dump(f, sort_keys=False), encoding="utf-8")
    assert ts.write_for(root, "up_bar", TODAY) == "up_bar_f2"
    assert (root / "strategies" / "up_bar_f2" / "v1.tsf.yaml").exists()
    (root / "strategies" / "archive" / "other_f").mkdir(parents=True)             # an archived name stays taken
    assert ts.free_name(root, "other") == "other_f2"


def test_a_file_the_validator_refuses_is_listed_not_written(tmp_path):
    root = _repo(tmp_path, _formation(fid="bad_symbol", symbols=("NOSUCH",)))
    out = ts.write_all(root, TODAY)
    assert out["bad_symbol"].startswith("not written")
    assert not (root / "strategies" / "bad_symbol_f").exists()
    assert "bad_symbol_f" not in (root / "control" / "portfolio.yaml").read_text(encoding="utf-8")
    page = (root / ts.PAGE).read_text(encoding="utf-8")
    assert "- bad_symbol: not written" in page
    assert ts.write_all(root, TODAY)["bad_symbol"].startswith("not written")       # remembered, the validator isn't rerun


def test_the_sweep_writes_the_page_and_skips_what_has_no_recipe(tmp_path):
    root = _repo(tmp_path, _formation(), _formation(fid="loser", status="rejected"))
    assert ts.write_all(root, TODAY) == {"up_bar": "up_bar_f"}
    page = (root / ts.PAGE).read_text(encoding="utf-8")
    assert "| up_bar | confirmed | up_bar_f |" in page and "loser" not in page
    assert ts.write_all(root, TODAY) == {}                                       # nothing twice
