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


def friday(close_utc_h, day=6, minutes=120):
    """M1 bars of Friday 2026-03-<day> ending at close_utc_h UTC (New York is UTC-5 then, UTC-4 from 2026-03-08)."""
    end = int(datetime(2026, 3, day, close_utc_h, tzinfo=UTC).timestamp())
    return [(end - 60 * (minutes - i), 1.1, 1.1001, 1.0999, 1.1) for i in range(minutes)]


def test_each_friday_keeps_its_last_close_in_new_york_time():
    assert D.fridays(friday(21)) == {"2026-03-06": 16 * 60}                 # 21:00 UTC = 16:00 New York (EST)
    assert D.fridays(friday(21, day=13)) == {"2026-03-13": 17 * 60}         # after the US clock change: 17:00
    assert D.fridays(friday(5, day=7)) == {"2026-03-06": 24 * 60}           # crypto: Friday's last minute, Saturday UTC
    assert D.fridays(quiet()) == {}                                         # a Monday


def test_the_weekend_cutoff_misses_short_tracks_on_an_early_close():
    miss = D.weekend_misses([16 * 60] * 3 + [17 * 60], 16 * 60 + 45)        # three 16:00 closes, one 17:00
    assert miss == {"M1": 0.75, "M5": 0.75, "M15": 0.75, "M30": 0.75, "H1": 0.0}   # H1's 15:00-16:00 bar closes > 15:45
    assert D.weekend_misses([24 * 60], 16 * 60 + 45) == {tf: 0.0 for tf, _ in D.WEEKEND_TFS}
    assert D.weekend_misses([], 16 * 60 + 45)["M5"] == 0.0


def test_data_md_names_the_symbols_held_over_the_weekend(tmp_path):
    bars, data = tmp_path / "bars" / "icm", tmp_path / "data"
    month(bars / "GER40" / "M1" / "2026-03.csv.gz", friday(21) + friday(21, day=20) + friday(20, day=27))
    month(bars / "XAUUSD" / "M1" / "2026-03.csv.gz", friday(22) + friday(21, day=20))
    now = datetime(2026, 10, 2, tzinfo=UTC)
    text = D.report(D.run(data, bars, now), now)
    # 16:00 EST, 17:00 and 16:00 EDT: two of three Fridays end before the cutoff
    assert "| GER40 | 3 | 16:00 | 16:00 | 17:00 | 16:45 | 67% | 67% | 67% | 67% | 0% |" in text
    assert "on most Fridays:** GER40 (M1, M5, M15, M30)." in text
    assert "| XAUUSD | 2 | 17:00 | 17:00 | 17:00 | 16:45 | 0% | 0% | 0% | 0% | 0% |" in text
    assert '"GER40": 16 * 60,   # 16:00 New York: median of 3 Fridays, results/DATA.md' in text   # the line to add
    month(bars / "UK100" / "M1" / "2026-03.csv.gz", friday(21) + friday(20, day=20))   # 16:00 both
    text = D.report(D.run(data, bars, now + timedelta(days=7)), now)
    assert "**Held over the weekend on most Fridays:** GER40 (M1, M5, M15, M30); UK100 (M1, M5, M15, M30)." in text


def test_months_checked_before_the_friday_closes_are_read_once_more(tmp_path):
    bars, data = tmp_path / "bars" / "icm", tmp_path / "data"
    month(bars / "GER40" / "M1" / "2026-03.csv.gz", friday(21))
    now = datetime(2026, 10, 2, tzinfo=UTC)
    st = D.run(data, bars, now)
    del st["months"]["GER40/2026-03"]["fridays"]                             # a month from the older check
    D._save(data, st)
    st = D.run(data, bars, now + timedelta(days=7))
    assert st["months"]["GER40/2026-03"]["fridays"] == {"2026-03-06": 960}


def test_a_listed_close_moves_the_cutoff_and_the_symbol_is_no_longer_held(tmp_path, monkeypatch):
    from tradelab import symbols
    monkeypatch.setitem(symbols.WEEK_CLOSE_NY, "GER40", 16 * 60)
    bars, data = tmp_path / "bars" / "icm", tmp_path / "data"
    month(bars / "GER40" / "M1" / "2026-03.csv.gz", friday(21) + friday(21, day=20) + friday(20, day=27))
    now = datetime(2026, 10, 2, tzinfo=UTC)
    text = D.report(D.run(data, bars, now), now)
    assert "| GER40 | 3 | 16:00 | 16:00 | 17:00 | 15:45 | 0% | 0% | 0% | 0% | 0% |" in text
    assert "Every timeframe fires the cutoff on most Fridays." in text and "WEEK_CLOSE_NY` in src" not in text
