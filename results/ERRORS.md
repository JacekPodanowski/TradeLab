# VPS errors, last 24h
Written 2026-10-22 10:16 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 9 error(s) in total.

## 1. tradelab-trader · 9× · first 2026-10-22 10:08:11 UTC · last 2026-10-22 10:15:40 UTC
```text
ERROR:    Exception in ASGI application
  File "/usr/local/lib/python3.13/site-packages/<hidden>/node/quotes.py", line 74, in symbols
    return common_symbols(self.rt.s.root)
  File "/usr/local/lib/python3.13/site-packages/<hidden>/broker/spreads.py", line 68, in common_symbols
    active = (yaml.safe_load((root / "control" / "symbols.yaml").read_text(encoding="utf-8")) or {}).get("active") or []
                             ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/pathlib/_local.py", line 546, in read_text
    return PathBase.read_text(self, encoding, errors, newline)
           ~~~~~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/pathlib/_abc.py", line 632, in read_text
    with self.open(mode='r', encoding=encoding, errors=errors, newline=newline) as f:
         ~~~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/usr/local/lib/python3.13/pathlib/_local.py", line 537, in open
    return io.open(self, mode, buffering, encoding, errors, newline)
           ~~~~~~~^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
FileNotFoundError: [Errno 2] No such file or directory: '/app/control/symbols.yaml'
```
