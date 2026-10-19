# VPS errors, last 24h
Written 2026-10-19 02:53 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

2 group(s), 4 error(s) in total.

## 1. tradelab-db · 2× · first 2026-10-18 15:48:22 UTC · last 2026-10-18 15:48:22 UTC
```text
2026-10-18 15:48:22.798 UTC [45441] FATAL:  terminating connection due to administrator command
```

## 2. tradelab-dashboard · 2× · first 2026-10-18 10:04:09 UTC · last 2026-10-18 11:53:45 UTC
```text
ERROR:    Exception in ASGI application
                                   ~~~~~~~~~~~^^
  File "/repo/src/<hidden>/dashboard/api.py", line 424, in review
    from ..analyzer.flags import decided
  File "/repo/src/<hidden>/analyzer/__init__.py", line 11, in <module>
    from .run import run
  File "/repo/src/<hidden>/analyzer/run.py", line 21, in <module>
    from . import charts, costs, evolution, invert, load, panel, reports, segments, shadow, twin
  File "/repo/src/<hidden>/analyzer/panel.py", line 11, in <module>
    from .metrics import Model, version_status
  File "/repo/src/<hidden>/analyzer/metrics.py", line 14, in <module>
    from .stats import MIN_TRADES, Z, summarize, verdict
  File "<frozen importlib._bootstrap>", line 1366, in _find_and_load
  File "<frozen importlib._bootstrap>", line 418, in __enter__
  File "<frozen importlib._bootstrap>", line 346, in acquire
_frozen_importlib._DeadlockError: deadlock detected by _ModuleLock('<hidden>.analyzer.stats') at 126699942690384
```
