# VPS errors, last 24h
Written 2026-10-11 16:20 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

2 group(s), 2 error(s) in total.

## 1. tradelab-db · 1× · first 2026-10-11 14:14:48 UTC · last 2026-10-11 14:14:48 UTC
```text
2026-10-11 14:14:48.692 UTC [49366] FATAL:  role "postgres" does not exist
```

## 2. tradelab-db · 1× · first 2026-10-10 19:17:41 UTC · last 2026-10-10 19:17:41 UTC
```text
2026-10-10 19:17:41.139 UTC [64] FATAL:  the database system is shutting down
```
