"""The `sentiment` indicator (strategy/indicators.py): the crowd's mood from results/data/sentiment.csv, point in time."""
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
HEAD = "date,fear_greed,rating,sp500,sp500_ma125,strength,breadth,put_call,vix,vix_ma50,safe_haven,junk_spread,crypto,crypto_rating\n"


def ts(s: str) -> float:
    return datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp()


def h1(start: str, n: int) -> BarSeries:
    t = ts(start) + 3600.0 * np.arange(n)
    x = np.ones(n)
    return BarSeries.from_arrays("H1", t, x, x, x, x)


def at(s: BarSeries, out: np.ndarray, close: str) -> float:
    """The value on the bar that closes at `close` (UTC)."""
    return float(out[int(np.flatnonzero(s.close_time == ts(close))[0])])


@pytest.fixture
def mood(tmp_path, monkeypatch):
    """Writes results/data/sentiment.csv under a temporary repo root."""
    monkeypatch.setenv("TRADELAB_ROOT", str(tmp_path))
    p = tmp_path / I.MOOD_CSV

    def write(rows: str):
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(HEAD + rows, encoding="utf-8")
        return p
    return write


def test_a_days_reading_counts_only_from_the_next_utc_midnight(mood):
    mood("2024-03-01,20,extreme fear,,,,,,,,,,40,fear\n"           # Friday
         "2024-03-02,,,,,,,,,,,,45,fear\n"                          # Saturday: crypto only, CNN stays Friday's
         "2024-03-04,30,fear,,,,,,,,,,50,neutral\n")                # Monday
    s = h1("2024-03-01 00:00", 24 * 6)
    v = I.sentiment(s)["value"]
    assert v.dtype == np.float64
    assert np.isnan(at(s, v, "2024-03-01 23:00"))                   # Friday's own reading isn't final yet
    assert at(s, v, "2024-03-02 00:00") == 20.0                     # from the next UTC midnight
    assert at(s, v, "2024-03-04 23:00") == 20.0                     # Monday still reads Friday's
    assert at(s, v, "2024-03-05 00:00") == 30.0
    c = I.sentiment(s, field="crypto")["value"]
    assert at(s, c, "2024-03-03 00:00") == 45.0 and at(s, c, "2024-03-04 00:00") == 45.0
    late = I.sentiment(s, lag=2)["value"]
    assert np.isnan(at(s, late, "2024-03-02 12:00")) and at(s, late, "2024-03-03 00:00") == 20.0


def test_an_old_reading_is_unknown_after_max_age(mood):
    mood("2024-03-01,20,extreme fear,,,,,,,,,,,\n")
    s = h1("2024-03-01 00:00", 24 * 10)
    v = I.sentiment(s, max_age=5)["value"]
    assert at(s, v, "2024-03-07 00:00") == 20.0                     # 5 days after it became known
    assert np.isnan(at(s, v, "2024-03-07 01:00"))
    assert np.isnan(at(s, I.sentiment(s, max_age=1)["value"], "2024-03-04 12:00"))


def test_no_file_or_no_history_is_unknown(mood, tmp_path):
    s = h1("2024-03-01 00:00", 48)
    assert np.isnan(I.sentiment(s)["value"]).all()                  # the Trader: no results/
    mood("2024-03-01,,,,,,,,,,,,40,fear\n")
    assert np.isnan(I.sentiment(s, field="vix")["value"]).all()     # a column with no value yet
    assert np.isnan(I.sentiment(h1("2023-01-01 00:00", 48))["value"]).all()   # before the history


def test_bad_arguments_are_refused(mood):
    s = h1("2024-03-01 00:00", 4)
    for kw in ({"field": "rating"}, {"lag": 0}, {"max_age": 0}):
        with pytest.raises(ValueError):
            I.sentiment(s, **kw)


def test_a_new_file_is_read_again(mood):
    s = h1("2024-03-02 00:00", 4)
    mood("2024-03-01,20,extreme fear,,,,,,,,,,,\n")
    assert I.sentiment(s)["value"][-1] == 20.0
    mood("2024-03-01,80,extreme greed,,,,,,,,,,10,extreme fear\n")
    assert I.sentiment(s)["value"][-1] == 80.0


def _strategy(tmp_path) -> Path:
    d = yaml.safe_load(EXAMPLE.read_text(encoding="utf-8"))
    d["indicators"]["fear"] = {"fn": "sentiment", "field": "fear_greed"}
    d["open"]["long"]["trigger"] = "close > dc.upper[1] and fear < 25"
    p = tmp_path / "strategies" / d["meta"]["id"] / f"v{d['meta']['version']}.tsf.yaml"
    p.parent.mkdir(parents=True)
    p.write_text(yaml.safe_dump(d, sort_keys=False), encoding="utf-8")
    return p


def test_the_validator_accepts_it_and_warns_it_never_trades_live(tmp_path):
    rep = validate_file(_strategy(tmp_path))
    assert rep.ok, [str(i) for i in rep.errors]
    assert "W_LIVE_DATA" in {i.code for i in rep.issues}


def test_a_task_on_a_mood_strategy_names_the_mood_file(mood, tmp_path):
    csv = mood("2024-03-01,20,extreme fear,,,,,,,,,,,\n")
    data = tmp_path / "data"
    data.mkdir()
    p = _strategy(tmp_path)
    got = remote.files_of((str(p), "EURUSD", "H1"), tmp_path, data)
    assert got["results/data/sentiment.csv"] == remote.file_hash(csv)   # the helper runs it only on the same copy
    plain = tmp_path / "strategies" / "plain.yaml"
    plain.write_text(EXAMPLE.read_text(encoding="utf-8"), encoding="utf-8")
    assert "results/data/sentiment.csv" not in remote.files_of((str(plain),), tmp_path, data)
