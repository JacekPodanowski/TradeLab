# VPS errors, last 24h
Written 2026-10-15 05:35 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 1 error(s) in total.

## 1. tradelab-analyzer · 1× · first 2026-10-15 01:30:15 UTC · last 2026-10-15 01:30:15 UTC
```text
2026-10-15 01:30:15,827 ERROR <hidden>.analyzer: analyzer run (nightly)
Traceback (most recent call last):
  File "/repo/src/<hidden>/analyzer/service.py", line 92, in worker
    run(root, db.engine, kind=kind, data=data)
    ~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/repo/src/<hidden>/analyzer/run.py", line 123, in run
    from ..backtest.engine import COSTS_V
  File "/repo/src/<hidden>/backtest/engine.py", line 58, in <module>
    from ..strategy.series import BarSeries, split_key
ImportError: cannot import name 'split_key' from '<hidden>.strategy.series' (/repo/src/<hidden>/strategy/series.py)
```
