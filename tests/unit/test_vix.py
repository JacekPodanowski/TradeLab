"""Cboe's volatility indexes (src/tradelab/research/vix.py): read once a day into results/data/vix.csv."""
import csv
from datetime import datetime, timezone

import pytest

from tradelab.research import vix as vx

VIX = "DATE,OPEN,HIGH,LOW,CLOSE\n01/02/1990,17.240000,17.240000,17.240000,17.240000\n10/26/2026,16.1,17.0,15.8,16.42\n"
GVZ = "DATE,GVZ\n10/26/2026,21.37\n"
FRED_TXT = "observation_date,VIXCLS\n2026-10-23,.\n2026-10-26,16.42\n"
AFTER_FIVE = datetime(2026, 10, 27, 4, 30, tzinfo=timezone.utc)         # 05:30 in Poland (CET)


def _rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return {r["date"]: r for r in csv.DictReader(f)}


def _get(files: dict):
    def get(url):
        for key, text in files.items():
            if key in url:
                return text
        raise OSError(f"404 {url}")
    return get


def test_parse_reads_the_close_of_both_cboe_shapes_and_fred():
    assert vx.parse_cboe(VIX) == {"1990-01-02": "17.24", "2026-10-26": "16.42"}
    assert vx.parse_cboe(GVZ) == {"2026-10-26": "21.37"}
    assert vx.parse_fred(FRED_TXT) == {"2026-10-26": "16.42"}               # "." on a holiday is no value
    with pytest.raises(ValueError):
        vx.parse_cboe("<html>blocked</html>")


def test_update_writes_once_a_day_from_five_polish_time(tmp_path):
    root, data = tmp_path / "repo", tmp_path / "data"
    get = _get({"/VIX_History": VIX, "/GVZ_History": GVZ})
    assert not vx.update(root, data, AFTER_FIVE.replace(hour=3, minute=59), get)   # 04:59
    assert vx.update(root, data, AFTER_FIVE, get)
    assert not vx.update(root, data, AFTER_FIVE.replace(hour=10), get)             # done today
    rows = _rows(root / vx.CSV)
    assert sorted(rows) == ["1990-01-02", "2026-10-26"]
    assert rows["2026-10-26"]["vix"] == "16.42" and rows["2026-10-26"]["gvz"] == "21.37"
    assert rows["2026-10-26"]["vxn"] == ""                                          # its file failed


def test_cboe_down_reads_the_vix_from_fred_and_keeps_the_other_columns(tmp_path):
    root, data = tmp_path / "repo", tmp_path / "data"
    vx.merge(root / vx.CSV, {"gvz": {"2026-10-23": "20.00"}})
    assert vx.update(root, data, AFTER_FIVE, _get({"fredgraph": FRED_TXT}))
    rows = _rows(root / vx.CSV)
    assert rows["2026-10-26"]["vix"] == "16.42" and rows["2026-10-23"]["gvz"] == "20.00"


def test_nothing_answers_tries_again_after_an_hour(tmp_path):
    root, data = tmp_path / "repo", tmp_path / "data"
    assert not vx.update(root, data, AFTER_FIVE, _get({}))
    assert not (root / vx.CSV).exists()
    get = _get({"/VIX_History": VIX})
    assert not vx.update(root, data, AFTER_FIVE.replace(minute=59), get)         # < 1 h later
    assert vx.update(root, data, AFTER_FIVE.replace(hour=5, minute=31), get)
