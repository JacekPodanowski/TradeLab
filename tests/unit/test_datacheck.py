"""The weekly bar check (tools audit A-13): broken bars, wick spikes and jumps are reported, real news isn't
called a bad tick, and only changed months are read again."""
import csv
import gzip
from datetime import datetime, timedelta, timezone

from tradelab.research import datacheck as D

UTC = timezone.utc
T0 = int(datetime(2026, 3, 2, tzinfo=UTC).timestamp())


def month(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    with gzip.open(path, "wt", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "open", "high", "low", "close", "volume"])
        for r in rows:
            w.writerow([*r, 1])


def quiet(n=500, px=1.1):
    return [(T0 + 60 * i, px, px + 0.0001, px - 0.0001, px) for i in range(n)]


def test_bad_bars_are_found_and_news_is_only_a_spike(tmp_path):
    rows = quiet()
    rows[100] = (rows[100][0], 1.1, 1.2, 1.1, 1.1)               # a wick spike: 500x the median range, no body
    rows[499] = (rows[499][0], 1.1, 1.1, 1.09, 1.091)            # news, the last minute: a big body
    rows[300] = (rows[300][0], 1.1, 1.0999, 1.1001, 1.1)         # broken: high below low
    rows[400] = (rows[400][0], 1.2, 1.2001, 1.1999, 1.2)         # a jump from 1.1
    got = D.check_month(rows)
    assert got["broken"] == 1 and got["spikes"] == 2 and got["wick_spikes"] == 1
    assert got["jumps"] == 2                                     # into the jump bar and back out of it
    assert any("wick spike" in x for x in got["examples"]) and any("broken" in x for x in got["examples"])


def test_a_pass_writes_data_md_and_reads_only_changed_months(tmp_path):
    bars, data, root = tmp_path / "bars" / "icm", tmp_path / "data", tmp_path / "repo"
    rows = quiet()
    rows[10] = (rows[10][0], 1.1, 1.3, 1.1, 1.1)
    month(bars / "EURUSD" / "M1" / "2026-03.csv.gz", rows)
    month(bars / "XAUUSD" / "M1" / "2026-03.csv.gz", quiet(px=2000.0))
    now = datetime(2026, 10, 2, tzinfo=UTC)
    assert D.due(data, now)
    st = D.run(data, bars, now)
    text = D.report(st, now)
    assert "| EURUSD | 1 | 500 | 0 | 1 | 1 | 0 | 0 |" in text and "EURUSD 2026-03: 1 suspect" in text
    assert "| XAUUSD | 1 | 500 | 0 | 0 | 0 | 0 | 0 |" in text
    assert not D.due(data, now + timedelta(days=6)) and D.due(data, now + timedelta(days=7))
    seen = []
    real = D._read
    D._read = lambda p: seen.append(p) or real(p)
    try:
        D.run(data, bars, now + timedelta(days=7))
    finally:
        D._read = real
    assert seen == []                                            # nothing changed: nothing read again


def test_the_worker_runs_it_weekly(tmp_path, monkeypatch):
    monkeypatch.setenv("BROKER", "icm")
    data, root = tmp_path / "data", tmp_path / "repo"
    month(data / "bars" / "icm" / "EURUSD" / "M1" / "2026-03.csv.gz", quiet())
    msg = D.step(root, data, now=datetime(2026, 10, 2, tzinfo=UTC))
    assert msg.startswith("data check: 1 months, 0 suspect") and (root / "results" / "DATA.md").exists()
    assert D.step(root, data, now=datetime(2026, 10, 3, tzinfo=UTC)) is None
