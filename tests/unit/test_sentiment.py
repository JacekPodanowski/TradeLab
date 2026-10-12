"""The crowd's mood (src/tradelab/research/sentiment.py): CNN's and the crypto Fear & Greed, once a day."""
import csv
from datetime import datetime, timezone

from tradelab.research import sentiment as se

DAY1, DAY2 = 1791676800000.0, 1791763200000.0          # 2026-10-11 and 2026-10-12, 00:00 UTC
CNN = {"fear_and_greed": {"score": 45, "rating": "fear", "previous_close": 45.0, "previous_1_week": 43.7,
                          "previous_1_month": 32.7, "previous_1_year": 30.1},
       "fear_and_greed_historical": {"data": [{"x": DAY1, "y": 44.2, "rating": "fear"},
                                              {"x": DAY2, "y": 45, "rating": "fear"}]},
       "market_volatility_vix": {"score": 50, "rating": "neutral", "data": [{"x": DAY2, "y": 15.5}]},
       "junk_bond_demand": {"score": 87.8, "rating": "extreme greed", "data": [{"x": DAY2, "y": 1.154}]}}
CRYPTO = {"data": [{"value": "69", "value_classification": "Greed", "timestamp": str(int(DAY2 / 1000))}]}
AFTER_FIVE = datetime(2026, 10, 12, 3, 30, tzinfo=timezone.utc)          # 05:30 in Poland


def _rows(path):
    with path.open(encoding="utf-8", newline="") as f:
        return {r["date"]: r for r in csv.DictReader(f)}


def test_rows_put_the_index_its_indicators_and_the_crypto_index_on_their_day():
    r = se.rows(CNN, CRYPTO)
    assert r["2026-10-11"] == {"date": "2026-10-11", "fear_greed": "44.2", "rating": "fear"}
    assert r["2026-10-12"]["vix"] == "15.5" and r["2026-10-12"]["junk_spread"] == "1.154"
    assert r["2026-10-12"]["crypto"] == "69" and r["2026-10-12"]["crypto_rating"] == "greed"


def test_update_writes_once_a_day_from_five_polish_time(tmp_path):
    root, data = tmp_path / "repo", tmp_path / "data"
    fetch = (lambda: CNN, lambda: CRYPTO)
    assert not se.update(root, data, datetime(2026, 10, 12, 2, 59, tzinfo=timezone.utc), fetch)   # 04:59
    assert se.update(root, data, AFTER_FIVE, fetch)
    assert not se.update(root, data, AFTER_FIVE.replace(hour=10), fetch)                         # done today
    rows = _rows(root / se.CSV)
    assert sorted(rows) == ["2026-10-11", "2026-10-12"] and rows["2026-10-12"]["fear_greed"] == "45"
    md = (root / se.MD).read_text(encoding="utf-8")
    assert "**Fear & Greed: 45 (fear)** · previous close 45 · 1 week ago 44" in md
    assert "| market volatility | 50 | neutral |" in md and "**Crypto Fear & Greed: 69 (greed)**" in md


def test_a_failed_read_tries_again_after_an_hour_and_keeps_the_history(tmp_path):
    root, data = tmp_path / "repo", tmp_path / "data"
    se.merge(root / se.CSV, {"2021-01-04": {"date": "2021-01-04", "fear_greed": "50", "rating": "neutral"}})

    def down():
        raise OSError("site down")
    assert not se.update(root, data, AFTER_FIVE, (down, down))
    assert not se.update(root, data, AFTER_FIVE.replace(minute=59), (lambda: CNN, lambda: CRYPTO))  # < 1 h later
    assert se.update(root, data, AFTER_FIVE.replace(hour=4, minute=31), (lambda: CNN, lambda: CRYPTO))
    assert sorted(_rows(root / se.CSV)) == ["2021-01-04", "2026-10-11", "2026-10-12"]
