"""More data for an inconclusive formation (src/tradelab/formations/widen.py): one widened copy, tested like any."""
from pathlib import Path

import yaml

from tradelab import archive as ar
from tradelab.dashboard.lab_pages import formation_next
from tradelab.formations import widen as w
from tradelab.formations.study import STUDY_V

ROOT = Path(__file__).resolve().parents[2]
ALL = ["BTCUSD", "EURUSD", "GBPUSD", "NAS100", "USDJPY", "XAUUSD", "XTIUSD"]


def _f(fid="lvl", syms=("EURUSD",), tfs=("H1",), kind="reversal", why="inconclusive: excess +0.07 R, q 0.403",
       claim=None, status="needs_more_data"):
    return {"formation": "1", "id": fid, "name": "A level", "kind": kind, "description": "x",
            "source": {"type": "paper", "ref": "r"},
            "market": {"symbols": list(syms), "timeframes": list(tfs)},
            "indicators": {"atr": {"fn": "atr", "length": 14}},
            "detect": {"long": "close > high[1]", "short": "close < low[1]"},
            "claim": claim or {"horizon": "2d", "direction": "with", "move_atr": 1.0},
            "status": status, "results": {"why": why, "events": 600, "study_v": STUDY_V}}


def test_only_an_inconclusive_formation_is_widened_once():
    assert w.due(_f())
    assert w.due(_f(why="71 events < 100"))
    assert not w.due(_f(status="rejected"))
    assert not w.due(_f(why="edge +0.08 R, but 60 backtest trades"))       # an edge waiting for trades: not this
    assert not w.due(_f(fid="lvl_wide"))
    assert not w.due({**_f(), "source": {"type": "widened", "ref": "lvl"}})
    assert not w.due({**_f(), "source": {"type": "inverted", "ref": "lvl"}})


def test_it_adds_the_symbols_and_the_neighbouring_timeframes_the_horizon_allows():
    d = w.widen_doc(_f(), ALL, [])
    assert d["id"] == "lvl_wide" and d["status"] == "untested" and d["source"]["type"] == "widened"
    assert d["market"]["symbols"][0] == "EURUSD" and sorted(d["market"]["symbols"]) == ALL
    assert d["market"]["timeframes"] == ["H1", "H4"]          # 2d = 48 H1 bars, 12 H4; M30 would be 96 bars
    assert "status" not in _f()["results"]


def test_a_horizon_in_bars_becomes_the_same_time_and_a_timing_formation_keeps_its_timeframe():
    d = w.widen_doc(_f(tfs=("H4",), claim={"horizon_bars": 6, "direction": "with", "move_atr": 1.0}), ALL, [])
    assert d["claim"]["horizon"] == "1d" and "horizon_bars" not in d["claim"]
    assert d["market"]["timeframes"] == ["H1", "H4"]          # 24h = 24 H1 bars: inside 3..50
    t = w.widen_doc(_f(kind="timing", syms=("NAS100",)), ALL, [])
    assert t["market"]["timeframes"] == ["H1"] and len(t["market"]["symbols"]) == 7


def test_symbols_stay_when_the_wider_version_was_archived_and_nothing_new_means_no_copy():
    f = _f()
    d = w.widen_doc(f, ALL, [f["detect"]])
    assert d["market"]["symbols"] == ["EURUSD"] and d["market"]["timeframes"] == ["H1", "H4"]
    full = _f(syms=ALL, tfs=("H4",), claim={"horizon_bars": 30, "direction": "with", "move_atr": 1.0})
    assert w.widen_doc(full, ALL, []) is None                 # all symbols, H1 would be 120 bars: nothing to add


def test_widen_all_writes_the_copy_and_archive_suggest_supersedes_the_original(tmp_path):
    import shutil
    shutil.copytree(ROOT / "config" / "brokers", tmp_path / "config" / "brokers")     # the symbol maps
    for d in ("formations", "control", "data/bars/icmarkets/EURUSD/M1", "data/bars/icmarkets/GBPUSD/M1"):
        (tmp_path / d).mkdir(parents=True, exist_ok=True)
    import json
    import os
    import time
    for sym, cov in (("EURUSD", [[1451606400, time.time()]]),                        # 2016 to now: downloaded
                     ("GBPUSD", [[1451606400, 1600000000], [1600050000, time.time()]])):   # joined across a day
        (tmp_path / "data" / "bars" / "icmarkets" / sym / "M1" / "coverage.json").write_text(json.dumps(cov))
    (tmp_path / "data" / "bars" / "icmarkets" / "USDJPY" / "M1").mkdir(parents=True)          # half downloaded
    (tmp_path / "data" / "bars" / "icmarkets" / "USDJPY" / "M1" / "coverage.json").write_text(
        json.dumps([[1451606400, 1560000000]]))
    for name in ("symbol_groups.yaml", "costs.yaml"):
        (tmp_path / "config" / name).write_text((ROOT / "config" / name).read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "control" / "symbols.yaml").write_text((ROOT / "control" / "symbols.yaml").read_text(encoding="utf-8"),
                                                       encoding="utf-8")
    (tmp_path / "formations" / "lvl.yaml").write_text(yaml.safe_dump(_f()), encoding="utf-8")
    assert w.downloading(tmp_path) == ["USDJPY"] and w.widen_all(tmp_path) == []     # waits for the download
    old = time.time() - 3 * 86400
    os.utime(tmp_path / "data" / "bars" / "icmarkets" / "USDJPY" / "M1" / "coverage.json", (old, old))   # stalled
    assert w.widen_all(tmp_path) == ["lvl_wide"]
    wide = yaml.safe_load((tmp_path / "formations" / "lvl_wide.yaml").read_text(encoding="utf-8"))
    assert wide["market"]["symbols"] == ["EURUSD", "GBPUSD"]  # only symbols whose history is downloaded
    assert w.widen_all(tmp_path) == []                         # once
    assert ar.suggest(tmp_path)["formations"] == [] and ar.suggest(tmp_path)["watch_formations"] == []   # pending
    wide["status"] = "rejected"
    (tmp_path / "formations" / "lvl_wide.yaml").write_text(yaml.safe_dump(wide), encoding="utf-8")
    s = ar.suggest(tmp_path)["formations"]
    assert ("lvl_wide", "rejected") in s and any(f == "lvl" and "superseded by lvl_wide" in why for f, why in s)


def test_the_formations_page_says_what_happens_next():
    assert formation_next(_f(), "untested")[0] == "testing on more data"
    assert formation_next(_f(), "needs_more_data")[0] == "superseded by its wider test"
    assert formation_next(_f(), None)[0] == "no more data: strategy or archive"
    assert formation_next(_f(), None, downloads=True)[0] == "more data after the downloads"
