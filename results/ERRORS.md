# VPS errors, last 24h
Written 2026-12-01 17:32 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

92 group(s), 92 error(s) in total.

## 1. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,223 ERROR <hidden>.analyzer: twin of xauusd_h4_donchian@v8 XAUUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 2. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,201 ERROR <hidden>.analyzer: twin of xauusd_h4_donchian@v7 XAUUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 3. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,184 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v5 GBPJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 4. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,174 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v5 EURJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 5. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,165 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v5 USDJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 6. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,150 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v4 GBPJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 7. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,142 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v4 EURJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 8. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,134 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v4 USDJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 9. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,120 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v3 GBPJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 10. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,111 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v3 EURJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 11. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,103 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v3 USDJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 12. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,088 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v2 GBPJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 13. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,079 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v2 EURJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 14. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,071 ERROR <hidden>.analyzer: twin of tokyo_fix_gotobi@v2 USDJPY M5
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 15. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,052 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v15 XAUUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 16. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,039 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v15 XAUUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 17. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,026 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v15 BTCUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 18. tradelab-analyzer · 1× · first 2026-11-30 22:18:19 UTC · last 2026-11-30 22:18:19 UTC
```text
2026-11-30 22:18:19,015 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v15 BTCUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 19. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,994 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v14 XAUUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 20. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,976 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v14 XAUUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 21. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,963 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v14 BTCUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 22. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,951 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v14 BTCUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 23. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,927 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v13 XAUUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 24. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,916 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v13 XAUUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 25. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,905 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v13 BTCUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 26. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,893 ERROR <hidden>.analyzer: twin of supertrend_ema200_trend@v13 BTCUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 27. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,872 ERROR <hidden>.analyzer: twin of keltner_breakout@v9 GER40 H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 28. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,862 ERROR <hidden>.analyzer: twin of keltner_breakout@v9 GER40 H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 29. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,852 ERROR <hidden>.analyzer: twin of keltner_breakout@v9 XTIUSD H4
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

## 30. tradelab-analyzer · 1× · first 2026-11-30 22:18:18 UTC · last 2026-11-30 22:18:18 UTC
```text
2026-11-30 22:18:18,842 ERROR <hidden>.analyzer: twin of keltner_breakout@v9 XTIUSD H1
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/twin.py", line 148, in run
    tw = [t for t in twin_side(replay(path, symbol, tf, a, end, cache)) if t["t_out"] and t["t_out"] <= end]
                               ~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/backtest/run.py", line 138, in replay
    return _run(path, load(path), symbol, tf, start, end, cache, twin=True)
  File "/repo/src/<hidden>/backtest/run.py", line 153, in _run
    chunks = months(start, end)
  File "/repo/src/<hidden>/research/backfill.py", line 176, in months
    n = min(add_months(t, 1), end)
            ~~~~~~~~~~^^^^^^
  File "/repo/src/<hidden>/research/backfill.py", line 157, in add_months
    return t.replace(year=t.year + y, month=m + 1)
           ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
ValueError: day is out of range for month
```

62 older group(s) not shown.
