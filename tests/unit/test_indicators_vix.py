"""The `vix` indicator (strategy/indicators.py): Cboe's volatility indexes from results/data/vix.csv, point in time."""
from datetime import datetime, timezone
from pathlib import Path

import numpy as np
import pytest
import yaml

from tradelab.research import remote
from tradelab.strategy import indicators as I
from tradelab.strategy.series import BarSeries
from tradelab.strategy.validate import validate_file

ROOT = Path(__file__).resolve().parents[2]
EXAMPLE = ROOT / "research" / "brief" / "strategy_example.tsf.yaml"
HEAD = "date,vix,vix3m,vxn,gvz,ovx\n"


def ts(s: str) -> float:
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp()


def h1(start: str, n: int) -> BarSeries:
    t = ts(start) + 3600.0 * np.arange(n)
    x = np.ones(n)
    return BarSeries.from_arrays("H1", t, x, x, x, x)


def at(s: BarSeries, out: np.ndarray, close: str) -> float:
    return float(out[int(np.flatnonzero(s.close_time == ts(close))[0])])


@pytest.fixture
def vixfile(tmp_path, monkeypatch):
    """Writes results/data/vix.csv under a temporary repo root."""
    monkeypatch.setenv("TRADELAB_ROOT", str(tmp_path))
    p = tmp_path / I.VIX_CSV

    def write(rows: str):
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(HEAD + rows, encoding="utf-8")
        return p
    return write


def test_a_close_counts_from_the_next_utc_midnight_and_holds_over_the_weekend(vixfile):
    vixfile("2024-03-01,14.5,16.1,18.2,15.0,30.1\n"                 # Friday
            "2024-03-04,26.0,,,,\n")                                # Monday: only the VIX
    s = h1("2024-03-01 00:00", 24 * 6)
    v = I.vix(s)["value"]
    assert v.dtype == np.float64
    assert np.isnan(at(s, v, "2024-03-01 23:00"))                   # Friday's close isn't known on Friday
    assert at(s, v, "2024-03-02 00:00") == 14.5
    assert at(s, v, "2024-03-04 23:00") == 14.5                     # Monday's bars read Friday's close
    assert at(s, v, "2024-03-05 00:00") == 26.0
    g = I.vix(s, field="gvz")["value"]
    assert at(s, g, "2024-03-05 12:00") == 15.0                     # gold's: Friday's, 4 days old, still within 5
    assert np.isnan(I.vix(s, field="gvz", max_age=3)["value"][-1])


def test_no_file_or_before_the_series_is_unknown(vixfile):
    s = h1("2024-03-01 00:00", 48)
    assert np.isnan(I.vix(s)["value"]).all()                        # the Trader: no results/
    vixfile("2024-03-01,14.5,,,,\n")
    assert np.isnan(I.vix(s, field="vxn")["value"]).all()           # a column with no value
    assert np.isnan(I.vix(h1("2023-01-01 00:00", 48))["value"]).all()


def test_bad_arguments_are_refused(vixfile):
    s = h1("2024-03-01 00:00", 4)
    for kw in ({"field": "close"}, {"lag": 0.5}, {"max_age": 0}):
        with pytest.raises(ValueError):
            I.vix(s, **kw)


def _strategy(tmp_path) -> Path:
    d = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
    d["indicators"]["fear"] = {"fn": "vix"}
    d["open"]["long"]["trigger"] = "close > dc.upper[1] and fear < 25"
    p = tmp_path / "strategies" / d["meta"]["id"] / f"v{d['meta']['version']}.tsf.yaml"
    p.parent.mkdir(parents=True)
    p.write_text(yaml.safe_dump(d, sort_keys=False), encoding="utf-8")
    return p


def test_the_validator_accepts_it_and_warns_it_never_trades_live(tmp_path):
    rep = validate_file(_strategy(tmp_path))
    assert rep.ok, [str(i) for i in rep.errors]
    assert any(i.code == "W_LIVE_DATA" and "vix.csv" in str(i) for i in rep.issues)


def test_a_task_on_a_vix_strategy_names_the_vix_file(vixfile, tmp_path):
    csv = vixfile("2024-03-01,14.5,,,,\n")
    data = tmp_path / "data"
    data.mkdir()
    got = remote.files_of((str(_strategy(tmp_path)),), tmp_path, data)
    assert got["results/data/vix.csv"] == remote.file_hash(csv)
    assert "results/data/sentiment.csv" not in got
