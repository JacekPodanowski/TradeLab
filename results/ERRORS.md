# VPS errors, last 24h
Written 2026-11-03 16:38 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 1 error(s) in total.

## 1. tradelab-harvester · 1× · first 2026-11-02 18:43:32 UTC · last 2026-11-02 18:43:32 UTC
```text
2026-11-02 18:43:32,863 ERROR harvester: UNRECOVERABLE: 15 topic attempts failed in a row since 2026-11-02T06:16:05Z and none succeeded (reasons: stalled 93); exiting so Docker restarts the container
```
