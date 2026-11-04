# VPS errors, last 24h
Written 2026-11-04 22:30 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

2 group(s), 2 error(s) in total.

## 1. tradelab-harvester · 1× · first 2026-11-04 19:43:15 UTC · last 2026-11-04 19:43:15 UTC
```text
2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so Docker restarts the container
```

## 2. tradelab-lab-sync · 1× · first 2026-11-04 02:53:07 UTC · last 2026-11-04 02:53:07 UTC
```text
2026-11-04 02:53:07,331 ERROR <hidden>.lab: lab-sync tick: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'
  File "/repo/src/<hidden>/research/backfill.py", line 744, in grid
    cells = discover(self.root)
  File "/repo/src/<hidden>/research/backfill.py", line 310, in discover
    doc = yaml.safe_load(p.read_text(encoding="utf-8")) or {}
                         ~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/pathlib/_local.py", line 546, in read_text
    return PathBase.read_text(self, encoding, errors, newline)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/pathlib/_abc.py", line 632, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
         ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/pathlib/_local.py", line 537, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/repo/strategies/nextday_intraday_asymmetry/v1.tsf.yaml'
```
