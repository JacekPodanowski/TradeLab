# VPS errors, last 24h
Written 2026-11-05 03:38 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 1 error(s) in total.

## 1. tradelab-harvester · 1× · first 2026-11-04 19:43:15 UTC · last 2026-11-04 19:43:15 UTC
```text
2026-11-04 19:43:15,411 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-04T07:26:33Z and none succeeded (reasons: provider_error 27, stalled 220, timeout 3); exiting so Docker restarts the container
```
