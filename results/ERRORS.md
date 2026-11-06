# VPS errors, last 24h
Written 2026-11-06 11:09 UTC on the VPS from `docker compose logs --since 24h`: errors and tracebacks of every service, grouped by their text (numbers, ids, paths and times stripped), the one most recently seen first. Secrets masked. A closer look: `tradelab ops ask logs service=<service> lines=200 --wait`.

1 group(s), 1 error(s) in total.

## 1. tradelab-harvester · 1× · first 2026-11-05 20:16:36 UTC · last 2026-11-05 20:16:36 UTC
```text
2026-11-05 20:16:36,917 ERROR harvester: UNRECOVERABLE: 22 topic attempts failed in a row since 2026-11-05T07:58:46Z and none succeeded (reasons: provider_error 56, stalled 278, timeout 4); exiting so Docker restarts the container
```
