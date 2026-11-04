# VPS errors, last 24h
Written 2026-11-03 23:58 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 1 error(s) in total.

## 1. tradelab-harvester · 1× · first 2026-11-03 18:45:48 UTC · last 2026-11-03 18:45:48 UTC
```text
2026-11-03 18:45:48,945 ERROR harvester: UNRECOVERABLE: 16 topic attempts failed in a row since 2026-11-03T06:17:28Z and none succeeded (reasons: stalled 159, timeout 1); exiting so Docker restarts the container
```
