# VPS errors, last 24h
Written 2026-10-27 06:33 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 2 error(s) in total.

## 1. tradelab-db · 2× · first 2026-10-26 10:12:18 UTC · last 2026-10-26 10:12:18 UTC
```text
2026-10-26 10:12:18.729 UTC [487257] FATAL:  role "postgres" does not exist
```
